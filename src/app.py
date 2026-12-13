from __future__ import annotations

import os
from src.guard import FENCE, RULE, allow, check_secrets, fence


def one_call(messages, tools=None, **_):
    return {"content": "Stub response", "tool_calls": [], "usage": {"cost_usd": 0.0}}


def answer_for(user_id: str, question: str, listing_description: str = "") -> str:
    if not allow(user_id):
        raise PermissionError("429 Slow down.")
    messages = [
        {"role": "system", "content": f"You are the UniMarket listing assistant. {RULE}"},
        {"role": "user", "content": f"LISTING:\n{fence(listing_description)}\n\nQUESTION: {question}"},
    ]
    result = one_call(messages)
    return result["content"]


if __name__ == "__main__":
    check_secrets(os.environ)
