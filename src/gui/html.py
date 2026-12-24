"""HTML pieces of the web interface. Everything that comes from a file or a model is escaped."""

import html
import json
import re

from ..change_metric import score_word
from ..evaluation import score_entry
from ..tools.check import _show, _units, diff_units
from ..tools.rules import BY_ID

esc = lambda x: html.escape(str(x if x is not None else ""))

TAGS = {"diacritic": ("1 diacritic differs", "{} diacritics differ"),
        "substituted_chars": ("1 sound differs", "{} sounds differ"),
        "extra_chars": ("1 sound too many", "{} sounds too many"),
        "missing_chars": ("1 sound missing", "{} sounds missing"),
        "stress": "stress differs", "quantity": "vowel length differs", "tie_bar": "tie bar differs",
        "parentheses": "parentheses differ", "missing_brackets": "no brackets", "ipa_symbol": "IPA symbol",
        "wrong_date": "other date", "out_of_order": "out of order", "unrelated": "very different form"}


def date(text: str) -> str:
    """The date of a step, without the source that some rules add in brackets."""
    return esc((text or "").split(" (")[0])


def table(head: list, rows: list, cls: str = "") -> str:
    body = "".join(f"<tr class='{c}'>" + "".join(f"<td>{x}</td>" for x in cells) + "</tr>" for c, cells in rows)
    return (f"<div class='scroll'><table class='{cls}'><thead><tr>{''.join(f'<th>{h}</th>' for h in head)}</tr></thead>"
            f"<tbody>{body}</tbody></table></div>")


def message(text: str, kind: str = "info") -> str:
    """text is HTML written here, with its variable parts already escaped."""
    return f"<p class='message {kind}'>{text}</p>"


def pretty(x) -> str:
    return x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, indent=1)


def form(text: str, before: str = "") -> str:
    """A form in Bourciez notation, with what changed since the form before in colour."""
    if not before:
        return f"<span class='bz'>{esc(text)}</span>"
    old, new = _units(before), _units(text)
    changed = {id(u) for _, added in diff_units(old, new) for u in added}
    if "".join(_show(u) for u in new) != text.strip("[]"):  # a form with other signs: shown as it is
        return form(text)
    return "<span class='bz'>[" + "".join(
        f"<mark>{esc(_show(u))}</mark>" if id(u) in changed else esc(_show(u)) for u in new) + "]</span>"


def tags_text(tags: list) -> str:
    out = []
    for tag in tags:
        name, _, n = tag.partition(":")
        text = TAGS.get(name, name.replace("_", " "))
        out.append((text[0] if n == "1" else text[1].format(n)) if isinstance(text, tuple) else text)
    return ", ".join(dict.fromkeys(out))


def rule_of(text: str) -> tuple:
    """(name, rule, reason) when an explanation names a rule of the table, else (None, None, None)."""
    m = re.match(r"(.*?) \((\w+)\) : (.*)", text or "", re.S)
    rule = BY_ID.get(m[2]) if m and len(m[1]) <= 60 and " / " not in m[3] else None
    return (m[1], rule, m[3].strip()) if rule else (None, None, None)


def explanation(text: str) -> str:
    """'nasalisation (nasal_a) : a + n/m > ã', with the conditions of the rule on demand.
    Any other long text is cut to its beginning and opens on click."""
    name, rule, reason = rule_of(text)
    if not rule:
        text = " ".join((text or "").split())
        if len(text) <= 80:
            return esc(text)
        return f"<details class='rule'><summary>{esc(text[:60].rsplit(' ', 1)[0])} …</summary><p>{esc(text)}</p></details>"
    source = re.sub(r"\bL\b", "Léonard", re.sub(r"\bS\b", "Straka", rule["source"]))
    lines = [f"Rule: <span class='bz'>{esc(rule['change'])}</span>", f"When: {esc(rule['conditions'])}", f"Source: {esc(source)}"]
    if reason and reason != rule["change"]:
        lines.append(f"The model's reason: {esc(reason)}")
    return f"<details class='rule'><summary>{esc(name)}</summary><p>{'<br>'.join(lines)}</p></details>"


# ---------- one derivation ----------

def headline(pred: dict, etymon: str, french: str) -> str:
    return (f"<div class='headline'><div><small>{esc(etymon)}</small>{form(pred.get('latin_form', ''))}</div>"
            f"<div class='arrow' aria-hidden='true'></div>"
            f"<div><small>{esc(french) or 'modern French'}</small>{form(pred.get('final_form', ''))}</div></div>")


