"""Asks a model on Workers AI what each message does. It reads a whole chat at once, because "ok" needs context."""

import json
import os
import urllib.request

MODEL = "@cf/google/gemma-4-26b-a4b-it"

TASK = """You read a chat between a customer and a furniture workshop. For every message, say what it does with the turn:

- "hands over": the other side should react next. A question, an answer to a question, a price, a photo, a complaint, a wish.
- "promises": the sender says that they will do something and come back, for example check, ask someone, measure, think about it or call. The sender goes next.
- "closes": the sender needs nothing more and promises nothing. Thanks, a goodbye, a yes to a fixed date, or a final no.

If a message has several parts, a promise to come back wins over the rest, and a question wins over thanks.
Answer in JSON with one entry per message, in order."""

SCHEMA = {
    "type": "object",
    "properties": {
        "kinds": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"n": {"type": "integer"}, "kind": {"type": "string", "enum": ["hands over", "promises", "closes"]}},
                "required": ["n", "kind"],
                "additionalProperties": False,
            },
        }
    },
    "required": ["kinds"],
    "additionalProperties": False,
}


def request_body(messages):
    chat = "\n".join(f"{n}. {m['by']}: {m['text']}" for n, m in enumerate(messages, 1))
    return {
        "messages": [{"role": "system", "content": TASK}, {"role": "user", "content": chat}],
        "temperature": 0,
        "max_tokens": 600,
        "chat_template_kwargs": {"enable_thinking": False},
        "response_format": {"type": "json_schema", "json_schema": {"name": "kinds", "strict": True, "schema": SCHEMA}},
    }


def read(messages):
    account, token = os.environ["CLOUDFLARE_ACCOUNT_ID"], os.environ["CLOUDFLARE_API_TOKEN"]
    request = urllib.request.Request(
        f"https://api.cloudflare.com/client/v4/accounts/{account}/ai/run/{MODEL}",
        data=json.dumps(request_body(messages)).encode(),
        headers={"authorization": f"Bearer {token}", "content-type": "application/json"},
    )
    with urllib.request.urlopen(request) as response:
        content = json.load(response)["result"]["choices"][0]["message"]["content"]
    kinds = [entry["kind"] for entry in json.loads(content)["kinds"]]
    if len(kinds) != len(messages):
        raise ValueError(f"{len(messages)} messages went in and {len(kinds)} came back")
    return kinds
