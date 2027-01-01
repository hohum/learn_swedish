"""Check your lab work.

python check.py setup          is this computer ready?
python check.py day2           check your own files in start/ for that day
python check.py day1 --cluster check the objects in the OpenShift project you are logged in to
Add --solutions to check the finished files instead of yours.
"""
import argparse
import asyncio
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCAL, CLUSTER = {}, {}


def lab(table, day):
    def add(function):
        table.setdefault(day, []).append(function)
        return function
    return add


def expect(condition, message):
    if not condition:
        raise AssertionError(message)


def oc(*args) -> dict:
    """Run a read-only oc command and return its JSON."""
    done = subprocess.run(["oc", *args, "-o", "json"], capture_output=True, text=True, encoding="utf-8", timeout=30)
    expect(done.returncode == 0, done.stderr.strip() or "oc failed")
    return json.loads(done.stdout)


def available(name) -> int:
    return oc("get", "deployment", name)["status"].get("availableReplicas", 0)


def fixed(name):
    expect(available(name) >= 1, f"{name} has no available pod yet")


def model_ready(name):
    conditions = oc("get", "inferenceservice", name).get("status", {}).get("conditions", [])
    ready = next((c for c in conditions if c["type"] == "Ready"), {})
    expect(ready.get("status") == "True", f"{name} is not ready: {ready.get('message') or 'no message yet'}")


# ---------- this computer ----------
@lab(LOCAL, "setup")
def python_version():
    expect((3, 11) <= sys.version_info < (3, 13), f"use Python 3.12; this is {sys.version.split()[0]}")


@lab(LOCAL, "setup")
def packages():
    names = ("sklearn", "scipy", "skl2onnx", "onnxruntime", "mlserver", "kfp", "openai", "mcp", "requests", "yaml")
    missing = [name for name in names if not importlib.util.find_spec(name)]
    expect(not missing, f"missing {', '.join(missing)}: run pip install -r requirements.txt in your environment")


@lab(LOCAL, "setup")
def chat_model_answers():
    from llm import MODEL, client
    reply = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": "Say hej."}])
    expect(reply.choices[0].message.content, "the model gave an empty answer")


@lab(LOCAL, "setup")
def embedding_model_answers():
    import rag
    expect(rag.embed(["hej"]).shape[0] == 1, "no vector came back")


@lab(LOCAL, "day2")
def model_is_trained_and_saved():
    import buns
    import numpy as np
    buns.save(buns.train())
    folder = Path(buns.__file__).parent / "models"
    import joblib
    people = np.array([[2, 21, 10], [2, 21, 25]], np.float32)
    few, many = joblib.load(folder / "sklearn" / "model.joblib").predict(people)
    expect(many > few + 5, "25 people should eat clearly more buns than 10")
    import onnxruntime
    session = onnxruntime.InferenceSession(str(folder / "onnx" / "1" / "model.onnx"), providers=["CPUExecutionProvider"])
    answer = session.run(None, {session.get_inputs()[0].name: people})[0].ravel()
    expect(np.allclose(answer, [few, many], atol=0.1), "the ONNX model answers differently from the original")


@lab(LOCAL, "day2")
def mlserver_answers():
    import requests
    body = {"inputs": [{"name": "x", "shape": [1, 3], "datatype": "FP32", "data": [[4, 21, 20]]}]}
    try:
        reply = requests.post("http://127.0.0.1:8080/v2/models/buns/infer", json=body, timeout=10)
    except requests.ConnectionError:
        raise AssertionError("nothing answers on port 8080: run `python serve.py` in another window first") from None
    expect(reply.ok, f"MLServer said {reply.status_code}: {reply.text[:200]}")
    expect(15 < reply.json()["outputs"][0]["data"][0] < 35, "the forecast for a Friday with 20 people looks wrong")


@lab(LOCAL, "day3")
def memory_and_fairness():
    import monitor
    expect(monitor.weights_gb(8, 16) == 16 and monitor.weights_gb(8, 4) == 4, "weights_gb: check bits and bytes")
    a, b = [1] * 30 + [0] * 70, [1] * 50 + [0] * 50
    expect(abs(monitor.spd(a, b) + 0.2) < 1e-9, "spd should be -0.2 here")
    expect(abs(monitor.dir_(a, b) - 0.6) < 1e-9, "dir_ should be 0.6 here")


@lab(LOCAL, "day3")
def drift():
    import monitor
    july, _ = monitor.make_data("july")
    again, _ = monitor.make_data("july", seed=2)
    january, _ = monitor.make_data("january", seed=2)
    expect(monitor.drift_p_value(july[:, 1], again[:, 1]) > 0.05, "two Julys should not count as drift")
    expect(monitor.drift_p_value(july[:, 1], january[:, 1]) < 0.05, "January should count as drift")


@lab(LOCAL, "day3")
def kv_cache_grows():
    import kvcache
    expect(kvcache.memory_mb(16384) > kvcache.memory_mb(4096), "a longer context should need more memory")


@lab(LOCAL, "day3")
def quality_is_measured():
    import compare
    expect(0.5 < compare.score(compare.COMPRESSED) <= 1, "the compressed model should get most of the questions right")


