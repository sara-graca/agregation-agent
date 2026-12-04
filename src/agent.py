"""ReAct agent: the model calls tools (latin_form, rules_in_period, search_rules, get_rule) until it
calls submit_answer, whose arguments follow OUTPUT_SCHEMA.

Used by run.py when a config has "agent": true. Optional config keys:
    "max_turns": 15        model calls allowed for one word
    "turn_sleep": <s>      pause between two model calls (default: the provider's "sleep")
    "max_input_tokens": N  when the next request would be bigger (estimate), the model is told
                           to submit now and only submit_answer is offered (default: no limit).
                           For Groq's free plan (8K tokens/min, input + output), N ~ 5000.
"""

import json
import time

from .client import HTTPError, call
from .schema import OUTPUT_SCHEMA
from .tools.latin import latin_form
from .tools.rules import get_rule, rules_in_period, search_rules


def _fn(name, description, properties, required):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": properties, "required": required}}}


TOOLS = [
    _fn("latin_form", "Analyse a Latin word: lemma, morphology, transcription with vowel quantities and stress, notes.",
        {"word": {"type": "string", "description": "the Latin etymon, e.g. cantare"}}, ["word"]),
    _fn("rules_in_period", "Every sound-change rule whose dates overlap the period (with its conditions), plus undated rules. Dates are years (negative = BC). Use it to go through the derivation period by period, e.g. century by century.",
        {"date_from": {"type": "integer"}, "date_to": {"type": "integer"}}, ["date_from", "date_to"]),
    _fn("search_rules", "Search the sound-change rules by keywords (French terms or Bourciez symbols, e.g. 'palatalisation' or 'diphtongaison'). A rule is found if it contains at least one word of query; best matches first. Short queries work best. Dates are years (negative = BC).",
        {"query": {"type": "string"}, "date_from": {"type": "integer"}, "date_to": {"type": "integer"}}, []),
    _fn("get_rule", "Full description of one rule (conditions, dates, rule it follows, example).",
        {"rule_id": {"type": "string"}}, ["rule_id"]),
    _fn("submit_answer", "Give the final answer. Call it once, when the derivation is complete.",
        OUTPUT_SCHEMA["properties"], OUTPUT_SCHEMA["required"]),
]

FUNCTIONS = {
    "latin_form": lambda a: latin_form(a["word"]),
    "rules_in_period": lambda a: rules_in_period(a["date_from"], a["date_to"]),
    "search_rules": lambda a: search_rules(a.get("query", ""), a.get("date_from"), a.get("date_to")),
    "get_rule": lambda a: get_rule(a["rule_id"]),
}


def _check_answer(ans: dict) -> str:
    """Empty string if ans fits OUTPUT_SCHEMA well enough for evaluation.py, else the problem."""
    missing = [k for k in OUTPUT_SCHEMA["required"] if k not in ans]
    if missing:
        return f"missing fields: {missing}"
    if not isinstance(ans["steps"], list):
        return "steps must be a list"
    step_keys = OUTPUT_SCHEMA["properties"]["steps"]["items"]["required"]
    for i, st in enumerate(ans["steps"]):
        if not isinstance(st, dict) or any(k not in st for k in step_keys):
            return f"step {i + 1} must have {step_keys}"
    return ""


def _estimate_tokens(last_usage: dict, new_messages: list) -> int:
    """Size of the next request: the last request + its answer (exact, from usage)
    + the messages added since (about 3 characters per token for this text)."""
    known = (last_usage.get("prompt_tokens") or 0) + (last_usage.get("completion_tokens") or 0)
    return known + sum(len(json.dumps(m, ensure_ascii=False)) for m in new_messages) // 3


def _call_with_retry(retries: int, wait: float, **kw) -> dict:
    """call() with retries, so that one refused request doesn't throw away the turns done.
    Retried: rate limits (429), server errors (5xx), network errors, and Groq's 400
    "tool_use_failed" (the model wrote a broken tool call: its fault, not the request's).
    Other 4xx (bad request, key, model) are raised at once."""
    for attempt in range(retries + 1):
        try:
            return call(**kw)
        except Exception as ex:
            fixable = not isinstance(ex, HTTPError) or ex.code == 429 or ex.code >= 500 \
                or "tool_use_failed" in str(ex)
            if not fixable or attempt == retries:
                raise
            pause = wait * 2 ** attempt
            print(f"    call failed ({type(ex).__name__}: {str(ex)[:120]}), retry in {pause:.0f} s")
            time.sleep(pause)


