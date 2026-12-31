"""Reads a message by its words alone. Free and instant, but less precise than the model (see evals/)."""

import re

from models import Kind

PROMISES = re.compile(r"\b(let me|i'll|we'll|i will|we will|come back to you|get back to you|back to you)\b", re.I)
CLOSES = re.compile(r"^(ok|okay|great|perfect|super|lovely|thanks|thank you|no problem|cool|of course)\b", re.I)


def read(text: str) -> Kind:
    if PROMISES.search(text):
        return "promises"
    if CLOSES.search(text) and "?" not in text and len(text.split()) <= 8:
        return "closes"
    return "hands over"
