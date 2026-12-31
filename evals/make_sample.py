"""Writes src/sample.py: the demo chats, with every message read by the model and not by hand."""

import json
import pathlib

HERE = pathlib.Path(__file__).parent
recorded = json.loads((HERE / "read_by_model.json").read_text())
chats = json.loads((HERE / "sample.json").read_text())

lines = ['"""Made by evals/make_sample.py. Every person and every message here is invented."""', "", '# The demo stands still at this moment, so the waiting times stay the same.', 'NOW = "2026-03-12T15:00"', "", "CHATS = ["]
for chat in chats:
    lines.append(f'    {{"id": {json.dumps(chat["id"])}, "customer": {json.dumps(chat["customer"])}, "about": {json.dumps(chat["about"])}, "messages": [')
    for message, kind in zip(chat["messages"], recorded[chat["id"]], strict=True):
        lines.append("        " + json.dumps(message | {"kind": kind}, ensure_ascii=False) + ",")
    lines.append("    ]},")
lines.append("]")
(HERE.parent / "src" / "sample.py").write_text("\n".join(lines) + "\n")
