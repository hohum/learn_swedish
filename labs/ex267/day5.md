# Lab 5: the mock exam

**Where:** a cluster with OpenShift AI. Tasks marked ★ need a **full cluster**. **Time:** 4 hours, or 2½ without ★.

This is practice, not a copy of the real exam. Rules:

- One sitting, with a timer. The product documentation is allowed. AI assistants, these labs and your notes are not.
- Read all the tasks first and plan your time. Skip what blocks you and come back.
- It only counts if it works after the pods have been restarted. Keep the last 20 minutes for checking that.

**Prepare the day before:** `oc apply -f cluster/storage.yaml`, upload the two bun models as in lab 2, and copy your runtime's and
connection's names into `broken/5-model.yaml`. Then start the clock with:
`oc apply -f broken/3-memory.yaml -f broken/4-pending.yaml -f broken/5-model.yaml`

## Tasks

1. `broken-memory` is killed again and again. Make it run, without giving it more than 512 MiB.
2. `broken-pending` never starts. It needs no GPU. Make it run.
3. The model `broken-model` never becomes ready. Mend it. The bucket is right.
4. Make a workbench called `exam` with a 5 GiB volume and a connection to the bucket `models`. List the bucket's
   contents from a notebook, with no keys in the code.
5. Deploy the ONNX bun model with the OpenVINO runtime as `buns-exam`. Requests must need a token.
6. Get a forecast from `buns-exam` from outside the cluster, for a Wednesday with 5 degrees and 32 people.
7. Write a pipeline from an empty file: one Python step makes a number from a parameter, and one container step prints it.
   Record the number as a metric. Limit both steps to 256 MiB. Run it twice with different values in the same experiment.
8. Write an app that streams an answer from a served model, and refuses questions that contain an e-mail address.
9. Add a document of your own to the RAG app, and show one question it can answer only because of it.
10. ★ Serve a language model with vLLM for short questions from many users at once. Give a reason for each setting.
11. ★ Evaluate that model with an `LMEvalJob` and read the result.
12. ★ Add a custom serving runtime, and deploy a model with it.
13. ★ Turn on TrustyAI for the bun model and schedule a drift metric.

## Mark it

Restart everything that should survive: `oc delete pod --all` in your **practice** project (check `oc project` first). Wait
until the pods are back, and then run `python check.py day5 --cluster`. It marks tasks 1 to 3; mark the others yourself: does it do exactly what the task says?

<details><summary>Answers to tasks 1 to 3</summary>

1. The program needs about 300 MiB but its limit is 128Mi. Raise the limit to `512Mi`, and the request to about `320Mi`.
2. It asks for 8 GPUs (`nvidia.com/gpu`). Remove that from requests and limits.
3. The path is `bun/` but the model is in `buns/`. The log of the `storage-initializer` container shows it.

</details>

**You are ready for the real exam when** you finish this in time twice, a week apart, and can do every item on
[Red Hat's list](https://www.redhat.com/en/services/training/ex267-red-hat-certified-developer-in-ai) from scratch. Then book it.
Lycka till!
