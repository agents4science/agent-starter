"""Minimal helper for the course gateway. Any OpenAI-compatible client works
too; this exists so week 1 needs zero client-library knowledge."""

import os

import requests

GATEWAY = os.environ.get("AGENTS_GATEWAY_URL", "https://gateway.agents4science.dev")
KEY = os.environ.get("AGENTS_GATEWAY_KEY", "")
DEFAULT_MODEL = os.environ.get("AGENTS_MODEL", "frontier-general")


def chat(messages, model=DEFAULT_MODEL, headers=None, metadata=None, **kwargs):
    """One chat completion via the course gateway. Returns the reply text.

    Pass ``headers=t.headers`` and ``metadata=t.metadata`` from a
    course_kit.trace session so the call lands in your named trace.
    """
    if not KEY:
        raise RuntimeError("set AGENTS_GATEWAY_KEY to your personal key")
    # Reasoning models spend output tokens on thinking before the reply; a
    # small max_tokens returns content=None with the budget consumed invisibly.
    kwargs.setdefault("max_tokens", 2048)
    body = {"model": model, "messages": messages, **kwargs}
    if metadata:
        body["metadata"] = metadata
        body["user"] = metadata.get("student", "")
    for _ in range(2):  # argonne-coder sometimes sends an empty reply, so ask once more
        r = requests.post(f"{GATEWAY}/v1/chat/completions",
                          headers={"Authorization": f"Bearer {KEY}", **(headers or {})},
                          json=body, timeout=120)
        r.raise_for_status()
        choice = r.json()["choices"][0]
        content = choice["message"]["content"]
        if content or choice["finish_reason"] == "length":
            break
    if not content:
        raise RuntimeError(
            f"model returned no text (finish_reason: {choice['finish_reason']}). "
            "If that says length, reasoning used up max_tokens before the reply: "
            "retry with a larger max_tokens. Otherwise run it again or try another model")
    return content
