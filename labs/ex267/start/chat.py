"""Day 4. The simplest generative application: one question, one streamed answer.

Run: python chat.py "Why do Swedes eat lunch at eleven?"
"""
import sys
import time

from llm import MODEL, client


def ask(question: str) -> str:
    """Wait for the whole answer."""
    # TASK 1: Call client.chat.completions.create with MODEL and one user message. Return the answer's text.
    raise NotImplementedError("Task 1 in this file")


def stream(question: str):
    """Yield the answer piece by piece, while the model writes it."""
    # TASK 2: Make the same call with stream=True. Loop over the chunks and yield each piece of text that is not empty.
    raise NotImplementedError("Task 2 in this file")


if __name__ == "__main__":
    started, first = time.monotonic(), None
    for piece in stream(" ".join(sys.argv[1:]) or "Explain fika in two sentences."):
        first = first or time.monotonic() - started
        print(piece, end="", flush=True)
    print(f"\n\nFirst words after {first:.1f} s, everything after {time.monotonic() - started:.1f} s")
