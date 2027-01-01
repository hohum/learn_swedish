# Lab 2: from workbench to served model

**Where:** your computer, then the Sandbox. **Time:** about 4 hours.
**Before:** parts A and B of the [README](README.md), and Tuesday in the story.

## 1. Train and serve on your computer

1. Do the tasks in `start/buns.py`, then run `python buns.py` in that folder. You get the same model
   in two formats: joblib for MLServer and ONNX for OpenVINO.
2. In a second terminal, run `python serve.py` in the same folder. This is the program inside the MLServer runtime.
3. Ask it. Friday is 4; then the temperature and the number of people:

   ```powershell
   $body = '{"inputs":[{"name":"x","shape":[1,3],"datatype":"FP32","data":[[4,21,20]]}]}'
   Invoke-RestMethod http://127.0.0.1:8080/v2/models/buns/infer -Method Post -ContentType application/json -Body $body |
     ConvertTo-Json -Depth 5
   ```
4. While the server runs, check: `python check.py day2` in the folder above.

## 2. A workbench with a volume

In OpenShift AI, open your project › **Workbenches** › **Create workbench**. Choose a *Standard Data Science*
image (it includes Elyra, which you need on day 4), a small hardware profile and a new volume.

Do day 4, part 2, step 1 (the pipeline server) **before** you make the workbench if you can: Elyra is then set up for you.

Prove where files live: save one notebook in the home folder and one file in `/tmp`, and install a package with
`pip install cowsay`. Stop and start the workbench. What is left? Why?

**Debug something:** in a notebook, run `x = bytearray(10**12)`. Read the error. Then make the kernel die by adding
`bytearray(500 * 1024**2)` to a list in a loop. What did you lose, and what is still on the volume?

## 3. Storage and a connection

No bucket of your own? Make one in your project: `oc apply -f cluster/storage.yaml`.

Project › **Connections** › **Add connection** › **S3 compatible object storage**:

| Field | Value |
|---|---|
| Name | `models` |
| Access key / Secret key | `lab-access` / `lab-secret` |
| Endpoint | `http://storage:8333` |
| Region / Bucket | `us-east-1` / `models` |

Attach the connection to your workbench. Upload `start/upload.py` and the `start/models` folder in JupyterLab, do the
task in `upload.py`, and run it in a terminal there. It makes the bucket if it is missing.

Look at where the keys ended up: `oc get secrets`, then `oc describe secret models`. Why is that better than in the code?

<details><summary>Uploading from your own computer instead</summary>

Run `oc port-forward svc/storage 8333:8333` in one terminal. In another:

```powershell
$env:AWS_S3_ENDPOINT = "http://127.0.0.1:8333"; $env:AWS_DEFAULT_REGION = "us-east-1"; $env:AWS_S3_BUCKET = "models"
$env:AWS_ACCESS_KEY_ID = "lab-access"; $env:AWS_SECRET_ACCESS_KEY = "lab-secret"
python start/upload.py
```

</details>

## 4. Deploy it, twice

**In the dashboard.** Project › **Deployments** › **Deploy model**. Model type *Predictive*, name `buns`, your
connection with the path `buns/`, framework *sklearn* and the MLServer runtime. Under the advanced settings, add
`MLSERVER_MODEL_IMPLEMENTATION` = `mlserver_sklearn.SKLearnModel` and `MLSERVER_MODEL_URI` = `/mnt/models/model.joblib`.
Is MLServer not in the list? Then use the ONNX model with OpenVINO (path `buns-onnx/`).

**As YAML.** Read what the dashboard made: `oc get inferenceservice buns -o yaml`. Delete the deployment, look up
the runtime's name with `oc get servingruntimes`, correct it in `cluster/buns-mlserver.yaml` or
`cluster/buns-openvino.yaml`, and apply the file. No runtime in your project? Deploy once from the dashboard first, or
list the templates with `oc get templates -n redhat-ods-applications` if you have permission.

**Is it healthy?** Follow it in the dashboard and in the console: the deployment's status, the pod's events, the log of the
`storage-initializer` container, then the log of the model's own container. Ask it for a forecast through
`oc port-forward deploy/buns-predictor 8081:8080` and the request from part 1 with port 8081.

Then turn on **token authentication**, make an external route, and ask with and without the token. What is the status code without it?

## 5. Two other homes for a model

- **A volume (PVC):** put the model on a volume that is attached to your workbench, and deploy it from **Cluster storage**.
- **An OCI image:** needs Podman and a registry account, for example [quay.io](https://quay.io). In `start/`:
  `podman build -f ../cluster/Containerfile.model -t quay.io/<you>/buns:1 .`, push it, make the repository public, and
  deploy it from the URI `oci://quay.io/<you>/buns:1` with the OpenVINO runtime.

When would you choose each of S3, PVC and OCI?

## 6. Full cluster: things an administrator does

- **Custom workbench image:** build `cluster/Containerfile.workbench`, push it, and import it under
  **Settings › Environment setup › Workbench images**. Start a workbench from it.
- **Custom runtime:** under **Settings › Model resources and operations › Serving runtimes**, copy an existing one, change its
  name, add it, and deploy a model with it.
- **Model registry:** **AI hub › Registry › Register model**. Register `buns` version 1, and deploy it from there. Look at the catalogue too.

## Check

`python check.py day2` and `python check.py day2 --cluster`

**You are ready when** you can deploy a model from S3 in 15 minutes using only the product documentation, and say what
each of ServingRuntime and InferenceService contains.