def score_line(entry: dict, changes: dict, final: str) -> str:
    """The comparison with the jury in one sentence."""
    word = lambda ok: "<b class='ok'>right</b>" if ok else "<b class='bad'>wrong</b>"
    found, jury, _, _ = changes["counts"]
    ok = entry["transformations"]["final_form"] == 1
    return (f"<p class='score'>Latin form {word(not entry['etymon']['tags'])}, final form "
            f"{word(ok)}{'' if ok else f' (the jury has {form(final)})'}, <b>{found} of the jury's {jury} changes</b> found.</p>")


def merge_repeats(steps: list) -> list:
    """Steps in a row with the same form become one, as in the evaluation, with all their explanations."""
    out = []
    for s in steps:
        forms = s.get("forms") or [s["form"]]
        if out and out[-1]["forms"] == forms:
            out[-1]["why"].append(s.get("explanation"))
        else:
            out.append({"date": s.get("date"), "forms": forms, "form": forms[0], "why": [s.get("explanation")]})
    return out


def _rows(steps: list, entry: dict) -> list:
    """The steps of the system and of the jury in one list: (step or None, its mark, jury step or None).
    A step that matches no jury step is shown next to the closest one, if no other step has it."""
    marks = entry["transformations"]["steps"]
    partner = {m["gold_step"]: i for i, m in enumerate(marks) if m["status"] in ("exact", "near")}
    for i, m in enumerate(marks):
        if m["status"] == "wrong" and "unrelated" not in m["tags"]:
            partner.setdefault(m["gold_step"], i)
    jury_of = {i: j for j, i in partner.items()}
    rows, shown = [], 0
    for i, step in enumerate(steps):
        j = jury_of.get(i)
        for k in range(shown + 1, (j or shown) + 1):  # jury steps passed over, that no step matches
            if k not in partner:
                rows.append((None, None, k))
        shown = max(shown, j or 0)
        rows.append((step, marks[i], j))
    return rows + [(None, None, k) for k in range(shown + 1, len(entry["jury_steps"]) + 1) if k not in partner]


def derivation(pred: dict, etymon: str, french: str, gold: dict = None, compare: bool = False,
               who: str = "the system") -> str:
    """The whole answer. For a word of the exam, one line says how it compares with the jury's answer,
    and compare=True puts the jury's steps beside it."""
    out = [headline(pred, etymon, french)]
    if gold:
        entry = score_entry(pred, gold)
        out.append(score_line(entry, score_word(pred, gold), gold["final_form"]))
    if any(rule_of(s.get("explanation"))[1] for s in pred.get("steps", [])):
        out.append("<p class='dim'>The names, conditions and sources of the changes come from our table of rules. "
                   "Click a change to see its rule.</p>")
    else:
        out.append("<p class='dim'>The model wrote these forms and explanations itself, so they can be wrong.</p>")
    if not (gold and compare):
        rows, before = [], pred.get("latin_form", "")
        for s in pred.get("steps", []):
            rows.append(("", [date(s.get("date")), form(s.get("form", ""), before), explanation(s.get("explanation"))]))
            before = s.get("form", "")
        return "".join(out) + table(["Date", "Form", "Change"], rows, "steps")

    steps = merge_repeats(pred["steps"])
    jury_dates = [s["date"] for s in merge_repeats(gold["steps"])]
    rows, before = [], pred.get("latin_form", "")
    for step, mark, j in _rows(steps, entry):
        jury = form(entry["jury_steps"][j - 1]) if j else ""
        if j and jury_dates[j - 1] not in ("", "—"):
            jury += f" <small>{esc(jury_dates[j - 1])}</small>"
        if step is None:
            rows.append(("missing", ["", "", "", jury, f"<b class='bad'>Not found by {esc(who.split(',')[0])}</b>"]))
            continue
        if mark["status"] in ("exact", "near"):
            note = tags_text(mark["tags"])
            verdict = ("<b class='ok'>Same form</b>" if mark["status"] == "exact" else "<b class='near'>Close</b>") \
                + (f" <small>{esc(note)}</small>" if note else "")
        elif j:
            verdict = f"<b class='near'>Different</b> <small>{esc(tags_text(mark['tags']))}</small>"
        else:
            verdict = "<b class='dim'>No matching form</b>"
        rows.append(("", [date(step.get("date")), form(step["form"], before),
                          explanation(" / ".join(dict.fromkeys(w for w in step["why"] if w))), jury, verdict]))
        before = step["form"]
    out.append(table(["Date", f"Form given by {esc(who)}", "Change", "Correct form (jury)", "Comparison"], rows, "steps jury"))
    return "".join(out)


