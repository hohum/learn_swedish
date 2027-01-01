"""Day 3. Is a compressed model still good enough? Ask both versions the same questions and count right answers.

Get the two models first:  ollama pull qwen2.5:0.5b-instruct-fp16   and   ollama pull qwen2.5:0.5b-instruct-q4_K_M
Run: python compare.py
"""
import re

from llm import client

ORIGINAL, COMPRESSED = "qwen2.5:0.5b-instruct-fp16", "qwen2.5:0.5b-instruct-q4_K_M"
QUESTIONS = [(f"What is {a} + {b}?", a + b) for a, b in
             ((3, 4), (12, 9), (25, 17), (48, 36), (77, 15), (130, 45), (208, 94), (365, 128), (512, 289), (999, 11))]
QUESTIONS += [(f"What is {a} times {b}?", a * b) for a, b in
              ((3, 4), (6, 7), (8, 9), (11, 5), (12, 12), (15, 6), (21, 4), (13, 7), (25, 8), (32, 3))]


def right(reply: str, expected: int) -> bool:
    """The last number in the reply is the answer."""
    numbers = re.findall(r"\d+", reply.replace(",", ""))
    return bool(numbers) and int(numbers[-1]) == expected


def score(model: str) -> float:
    """The share of right answers, from 0 to 1."""
    # >>> Ask `model` every question in QUESTIONS with temperature=0, and return the share for which right() is true.
    good = 0
    for question, expected in QUESTIONS:
        reply = client.chat.completions.create(model=model, messages=[{"role": "user", "content": question}], temperature=0)
        good += right(reply.choices[0].message.content, expected)
    return good / len(QUESTIONS)
    # <<<


if __name__ == "__main__":
    for model in (ORIGINAL, COMPRESSED):
        print(f"{model:32} {score(model):.0%} right")
    print("Twenty questions show the method, not the truth. Real benchmarks use hundreds or thousands.")
