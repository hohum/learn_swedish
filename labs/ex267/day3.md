# Lab 3: memory, compression, evaluation and monitoring

**Where:** your computer; the cluster parts need a GPU or an administrator. **Time:** about 4 hours.
**Before:** [part A](README.md#part-a-your-computer-about-30-minutes-mostly-downloads), and Wednesday in the story.

## 1. See the KV cache grow

Do the task in `start/kvcache.py`. Before you run it, write down a guess: when the context goes from 4,096 to 32,768 tokens,
does the memory become 8 times as large? Run it. Explain the answer: which part grew and which did not?

Now do `weights_gb` in `start/monitor.py` and work these out first by hand:

| Model | Weights | Fits on 24 GB with room for the cache? |
|---|---|---|
| 8 billion parameters, 16 bits | | |
| 8 billion, 4 bits | | |
| 20 billion, 16 bits, on two cards | | |

<details><summary>Answers</summary>

The weights stay the same and only the cache grows, so the total grows far less than 8 times.
16 GB, yes. 4 GB, easily. 40 GB, so 20 GB on each card: it fits, but with little room for the cache.

</details>

## 2. Compare before and after

Do the task in `start/compare.py` and run it. It asks a 16-bit and a 4-bit version the same questions. Would you
deploy the small one? What would you have to test first for your own users?

## 3. Compress a model yourself

LLM Compressor needs its own environment, because its packages clash with the others:

```powershell
py -3.12 -m venv .venv-compress
.venv-compress\Scripts\Activate.ps1
pip install llmcompressor==0.16.0 "lm_eval[api]==0.4.13"
```

Do the task in `start/compress.py` and run it. It downloads about 1 GB, and took under 3 minutes here. Compare the sizes.

## 4. A real benchmark

In the same environment, with Ollama running:

```powershell
lm_eval run --model local-chat-completions --tasks gsm8k --limit 10 --apply_chat_template --model_args "model=qwen2.5:0.5b-instruct-q4_K_M,base_url=http://127.0.0.1:11434/v1/chat/completions,num_concurrent=4"
```

The first start can take several minutes. This tiny model gets about one in ten right. Look at the `Stderr`
column: with ten questions, the result says very little. Run it for the 16-bit version too.

## 5. Drift and bias by hand

Do the last three tasks in `start/monitor.py` and run it. Then answer:

- Which columns drift in January, and why does `weekday` not?
- SPD is -0.20 and DIR is 0.60. Who is treated worse, and do the numbers say why?
- There is an alarm for drift. What do you do next?

Check: `python check.py day3`

## 6. Full cluster: vLLM

Find your vLLM runtime's name and correct it in `cluster/llm-vllm.yaml`, then apply the file. Follow the log while it starts.
Find the lines about the KV cache: its size, and how many requests fit at the same time.

Change one thing at a time, write down your guess, and read the log again:

| Change | Guess | What happened |
|---|---|---|
| `--max-model-len` 4096 → 8192 | | |
| `--max-num-seqs` 16 → 2 | | |
| `--gpu-memory-utilization` 0.8 → 0.4 | | |
| `--tensor-parallel-size` 1 → 2, with one GPU | | |

The last one fails. Read how it fails, so that you recognise it. Look at the **Endpoint performance** tab as well.

**No cluster with a GPU?** vLLM also runs on Linux with an NVIDIA card, for example in WSL:
`pip install vllm`, then `vllm serve Qwen/Qwen2.5-0.5B-Instruct --max-model-len 4096 --max-num-seqs 16`.
The flags are the same. (Not tested for this guide.)

## 7. Full cluster: evaluation, TrustyAI and Grafana

- **Evaluation job:** correct the address in `cluster/lmeval.yaml` and apply it. An administrator must allow the job
  to go online. Read the result:
  `oc get lmevaljobs.trustyai.opendatahub.io llm-quality -o template --template='{{.status.results}}'`
- **TrustyAI:** in a project with **predictive** models only, apply `cluster/trustyai.yaml`, or tick **Enable model bias
  monitoring** on the project's **Settings** tab. With RawDeployment, the administrator must also set up the
  certificate for the logger: look for "TrustyAI integration with KServe RawDeployment" in the documentation.
  Send the model July data as training data, then January data, and ask for the drift:

  ```bash
  TOKEN=$(oc whoami -t); ROUTE=https://$(oc get route/trustyai-service --template={{.spec.host}})
  curl -sk -H "Authorization: Bearer $TOKEN" $ROUTE/info
  curl -sk -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
    $ROUTE/metrics/drift/meanshift/request -d '{"modelId": "buns", "referenceTag": "TRAINING"}'
  ```
- **Grafana:** follow "Deploying a Grafana metrics dashboard" in the documentation. Find response time,
  number of requests and GPU memory.

Check: `python check.py day3 --cluster`

**You are ready when** you can work out the memory for a model on paper, choose the right vLLM setting for a
symptom, and explain the difference between drift, bias and poor performance.
