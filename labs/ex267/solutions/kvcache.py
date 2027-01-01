"""Day 3. See the KV cache grow: load the same model with a short and a long context, and compare the memory.

Needs Ollama on this computer. Run: python kvcache.py
On vLLM, --max-model-len sets the longest context, and the cache also has to hold many conversations at once.
"""
import os

import requests

from llm import MODEL

OLLAMA = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")


def memory_mb(context: int) -> float:
    """Load the model with this context length and ask Ollama how much GPU memory it reports."""
    # >>> POST to {OLLAMA}/api/generate with model MODEL, prompt "hej", stream False and
    # >>> options {"num_ctx": context, "num_predict": 1}. Then the line below can read the size.
    requests.post(f"{OLLAMA}/api/generate", timeout=180, json={
        "model": MODEL, "prompt": "hej", "stream": False, "options": {"num_ctx": context, "num_predict": 1}}).raise_for_status()
    # <<<
    loaded = requests.get(f"{OLLAMA}/api/ps", timeout=10).json()["models"]
    return next(m["size"] for m in loaded if m["name"] == MODEL) / 1e6


if __name__ == "__main__":
    for context in (4096, 16384, 32768):
        print(f"Context of {context:6} tokens: {memory_mb(context):6.0f} MB")
