"""Whose turn is it? The whole idea of the project is in this file."""

from hours import open_hours_between
from models import Message, Turn, Verdict

LATE_AFTER = 9  # open hours a customer may wait, one working day
FOLLOW_UP_AFTER = 18  # open hours of silence, two working days


def next_turn(turn: Turn | None, message: Message, position: int) -> Turn | None:
    """How one message changes whose turn it is."""
    other = "shop" if message.by == "customer" else "customer"

    if message.kind == "closes":
        # "Great, thanks" does not free the other side from a promise.
        return turn if turn and turn.side == other and turn.promised else None

    promised = message.kind == "promises"
    side = message.by if promised else other
    # Asking twice, or answering "I'll check", does not start the clock again.
    since = turn.since if turn and turn.side == side else message.at
    return Turn(side=side, since=since, because=position, promised=promised)


def turns_after_each(messages: list[Message]) -> list[Turn | None]:
    turn, history = None, []
    for position, message in enumerate(messages):
        turn = next_turn(turn, message, position)
        history.append(turn)
    return history


def verdict(turn: Turn | None, now) -> Verdict:
    if turn is None:
        return Verdict(turn=None, waited_hours=0, action="done")
    waited = open_hours_between(turn.since, now)
    if turn.side == "shop":
        action = "answer now" if waited > LATE_AFTER else "answer"
    else:
        action = "follow up" if waited > FOLLOW_UP_AFTER else "wait"
    return Verdict(turn=turn, waited_hours=round(waited, 1), action=action)
