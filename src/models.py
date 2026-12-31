from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, Field

Side = Literal["customer", "shop"]

# What a message does with the ball. This is the only thing that needs reading.
#   hands over: a question, an answer, a price, a photo. The other side goes next.
#   promises:   "I'll come back to you". The sender keeps the ball.
#   closes:     "Thanks, see you Friday". Nothing more to do.
Kind = Literal["hands over", "promises", "closes"]


class Message(BaseModel):
    by: Side
    at: datetime
    text: Annotated[str, Field(min_length=1, max_length=1000)]
    kind: Kind | None = None


class Turn(BaseModel):
    side: Side
    since: datetime
    because: int  # position of the message that shows it
    promised: bool = False


class Verdict(BaseModel):
    turn: Turn | None
    waited_hours: float  # only hours in which the shop is open
    action: Literal["answer now", "answer", "follow up", "wait", "done"]