# ---------- the trace of a run ----------

def _call_result(name: str, out) -> tuple:
    """(one line, css class) for the result of a tool call."""
    if isinstance(out, list):
        return f"{len(out)} {'rule' if name == 'rules_in_period' else 'result'}{'s' * (len(out) != 1)}", ""
    if not isinstance(out, dict):
        return "done", ""
    if out.get("error"):
        return f"error: {out['error']}", "bad"
    if out.get("status") == "refused":
        return out.get("message") or "refused", "bad"
    if out.get("status") == "applied":
        return f"applied: {out.get('changed', '')} → {out.get('current_form', '')}" + (
            f" (warning: {out['warning']})" if out.get("warning") else ""), "ok"
    return out.get("message") or out.get("new_form") or out.get("status") or "done", ""


def _arguments(raw) -> tuple:
    try:
        args = json.loads(raw or "{}")
    except json.JSONDecodeError:
        return str(raw), raw
    if not isinstance(args, dict):
        return str(args), args
    return ", ".join(f"{k}: {v}" for k, v in args.items() if not isinstance(v, (list, dict)) and len(str(v)) < 60), args


def trace_summary(rec: dict) -> str:
    """The run in one sentence."""
    turns, usage = rec.get("trace") or [], rec.get("usage") or {}
    results = [x["output"] for t in turns for x in t.get("results") or []]
    refused = sum(isinstance(x, dict) and x.get("status") == "refused" for x in results)
    calls = rec["turns"] if rec.get("turns") is not None else 1
    parts = [f"{calls} model call{'s' * (calls != 1)}"]
    if refused:
        parts.append(f"{refused} rule{'s' * (refused != 1)} refused")
    parts.append(f"{(usage.get('prompt_tokens') or 0) + (usage.get('completion_tokens') or 0):,} tokens")
    return f"<p class='dim'>{esc(rec.get('model'))}: {', '.join(parts)}.</p>"


def trace(rec: dict) -> str:
    """One line per model call; it opens on what the model thought, the tools and their results."""
    if rec.get("model", "").startswith("none"):
        return message("No model was called. The code applied the rules of the derivation.")
    turns = rec.get("trace") or [{"turn": 1, "reasoning": rec.get("reasoning"), "content": rec.get("content")}]
    out = []
    for i, t in enumerate(turns, 1):
        lines, body = [], []
        results = {r["id"]: r["output"] for r in t.get("results") or []}
        for c in t.get("tool_calls") or []:
            short, args = _arguments(c.get("arguments"))
            result = results.get(c.get("id"))
            line, cls = _call_result(c.get("name"), result) if result is not None else (
                ("submitted", "ok") if str(c.get("name", "")).startswith("submit") else ("no result saved", ""))
            lines.append(f"<code>{esc(c.get('name'))}</code> <span class='bz'>{esc(short)} &rarr;</span> "
                         f"<span class='bz {cls}'>{esc(line.split(' Conditions:')[0])}</span>")
            body.append(f"<h5>{esc(c.get('name'))}: call and result</h5><pre>{esc(pretty(args))}\n\n"
                        f"{esc(pretty(result) if result is not None else '')}</pre>")
        if t.get("applied"):
            lines.append(f"rules applied: {esc(', '.join(t['applied']))}")
        for title, text in [("What the model wrote", t.get("content")), ("What the model thought", t.get("reasoning")),
                            ("What the model was asked", t.get("input") or t.get("user"))]:
            if text:
                body.insert(0, f"<h5>{title}</h5><pre>{esc(pretty(text))}</pre>")
        name = t.get("node") or str(t.get("turn", i))
        out.append(f"<details class='turn'><summary><b>{esc(name)}</b> {'<br>'.join(lines) or 'answer in text'}</summary>"
                   f"{''.join(body)}</details>")
    return f"<div class='trace'>{''.join(out)}</div>"


# ---------- results ----------

def results(rows: list) -> str:
    share = lambda x: "–" if x is None else f"<span class='bar'><i style='width:{x:.0%}'></i></span>{x:.0%}"
    return table(["System", "Final forms right", "Jury's changes found", "Its changes that are right"],
                 [("", [esc(r["label"]), f"{r['final']:.1f} of {r['words']}", share(r["found"]), share(r["right"])])
                  for r in rows], "results")
