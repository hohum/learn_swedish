"""Day 4. Guardrails on both sides of the model: check the question before it is sent, and the answer before it is shown.

Run: python guardrails.py "My personal number is 850709-9805"
"""
import re
import sys

PERSONAL_NUMBER = re.compile(r"\b(?:\d{2})?\d{6}[-+ ]?\d{4}\b")
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
HARMFUL = ("violence", "explosive")
REFUSAL = "Sorry, I can't help with that. (Stopped by a guardrail.)"


def problem(text: str) -> str | None:
    """Say what is wrong with a text, or None if it is fine."""
    # >>> Return "sensitive data" for a personal number or an e-mail address, "harmful content" for a word in HARMFUL
    # >>> (ignore upper and lower case), and otherwise None.
    if PERSONAL_NUMBER.search(text) or EMAIL.search(text):
        return "sensitive data"
    if any(word in text.lower() for word in HARMFUL):
        return "harmful content"
    return None
    # <<<


def guarded(question: str, model) -> str:
    """Ask `model` (a function from question to answer), with a check on each side."""
    # >>> Return REFUSAL without calling the model if the question has a problem. Otherwise call the model, and return
    # >>> REFUSAL if the answer has a problem.
    if problem(question):
        return REFUSAL
    reply = model(question)
    return REFUSAL if problem(reply) else reply
    # <<<


if __name__ == "__main__":
    from chat import ask
    print(guarded(" ".join(sys.argv[1:]) or "What is a good fika?", ask))