SUBMIT_ONLY = {"type": "function", "function": {"name": "submit_answer"}}


def solve(messages: list, model: str, base_url: str, api_key: str, stream: bool,
          extra: dict, max_turns: int = 15, turn_sleep: float = 0,
          max_input_tokens: int = None, call_retries: int = 5) -> dict:
    """Runs the loop for one word. Returns {prediction, trace, usage, turns, finish}.
    Each model call is retried up to call_retries times (waits 30 s or turn_sleep,
    doubling each time); only then is the error raised (run.py retries the whole word)."""
    messages = list(messages)
    trace, usage = [], {"prompt_tokens": 0, "completion_tokens": 0}
    last_usage, sent, forced = {}, 0, False  # sent: messages included in the last request
    for turn in range(1, max_turns + 1):
        if turn > 1 and turn_sleep:
            time.sleep(turn_sleep)
        if (max_input_tokens and not forced and turn > 1
                and _estimate_tokens(last_usage, messages[sent:]) > max_input_tokens):
            forced = True
            messages.append({"role": "user", "content": "Tu n'as plus de place pour d'autres outils : "
                             "rends maintenant ta meilleure réponse complète avec submit_answer."})
        sent = len(messages)
        print(f"    turn {turn}: waiting for the model...", end="", flush=True)
        t0 = time.time()
        res = _call_with_retry(call_retries, max(turn_sleep, 30), model=model, base_url=base_url,
                               messages=messages, schema=None, api_key=api_key, stream=stream,
                               extra=extra, tools=TOOLS, tool_choice=SUBMIT_ONLY if forced else "required")
        last_usage = res.get("usage") or {}
        print(f" {time.time() - t0:.0f} s, {last_usage.get('prompt_tokens', '?')} tokens in, "
              f"{last_usage.get('completion_tokens', '?')} out", flush=True)
        for k in usage:
            usage[k] += (res.get("usage") or {}).get(k) or 0
        trace.append({"turn": turn, "content": res["content"], "reasoning": res["reasoning"],
                      "tool_calls": res["tool_calls"], "finish_reason": res["finish_reason"],
                      "forced_submit": forced})
        if not res["tool_calls"]:
            print(f"      no tool call; text: {(res['content'] or '')[:150]!r}", flush=True)
            messages.append({"role": "assistant", "content": res["content"] or ""})
            messages.append({"role": "user", "content": "Utilise les outils ; rends la réponse avec submit_answer."})
            continue
        messages.append({"role": "assistant", "content": res["content"] or None, "tool_calls": [
            {"id": c["id"], "type": "function", "function": {"name": c["name"], "arguments": c["arguments"]}}
            for c in res["tool_calls"]]})
        for c in res["tool_calls"]:
            try:
                args = json.loads(c["arguments"] or "{}")
                if c["name"] == "submit_answer":
                    problem = _check_answer(args)
                    print(f"      submit_answer -> {problem or 'accepted'}", flush=True)
                    if not problem:
                        return {"prediction": args, "trace": trace, "usage": usage, "turns": turn, "finish": "forced_submit" if forced else "submitted"}
                    out = {"error": f"invalid answer: {problem}. Fix it and call submit_answer again."}
                elif c["name"] in FUNCTIONS:
                    out = FUNCTIONS[c["name"]](args)
                else:
                    out = {"error": f"unknown tool '{c['name']}'"}
            except Exception as ex:  # bad JSON arguments, tool crash: tell the model
                out = {"error": f"{type(ex).__name__}: {ex}"}
            trace[-1].setdefault("results", []).append({"id": c["id"], "output": out})
            size = len(out) if isinstance(out, list) else ("error" if "error" in out else "ok")
            print(f"      {c['name']}({c['arguments'][:100]}) -> {size}", flush=True)
            messages.append({"role": "tool", "tool_call_id": c["id"],
                             "content": json.dumps(out, ensure_ascii=False)})
    return {"prediction": None, "trace": trace, "usage": usage, "turns": max_turns, "finish": "max_turns"}