@lab(LOCAL, "day4")
def pipeline_compiles():
    import pipeline
    import yaml
    parts = list(yaml.safe_load_all(pipeline.compile_pipeline().read_text(encoding="utf-8")))
    steps = parts[0]["root"]["dag"]["tasks"]
    expect({"prepare", "train", "announce"} <= set(steps), f"the pipeline has only these steps: {sorted(steps)}")
    train = next(v for k, v in parts[0]["deploymentSpec"]["executors"].items() if "train" in k)["container"]
    expect("log_metric" in json.dumps(train), "the training step records no metric")
    expect("resourceMemoryLimit" in train.get("resources", {}), "the training step has no memory limit")
    expect("workspace" in json.dumps(parts[1:]), "the pipeline has no shared workspace")


@lab(LOCAL, "day4")
def answers_stream():
    import chat
    expect(chat.ask("Say hej."), "ask() gave nothing back")
    expect(len(list(chat.stream("Count from one to ten in words."))) > 3, "the answer came in one piece")


@lab(LOCAL, "day4")
def rag_uses_the_handbook():
    import rag
    store = rag.Store(rag.split(rag.HANDBOOK.read_text(encoding="utf-8")))
    expect(len(store.chunks) == 6, f"expected 6 chunks, got {len(store.chunks)}")
    expect("3,500" in " ".join(store.search("How much money can I get for the gym?")), "search misses the fitness allowance")
    reply = rag.answer(store, "How many days of paid holiday do I have?")
    expect("30" in reply, f"wrong answer about holiday: {reply}")


@lab(LOCAL, "day4")
def agent_books_a_room():
    import agent
    _, calls = asyncio.run(agent.run("Book any free meeting room at 10:00 for Karin. First check which rooms are free."))
    expect(any(name == "book_room" and text.startswith("Booked") for name, _, text in calls), f"no room was booked: {calls}")


@lab(LOCAL, "day4")
def guardrails_stop_both_ways():
    import guardrails as g
    asked = []
    def model(question):
        asked.append(question)
        return "Write to karin@example.com" if "contact" in question else "Coffee and a bun."
    expect(g.guarded("What is fika?", model) == "Coffee and a bun.", "a harmless question should get through")
    expect(g.guarded("My number is 850709-9805", model) == g.REFUSAL and len(asked) == 1, "a personal number reached the model")
    expect(g.guarded("Tell me about VIOLENCE", model) == g.REFUSAL, "harmful content got through")
    expect(g.guarded("How do I contact Karin?", model) == g.REFUSAL, "an e-mail address got out")


# ---------- the cluster ----------
@lab(CLUSTER, "day1")
def hello_runs_twice():
    expect(available("hello") >= 2, "hello needs two available pods")


@lab(CLUSTER, "day1")
def broken_image_is_fixed():
    fixed("broken-image")


@lab(CLUSTER, "day1")
def broken_service_is_fixed():
    fixed("broken-service")
    slices = oc("get", "endpointslices", "-l", "kubernetes.io/service-name=broken-service")["items"]
    expect(any(s.get("endpoints") for s in slices), "the service still finds no pods")


@lab(CLUSTER, "day2")
def workbench_exists():
    expect(oc("get", "notebooks")["items"], "there is no workbench in this project")


@lab(CLUSTER, "day2")
def buns_model_is_ready():
    model_ready("buns")


@lab(CLUSTER, "day3")
def language_model_is_ready():
    model_ready("llm")


@lab(CLUSTER, "day3")
def evaluation_has_results():
    job = oc("get", "lmevaljob", "llm-quality").get("status", {})
    expect(job.get("results"), f"no results yet; the state is {job.get('state', 'unknown')}")


@lab(CLUSTER, "day4")
def pipeline_server_exists():
    expect(oc("get", "datasciencepipelinesapplications")["items"], "there is no pipeline server in this project")


@lab(CLUSTER, "day4")
def pipeline_has_run():
    runs = oc("get", "workflows")["items"]
    expect(any(r.get("status", {}).get("phase") == "Succeeded" for r in runs), "no pipeline run has succeeded yet")


@lab(CLUSTER, "day5")
def memory_is_fixed():
    fixed("broken-memory")


@lab(CLUSTER, "day5")
def pending_is_fixed():
    fixed("broken-pending")


@lab(CLUSTER, "day5")
def broken_model_is_fixed():
    model_ready("broken-model")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("day", choices=["setup", "day1", "day2", "day3", "day4", "day5"])
    parser.add_argument("--cluster", action="store_true")
    parser.add_argument("--solutions", action="store_true")
    args = parser.parse_args()
    sys.path.insert(0, str(HERE / ("solutions" if args.solutions else "start")))
    if args.cluster and not shutil.which("oc"):
        print("The oc command is missing. See README.md, part B.")
        return 1
    checks = (CLUSTER if args.cluster else LOCAL).get(args.day, [])
    if not checks:
        print(f"{args.day} has no checks {'on the cluster' if args.cluster else 'on this computer; add --cluster'}.")
        return 1
    failed = 0
    for check in checks:
        name = check.__name__.replace("_", " ")
        try:
            check()
            print(f"  ok    {name}")
        except Exception as error:  # a check must never stop the others
            failed += 1
            while isinstance(error, BaseExceptionGroup):  # the MCP library wraps errors
                error = error.exceptions[0]
            print(f"  NOT   {name}: {error or type(error).__name__}")
    print("All done. Bra jobbat!" if not failed else f"{len(checks) - failed} of {len(checks)} done.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
