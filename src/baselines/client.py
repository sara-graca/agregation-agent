"""Minimal OpenAI-compatible chat client (stdlib only).

Streaming keeps the connection active while a model thinks, so a slow server
doesn't drop long requests. Some providers (Groq) don't allow streaming with
json_schema, hence `stream=False`.
"""

import json
import urllib.error
import urllib.request
from typing import Optional


class HTTPError(RuntimeError):
    def __init__(self, code: int, body: str):
        super().__init__(f"HTTP {code}: {body[:500]}")
        self.code = code


def call(model: str, base_url: str, messages: list, schema: dict,
         api_key: Optional[str] = None, stream: bool = True,
         extra: Optional[dict] = None, timeout: int = 300) -> dict:
    """Returns {content, reasoning, finish_reason, usage}. Raises on HTTP/network errors.

    `extra` is merged into the request body (provider-specific params).
    With streaming, `timeout` is the max silence between two chunks.
    """
    body = {
        "model": model,
        "messages": messages,
        "response_format": {
            "type": "json_schema",
            "json_schema": {"name": "derivation", "strict": True, "schema": schema},
        },
    }
    if stream:
        body.update(stream=True, stream_options={"include_usage": True})
    body.update(extra or {})
    # Cloudflare (Groq) blocks the default Python-urllib User-Agent (error 1010)
    headers = {"Content-Type": "application/json", "User-Agent": "baseline-client/0.1"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    req = urllib.request.Request(f"{base_url.rstrip('/')}/chat/completions",
                                 data=json.dumps(body).encode(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return _read_stream(r) if stream else _read_full(json.load(r))
    except urllib.error.HTTPError as e:
        raise HTTPError(e.code, e.read().decode(errors="replace")) from e


def _reasoning(d: dict) -> str:
    return d.get("reasoning_content") or d.get("reasoning") or ""


def _read_full(data: dict) -> dict:
    choice = data["choices"][0]
    msg = choice["message"]
    return {"content": msg.get("content") or "", "reasoning": _reasoning(msg) or None,
            "finish_reason": choice.get("finish_reason"), "usage": data.get("usage")}


def _read_stream(r) -> dict:
    content, reasoning, finish_reason, usage = [], [], None, None
    for raw in r:
        line = raw.decode("utf-8").strip()
        if not line.startswith("data:"):
            continue
        data = line[5:].strip()
        if data == "[DONE]":
            break
        chunk = json.loads(data)
        usage = chunk.get("usage") or usage
        for choice in chunk.get("choices") or []:
            delta = choice.get("delta") or {}
            content.append(delta.get("content") or "")
            reasoning.append(_reasoning(delta))
            finish_reason = choice.get("finish_reason") or finish_reason
    return {"content": "".join(content), "reasoning": "".join(reasoning) or None,
            "finish_reason": finish_reason, "usage": usage}
