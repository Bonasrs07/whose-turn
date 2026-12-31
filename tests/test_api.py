import pytest
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)
QUESTION = {"by": "customer", "at": "2026-03-10T10:00", "text": "Do you deliver to Leeds?"}


def ask(*messages, now="2026-03-10T15:00"):
    return client.post("/api/turn", json={"messages": list(messages), "now": now})


def test_the_list_starts_with_the_customer_who_waits_longest():
    chats = client.get("/api/chats").json()
    assert [chat["id"] for chat in chats[:2]] == ["lena", "noah"]
    assert [chat["verdict"]["action"] for chat in chats[-3:]] == ["done"] * 3


def test_a_chat_tells_whose_turn_it_was_after_every_message():
    chat = client.get("/api/chats/lena").json()
    assert [turn["side"] for turn in chat["turns"]] == ["shop", "customer", "shop", "shop", "shop"]
    assert chat["messages"][chat["verdict"]["turn"]["because"]]["text"].startswith("Let me ask the driver")


def test_your_own_chat_is_read_by_its_words():
    reading = ask(QUESTION, {"by": "shop", "at": "2026-03-10T11:00", "text": "Let me check with the driver"}).json()
    assert [message["kind"] for message in reading["messages"]] == ["hands over", "promises"]
    assert reading["verdict"] == {"turn": {"side": "shop", "since": "2026-03-10T10:00:00", "because": 1, "promised": True}, "waited_hours": 5.0, "action": "answer"}


def test_a_kind_you_send_is_not_guessed_again():
    assert ask(QUESTION | {"kind": "closes"}).json()["verdict"]["action"] == "done"


@pytest.mark.parametrize(
    "messages",
    [
        [],
        [QUESTION | {"by": "robot"}],
        [QUESTION | {"text": ""}],
        [QUESTION | {"text": "a" * 1001}],
        [QUESTION] * 61,
        [QUESTION | {"at": "2026-03-10T16:00"}],  # later than now
        [QUESTION | {"at": "2020-01-01T10:00"}],  # more than a year
        [QUESTION, QUESTION | {"at": "2026-03-10T11:00Z"}],  # one has a time zone, one has not
    ],
)
def test_bad_input_is_refused_and_not_a_crash(messages):
    assert ask(*messages).status_code == 422


def test_an_unknown_chat_is_not_found():
    assert client.get("/api/chats/nobody").status_code == 404
