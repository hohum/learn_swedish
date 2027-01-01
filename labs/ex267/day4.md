# Lab 4: pipelines and generative apps

**Where:** your computer, then the Sandbox. **Time:** about 5 hours; take two evenings.
**Before:** [part A](README.md#part-a-your-computer-about-30-minutes-mostly-downloads), and Thursday in the story.

## 1. Write a pipeline

Do the five tasks in `start/pipeline.py` and run `python pipeline.py`. Open `pipeline.yaml`. Find the images, the
parameter `rows`, the memory limit and the shared workspace.

## 2. Run it on OpenShift AI

1. Make the pipeline server: project › **Pipelines** › **Configure pipeline server**. Use the storage from
   [lab 2](day2.md#3-storage-and-a-connection), with a bucket called `pipelines`. The settings cannot be edited later:
   if they are wrong, delete the server and make a new one. The server needs the full address
   `http://storage.<your project>.svc.cluster.local:8333`.
2. **Develop & train › Pipelines › Pipeline definitions › Import pipeline**: choose `pipeline.yaml`.
3. Make an **experiment**, and three **runs** with `rows` = 20, 200 and 2000. Compare `mean_error`.
4. While a run is going, watch the steps as pods: `oc get pods -w`.

**Break it:** set the training step's memory limit to `64Mi`, compile, import it as a new version and run it. Find the reason
in the step's pod. Then remove `scikit-learn` from `packages_to_install` and read that error too. Mend both.

**Draw one:** in JupyterLab, choose **Elyra › Pipeline Editor**. Drag in two small notebooks, connect them and
choose **Run Pipeline**. What did Elyra make for you that you had to write in the SDK?

## 3. The simplest app

Do `start/chat.py` and run it. Compare the time to the first words with the time for everything. Does streaming
make the model faster?

Ask "My name is Gunilla", then "What is my name?" in a second run. Why does it not know? What would a
chat app have to send?

## 4. RAG

Do `start/rag.py`. Ask these, and for each wrong answer find out which half failed by printing `store.search(...)`:

- "How many days of holiday do I get?"
- "How much money can I get for the gym?" The heading says *Fitness allowance*. Why is it found?
- "How much does the CEO earn?" It should say that it does not know.

Change a number in `handbook.md` and ask again. Did you have to train anything?

## 5. An agent with MCP tools

Do `start/mcp_server.py` and `start/agent.py`. Ask it to book a room that is taken, and watch the
list of tool calls. Who runs the tool: the model or your program? What does `max_steps` protect you from?

## 6. Guardrails

Do `start/guardrails.py`. Then try to get past it. Write the personal number in words, for example. What does that tell you
about word lists and patterns?

Check: `python check.py day4`

## 7. The same apps against the cluster

Point the apps at a model that is served in OpenShift AI. Nothing in the code changes:

```powershell
$env:LLM_URL = "https://<your endpoint>/v1"; $env:LLM_MODEL = "<its name>"; $env:LLM_KEY = "<your token>"
python start/chat.py
```

**Full cluster:** apply `cluster/guardrails.yaml`, which puts NeMo Guardrails in front of the model from lab 3. Send it an
e-mail address, and look at what comes back. The handling of personal data needs extra models; see the documentation for your version.

Check: `python check.py day4 --cluster`

**You are ready when** you can write, compile, import and run a two-step pipeline from an empty file, and say which of
a simple app, RAG and an agent a task needs, and why.
