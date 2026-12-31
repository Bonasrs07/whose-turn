"""How often is "whose turn is it" right? Run with: uv run evals/run.py  (add --live to ask the model again)"""

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "src"))

import words  # noqa: E402
from models import Message  # noqa: E402
from turns import turns_after_each  # noqa: E402

RECORDED = HERE / "read_by_model.json"
SETS = {"sample": "10 chats of the demo", "held_out": "8 chats kept aside"}


def sides(chat, kinds):
    """Whose turn it is after each message, when the messages are read as `kinds`."""
    messages = [Message(**message | {"kind": kind}) for message, kind in zip(chat["messages"], kinds, strict=True)]
    return [turn and turn.side for turn in turns_after_each(messages)]


def compare(chats, recorded):
    ways = {
        "whoever did not write last": lambda chat: ["hands over"] * len(chat["messages"]),
        "words": lambda chat: [words.read(message["text"]) for message in chat["messages"]],
        "model": lambda chat: recorded[chat["id"]],
    }
    score = {way: {"after each message": 0, "at the end": 0} for way in ways}
    for chat in chats:
        truth = sides(chat, [message["kind"] for message in chat["messages"]])
        for way, read in ways.items():
            guess = sides(chat, read(chat))
            score[way]["after each message"] += sum(a == b for a, b in zip(truth, guess, strict=True))
            score[way]["at the end"] += truth[-1] == guess[-1]
    return score


def load(name):
    return json.loads((HERE / f"{name}.json").read_text())


if __name__ == "__main__":
    if "--live" in sys.argv:
        import model

        kinds = {chat["id"]: model.read(chat["messages"]) for name in SETS for chat in load(name)}
        RECORDED.write_text("{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in kinds.items()) + "\n}\n")

    for name, title in SETS.items():
        chats = load(name)
        messages = sum(len(chat["messages"]) for chat in chats)
        print(f"\n{title}, {messages} messages")
        for way, score in compare(chats, load("read_by_model")).items():
            print(f"  {way:<28}{score['after each message']:>3} of {messages} messages, {score['at the end']:>2} of {len(chats)} chats")
