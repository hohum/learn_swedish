"""Day 4. RAG over the staff handbook: split, embed, store, search, then answer.

Run: python rag.py "How many days of holiday do I get?"
"""
import sys
from pathlib import Path

import numpy as np

from llm import EMBEDDING_MODEL, MODEL, client, embedder

HANDBOOK = Path(__file__).resolve().parents[1] / "handbook.md"


def split(text: str) -> list[str]:
    """One chunk for each section of the handbook."""
    # >>> Split at the "## " headings and return the sections without surrounding blank space. Skip what is before the first.
    return [part.strip() for part in text.split("\n## ")[1:]]
    # <<<


def embed(texts: list[str]) -> np.ndarray:
    """One vector for each text, scaled to length 1."""
    vectors = np.array([d.embedding for d in embedder.embeddings.create(model=EMBEDDING_MODEL, input=texts).data])
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


class Store:
    """A vector store in its simplest form. Milvus and pgvector do the same for millions of chunks."""

    def __init__(self, chunks: list[str]):
        self.chunks, self.vectors = chunks, embed(chunks)

    def search(self, question: str, count: int = 2) -> list[str]:
        # >>> Embed the question, multiply it with self.vectors, and return the `count` chunks with the highest scores.
        scores = self.vectors @ embed([question])[0]
        return [self.chunks[i] for i in np.argsort(-scores)[:count]]
        # <<<


def answer(store: Store, question: str) -> str:
    context = "\n\n".join(store.search(question))
    # >>> Ask the model to answer the question from `context` only, and to say "I don't know" if it is not there.
    prompt = ("Answer the question in one sentence, using only this text. If the answer is not in the text, say exactly: "
              f"I don't know.\n\nText:\n{context}\n\nQuestion: {question}")
    reply = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}], temperature=0)
    return reply.choices[0].message.content
    # <<<


if __name__ == "__main__":
    store = Store(split(HANDBOOK.read_text(encoding="utf-8")))
    print(answer(store, " ".join(sys.argv[1:]) or "What happens if I use Anders's mug?"))
