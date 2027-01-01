"""The connection to a served model. Every lab uses it, so you can switch from your laptop to the cluster:

LLM_URL    for example http://127.0.0.1:11434/v1 (Ollama, the default) or https://<your endpoint>/v1
LLM_MODEL  the model name the server uses     LLM_KEY  the token, if the endpoint needs one
"""
import os

from openai import OpenAI

MODEL = os.environ.get("LLM_MODEL", "gemma4:e4b")
EMBEDDING_MODEL = os.environ.get("EMBEDDING_MODEL", "nomic-embed-text")
client = OpenAI(base_url=os.environ.get("LLM_URL", "http://127.0.0.1:11434/v1"), api_key=os.environ.get("LLM_KEY", "none"))
# Embeddings can come from another server than the chat model.
embedder = OpenAI(base_url=os.environ.get("EMBEDDING_URL", "http://127.0.0.1:11434/v1"), api_key=os.environ.get("LLM_KEY", "none"))
