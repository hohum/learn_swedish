# Lab 1: pods, services, routes and faults

**Where:** Developer Sandbox, or any OpenShift cluster. **Time:** about 2 hours.
**Before:** [part B](README.md#part-b-the-developer-sandbox-about-20-minutes-free), and Monday in the story.

## 1. Two pods behind one address

```powershell
oc apply -f cluster/hello.yaml
oc get pods -w          # stop with Ctrl+C when both are Running
oc describe deployment hello
```

- Delete one pod: `oc delete pod <name>`. Before you run `oc get pods` again, say what you will see.
- Scale to three, then back to two: `oc scale deployment hello --replicas=3`.
- Find the service's pods: `oc get endpointslices -l kubernetes.io/service-name=hello`.
- Open the service to the outside: `oc create route edge --service=hello`, then `oc get route hello`.
  Open the address in your browser. You should see an empty list of files.

**Explain it aloud:** what does the deployment do, what does the service do, and what does the route do?

## 2. Read a pod like a mechanic

```powershell
oc describe pod <name>          # the events are at the bottom
oc logs <name>
oc get deployment hello -o yaml
oc explain deployment.spec.template.spec.containers.resources
```

Find the requests and the limits. Which decides where the pod may run? Which can get it killed?

## 3. Permissions

In OpenShift AI, open your project and the **Permissions** tab. Look at the difference between **Admin**
and **Contributor**. Then ask the cluster what you may do:

```powershell
oc auth can-i create deployments
oc auth can-i create clusterroles
```

If you have a colleague on the same cluster, give them **Contributor** and take it away again.

## 4. Mend two broken things

Do not read the files first.

```powershell
oc apply -f broken/1-image.yaml -f broken/2-service.yaml
```

- `broken-image` never starts. Find the reason in the events, and mend it.
- `broken-service` has a healthy pod, but nobody can reach it. Test it from another pod:
  `oc exec deploy/hello -- curl -sS -m 5 http://broken-service:8080`

Mend them in the YAML file and apply it again. Changes made directly in a pod disappear with the pod.

<details><summary>Answers</summary>

- The image tag `lagom` does not exist. Use `latest`.
- The service selects `app: broken-servise`, but the pod's label is `app: broken-service`. An empty
  endpoint list is the sign of a selector that matches nothing.

</details>

## Check

`python check.py day1 --cluster`

**You are ready when** you can, without this page: make a deployment with a service and a route, say what
Pending, ImagePullBackOff, CrashLoopBackOff and OOMKilled mean, and know where to look first for each.

Clean up: `oc delete -f cluster/hello.yaml -f broken/1-image.yaml -f broken/2-service.yaml` and `oc delete route hello`.
