# EX267 labs: the hands-on half of the story

The story *En lagom intelligent arbetsvecka* explains the ideas. These labs make you do the
work: serve a model, break it, mend it. There is one lab for each day of the story.

| Lab | Topic | Your computer | Developer Sandbox | Full cluster |
|---|---|---|---|---|
| [Day 1](day1.md) | Pods, services, routes, permissions, faults | | all | |
| [Day 2](day2.md) | Workbench, storage, serving runtimes | train, serve, upload | workbench, deployment | custom image, custom runtime |
| [Day 3](day3.md) | GPU memory, vLLM, compression, evaluation, drift, bias | most of it | | vLLM, LMEvalJob, TrustyAI, Grafana |
| [Day 4](day4.md) | Pipelines, generative apps, RAG, agents, guardrails | most of it | pipeline server, runs | NeMo Guardrails |
| [Day 5](day5.md) | Timed mock exam | | most tasks | all tasks |

Play the day in the story first, then do its lab. Start with part A below. You need part B from
day 1, and part C only for the tasks marked **full cluster**.

**What has been tested.** The Python labs were run on Windows 11 with Python 3.12, Ollama and an
NVIDIA graphics card on 1 January 2027. The YAML files match the published schemas of
Kubernetes 1.33, KServe 0.15 and the TrustyAI operator 1.38, but they have **not** been run on
a real cluster. Menu names come from the open-source documentation of Open Data Hub (March 2026),
the project behind OpenShift AI, and may differ a little in your version. When something does not match, trust the
[product documentation](https://docs.redhat.com/en/documentation/red_hat_openshift_ai_self-managed/).
Finding your way around it is part of the exam.

## Part A: your computer (about 30 minutes, mostly downloads)

1. Install [Python 3.12](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download).
   MLServer does not support newer Python versions yet.
2. Make an environment in this folder. In PowerShell:

   ```powershell
   cd labs\ex267
   py -3.12 -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   If PowerShell refuses to run the activation script, run
   `Set-ExecutionPolicy -Scope Process RemoteSigned` and try again.
   On Linux, use `python3.12 -m venv .venv` and `source .venv/bin/activate`.
3. Download the models:

   ```powershell
   ollama pull gemma4:e4b
   ollama pull nomic-embed-text
   ollama pull qwen2.5:0.5b-instruct-fp16
   ollama pull qwen2.5:0.5b-instruct-q4_K_M
   ```

   Another chat model works too, if it can call tools: `$env:LLM_MODEL = "its-name"`.
4. Check: `python check.py setup`. Every line should say `ok`.

## Part B: the Developer Sandbox (about 20 minutes, free)

A shared OpenShift cluster with OpenShift AI. It costs nothing and needs no credit card.

1. Open the [Developer Sandbox](https://developers.redhat.com/developer-sandbox) and choose
   **Start your sandbox for free**. You need a Red Hat account and a phone number for verification.
2. On the card **Develop, train, and serve AI/ML models**, choose **Launch**. This is the
   OpenShift AI dashboard. Keep the OpenShift console open in another tab.
3. Install the `oc` command: in the console, open **?** › **Command line tools** and download it for
   your system. Put `oc.exe` in a folder that is on your `PATH`.
4. In the console, click your user name › **Copy login command** › **Display token**. Run the
   `oc login --token=…` line in your terminal. The token is a password: never save it in a file here.
5. Check: `oc whoami` and `oc project`. Use the project you were given; you may not be allowed to make more.

Good to know:

- The Sandbox lasts 30 days. Your pods are deleted after 12 hours of running, but volumes stay.
  Keep everything you make as files on your computer. That is also how you practise doing it again.
- You are not the administrator, so custom images, custom runtimes and TrustyAI usually need part C.
  Red Hat does not promise a GPU in the Sandbox.
- No GPU is needed for days 1 and 2.

## Part C: a full cluster (only for the tasks marked **full cluster**)

You need administrator rights, and an NVIDIA GPU for the vLLM tasks. Choose one:

- **At work:** ask for a test cluster. This is the cheapest good answer.
- **The trial:** the [OpenShift AI product trial](https://www.redhat.com/en/products/trials) gives you
  the software for 60 days, but you supply the machines. Cloud machines with a GPU cost money by the
  hour: set a budget alarm, and delete them the same evening.

Your laptop is not a good place for it: OpenShift, OpenShift AI and a model together need more
memory than most laptops have. Do everything else first, and save the trial for the last weeks.

An administrator then needs to install the Red Hat OpenShift AI Operator, and, for GPUs, the Node
Feature Discovery and NVIDIA GPU operators. Turn on these components in the `DataScienceCluster`:
dashboard, workbenches, KServe, AI pipelines, model registry and TrustyAI. Follow the installation guide for your version.

## How to work

1. Open the files in `start/`. Each `# TASK` comment says what to write.
2. Check your work: `python check.py day2` for your files, `python check.py day2 --cluster`
   for the project you are logged in to. The checks only read; they never change your cluster.
3. Stuck for more than 20 minutes? Look in `solutions/`. Then close it and write it again yourself.
4. Do the lab a second time a few days later, without the guide.

| Folder | Contents |
|---|---|
| `start/` | Your files, with tasks to fill in |
| `solutions/` | Finished versions |
| `cluster/` | Objects for OpenShift |
| `broken/` | Things to mend |

## Which objective is where?

Red Hat's [list of objectives](https://www.redhat.com/en/services/training/ex267-red-hat-certified-developer-in-ai)
is the real checklist. Read it again before you book, since it can change.

| Exam area | Lab | Only on a full cluster |
|---|---|---|
| Projects and permissions | Day 1 | |
| Workbenches, connections, custom images | Day 2 | Importing the image |
| Serving, catalogue, registry, vLLM tuning | Days 2 and 3 | vLLM, registry if it is not set up |
| Predictive models: S3, OCI, PVC, OpenVINO, MLServer | Day 2 | Custom runtime |
| Drift, bias, Grafana, deployment health | Days 2 and 3 | TrustyAI, Grafana |
| Pipelines: Elyra, SDK, containers, experiments, workspaces | Day 4 | |
| Compression, benchmarks, evaluation jobs | Day 3 | LMEvalJob |
| Generative apps, streaming, RAG, agents, guardrails | Day 4 | NeMo Guardrails |

These labs are unofficial and not affiliated with Red Hat. They do not copy exam questions.
