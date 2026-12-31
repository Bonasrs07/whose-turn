from datetime import datetime

import pytest

from models import Message
from turns import turns_after_each, verdict

TUESDAY_10 = datetime(2026, 3, 10, 10)
KINDS = {"h": "hands over", "p": "promises", "x": "closes"}


def chat(script):
    """ "c:h s:p" is a customer who hands over and then a shop that promises, one hour apart."""
    sides = {"c": "customer", "s": "shop"}
    steps = [step.split(":") for step in script.split()]
    return [Message(by=sides[by], kind=KINDS[kind], at=TUESDAY_10.replace(hour=10 + n), text="...") for n, (by, kind) in enumerate(steps)]


@pytest.mark.parametrize(
    ("script", "side"),
    [
        ("c:h", "shop"),  # a question
        ("c:h s:h", "customer"),  # answered with a price
        ("c:h s:p", "shop"),  # "I'll check"
        ("c:h s:p c:x", "shop"),  # "great, thanks" does not end the promise
        ("c:h s:p c:h", "shop"),  # "any news?"
        ("c:h s:h c:p", "customer"),  # "I need to measure first"
        ("c:h s:h c:p s:x", "customer"),  # "take your time"
        ("c:h s:h c:x", None),  # "thanks, bye"
        ("c:h s:h c:x s:x", None),
        ("c:h c:x", None),  # "never mind, found it"
        ("c:h s:h c:x c:h", "shop"),  # and then one more question
    ],
)
def test_whose_turn(script, side):
    turn = turns_after_each(chat(script))[-1]
    assert (turn and turn.side) == side


def test_the_clock_starts_when_the_turn_changes_sides():
    turn = turns_after_each(chat("c:h s:h c:h s:p c:h"))[-1]
    assert turn.since.hour == 12  # the question, not the promise and not the reminder
    assert turn.because == 4  # the reminder is the newest proof


@pytest.mark.parametrize(
    ("script", "day", "action"),
    [("c:h", 10, "answer"), ("c:h", 12, "answer now"), ("c:h s:h", 11, "wait"), ("c:h s:h", 16, "follow up"), ("c:h s:h c:x", 30, "done")],
)
def test_what_to_do(script, day, action):
    turn = turns_after_each(chat(script))[-1]
    assert verdict(turn, datetime(2026, 3, day, 15)).action == action
