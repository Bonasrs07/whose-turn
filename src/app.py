from datetime import datetime, timedelta
from typing import Annotated

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, model_validator

import words
from models import Message, Turn, Verdict
from sample import CHATS, NOW
from turns import turns_after_each, verdict

app = FastAPI(title="Whose Turn", description="Demo with invented chats.", docs_url="/api/docs", openapi_url="/api/openapi.json", redoc_url=None)


class Conversation(BaseModel):
    messages: Annotated[list[Message], Field(min_length=1, max_length=60)]
    now: datetime

    @model_validator(mode="after")
    def in_order(self):
        times = [message.at for message in self.messages] + [self.now]
        if len({time.tzinfo is None for time in times}) > 1:
            raise ValueError("either all times have a time zone or none has")
        if times != sorted(times):
            raise ValueError("messages must be in order, and none may be later than now")
        if times[-1] - times[0] > timedelta(days=366):
            raise ValueError("a conversation may cover one year at most")
        return self


class Reading(BaseModel):
    verdict: Verdict
    messages: list[Message]
    turns: list[Turn | None]  # whose turn it was after each message


class Chat(BaseModel):
    id: str
    customer: str
    about: str
    verdict: Verdict
    last_message: str


def read(conversation: Conversation) -> Reading:
    for message in conversation.messages:
        message.kind = message.kind or words.read(message.text)
    turns = turns_after_each(conversation.messages)
    return Reading(verdict=verdict(turns[-1], conversation.now), messages=conversation.messages, turns=turns)


def urgency(chat: Chat) -> tuple:
    """The shop's own turns first, then customers to follow up, the longest wait on top."""
    order = ["answer now", "answer", "follow up", "wait", "done"]
    return order.index(chat.verdict.action), -chat.verdict.waited_hours


SAMPLE = {chat["id"]: chat | read(Conversation(messages=chat["messages"], now=NOW)).model_dump() for chat in CHATS}


# These functions are async because Workers has no threads, and FastAPI runs plain ones in a thread.
@app.get("/api/chats")
async def list_chats() -> list[Chat]:
    chats = [Chat(**chat | {"last_message": chat["messages"][-1]["text"]}) for chat in SAMPLE.values()]
    return sorted(chats, key=urgency)


@app.get("/api/chats/{chat_id}")
async def one_chat(chat_id: str) -> Reading:
    if chat_id not in SAMPLE:
        raise HTTPException(404, "There is no chat with this id.")
    return Reading(**SAMPLE[chat_id])


@app.post("/api/turn")
async def whose_turn(conversation: Conversation) -> Reading:
    """Send any conversation. Messages without a `kind` are read by their words. Nothing is saved."""
    return read(conversation)
