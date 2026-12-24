"""What the web interface shows: the words, the saved runs (runs/) and the systems run live."""

import json
import os
import urllib.request
from functools import lru_cache
from pathlib import Path

from ..change_metric import score_word
from ..client import call
from ..evaluation import load_runs, run_number, score_entry
from ..prompts import build_messages
from ..providers import PROVIDERS
from ..run import OUTPUTS, ROOT, RUNS
from ..schema import OUTPUT_SCHEMA

CONFIGS = ROOT / "configs"
SPLITS = {"dev": "Development", "test": "Test"}

# The systems of the "Derive a word" tab. "needs" is the variable of .env that a live run requires.
SYSTEMS = {
    "rules": {
        "label": "Rules, no model", "config": "rules_baseline", "needs": None,
        "about": "The table of sound changes, applied by code. It works for any Latin word in the dictionary."},
    "qwen8b": {
        "label": "Qwen3-8B, Agent 5", "config": "qwen8b_agent-period-apply", "needs": "KAGGLE_BASE_URL",
        "about": "The model chooses the rules, and code checks and applies them."},
    "qwen8b_baseline": {
        "label": "Qwen3-8B, baseline (no tools)", "config": "qwen8b_ipa-conversion", "needs": "KAGGLE_BASE_URL",
        "about": "One call to the model, without tools. Compare it with Agent 5, which is the same model with tools."},
    "qwen14b": {
        "label": "Qwen3-14B, Agent 1", "config": "qwen14b_agent-latin", "needs": "KAGGLE_BASE_URL",
        "about": "The model gets the Latin form from a tool and writes the rest itself."},
    "qwen27b": {
        "label": "Qwen 27B, baseline (no tools)", "config": "qwen27b_ipa-conversion", "needs": "GROQ_API_KEY",
        "about": "One call to the model, without tools."},
}

MODELS = {"rules": "Rules", "qwen8b": "Qwen3-8B", "qwen14b": "Qwen3-14B", "qwen27b": "Qwen 27B", "gpt5": "GPT-5"}
# the versions chosen for the test, as in the report
MAIN = ["Rules, no model", "Qwen3-8B, baseline, IPA converted", "Qwen3-8B, Agent 5 (apply rule)", "GPT-5, baseline",
        "GPT-5, Agent 5 (apply rule)"]
AGENTS = {"loop1": "Agent 1 (Latin tool)", "loop2": "Agent 2 (+ rules)", "loop3": "Agent 3 (+ example)",
          "loop4": "Agent 4 (+ writer)", "loop5": "Agent 5 (apply rule)", "loop6": "Agent 6 (rebuilt context)"}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


# ---------- words ----------

@lru_cache
def gold() -> dict:
    """{id: entry of the dataset}, with its split."""
    return {e["id"]: {**e, "split": split} for split in SPLITS
            for e in read_json(ROOT / f"data/dataset/phonetics/{split}.json") or []}


def question(entry: dict) -> str:
    return f"{entry['etymon']} > {entry['text_form']}"


def parse_question(text: str) -> tuple:
    """'cantare > chanter' -> ('cantare', 'chanter'); 'cantare' -> ('cantare', '')"""
    etymon, _, french = (text or "").replace("→", ">").partition(">")
    return etymon.strip(), french.strip()


def find_gold(etymon: str, french: str = ""):
    """The jury's entry for this word. Another French form is another question."""
    return next((g for g in gold().values() if g["etymon"].lower() == etymon.lower()
                 and french.lower() in ("", g["text_form"].lower(), g["modern_form"].lower())), None)


# ---------- saved runs ----------

def run_label(folder: Path) -> str:
    """The name used in the report: react/loop5/qwen8b_agent-period-apply -> 'Qwen3-8B, Agent 5 (apply rule)'."""
    model = MODELS.get(folder.name.replace("-", "_").split("_")[0], folder.name)
    group = folder.parent.name
    if folder.name == "rules":
        return "Rules, no model"
    kind = AGENTS.get(group) or {"baselines": "baseline", "simple_model": "baseline, IPA converted",
                                 "workflow": "workflow by century"}.get(group, folder.name)
    return f"{model}, {kind}"


@lru_cache
def run_folders() -> dict:
    """{label: folder} of every evaluated run, by model, then from the baselines to the agents."""
    found = [(list(MODELS).index(f.name.replace("-", "_").split("_")[0]), rank, f)
             for rank, group in enumerate(OUTPUTS) for f in (RUNS / group).glob("*/")
             if any(f.glob("*_evaluation*.json"))]
    return {run_label(f): f for _, _, f in sorted(found)}


def suffix(n: int) -> str:
    return "" if n == 1 else f"_run{n}"


def run_numbers(folder: Path, split: str) -> list:
    return sorted(run_number(f) for f in folder.glob(f"{split}_evaluation*.json"))


def saved_words(folder: Path) -> list:
    """Ids of the dataset words that this system answered in a saved run."""
    return [i for i, g in gold().items() if run_numbers(folder, g["split"])]


def saved_answer(folder: Path, word_id: str, n: int = 1) -> tuple:
    """(prediction, record of the model calls) of one word in one saved run; None when missing."""
    split = gold()[word_id]["split"]
    preds = read_json(folder / f"{split}_predictions{suffix(n)}.json") or []
    record = None
    path = folder / f"{split}_responses{suffix(n)}.jsonl"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip() and (rec := json.loads(line))["id"] == word_id:
                record = rec  # a word answered again replaces the earlier line
    return next((p for p in preds if p["id"] == word_id), None), record


def times_right(folder: Path, word_id: str) -> tuple:
    """(runs with the right final form, runs) of one word: the answers change from one run to the next."""
    entry = gold()[word_id]
    preds = [saved_answer(folder, word_id, n)[0] for n in run_numbers(folder, entry["split"])]
    return sum(bool(p) and score_entry(p, entry)["transformations"]["final_form"] == 1 for p in preds), len(preds)


@lru_cache
def scores(split: str) -> list:
    """One row per system, averaged over its runs: the main measures of the report."""
    entries = {i: g for i, g in gold().items() if g["split"] == split}
    mean = lambda xs: sum(xs) / len(xs)
    rows = []
    for label, folder in run_folders().items():
        runs = load_runs(folder, split)
        if not runs:
            continue
        found, right = [], []
        for n in run_numbers(folder, split):
            preds = {p["id"]: p for p in read_json(folder / f"{split}_predictions{suffix(n)}.json") or []}
            words = [score_word(preds[i], g) for i, g in entries.items() if i in preds]
            if len(words) == len(entries):  # complete runs only, as in src/change_metric.py
                found.append(mean([w["found"] for w in words]))
                right.append(mean([w["right"] for w in words]))
        rows.append({"label": label, "runs": len(runs), "words": len(entries),
                     "latin": mean([r["latin_form_correct"] for r in runs]),
                     "final": mean([r["final_form_correct"] for r in runs]),
                     "steps": mean([r["exact_recall"] for r in runs]),
                     "found": mean(found) if found else None, "right": mean(right) if right else None})
    return rows


# ---------- live runs ----------

def missing_setting(system: str):
    """The variable of .env that this system lacks to run live, or None if it can run."""
    need = SYSTEMS[system]["needs"]
    return need if need and not os.environ.get(need) else None


def config_of(system: str) -> dict:
    return read_json(CONFIGS / f"{SYSTEMS[system]['config']}.json")


def system_folder(system: str) -> Path:
    config = config_of(system)
    return RUNS / config["output"] / config["name"]


def connection(config: dict) -> tuple:
    """(provider, address of the server, key) for a config."""
    prov = PROVIDERS[config["provider"]]
    url = os.environ.get(prov["base_url_env"], "") if prov.get("base_url_env") else prov["base_url"]
    return prov, url, os.environ.get(prov["api_key_env"])


def check_server(system: str) -> None:
    """Raises an error at once if the server of a system is offline or refuses the key
    (the agent itself tries again for several minutes)."""
    _, url, key = connection(config_of(system))
    headers = {"User-Agent": "baseline-client/0.1", **({"Authorization": f"Bearer {key}"} if key else {})}
    with urllib.request.urlopen(urllib.request.Request(f"{url.rstrip('/')}/models", headers=headers), timeout=15) as r:
        if not r.read(200).lstrip().startswith(b"{"):
            raise ConnectionError("this address does not answer like a model server")


def solve_live(system: str, etymon: str, french: str, on_progress=None) -> dict:
    """Runs one system on one word, as run.py does. Returns the record, with its "prediction"."""
    config = config_of(system)
    prov, url, key = connection(config)
    model, extra = config.get("model", prov["model"]), config.get("extra", prov["extra"])
    messages = build_messages(config.get("prompt", "v1"), etymon, french, "")
    rec = {"model": model, "input": {"etymon": etymon, "french": french}}
    if config.get("agent") == "rules":
        from ..rule_engine import solve
        rec.update(solve(messages, model, url, key, prov["stream"], extra, word=f"{etymon} > {french}"))
    elif config.get("agent"):
        from ..agent import solve
        rec.update(solve(messages, model, url, key, prov["stream"], extra, config.get("max_turns", 15),
                         config.get("turn_sleep", prov["sleep"]), tool_names=config.get("tools"),
                         context=config.get("context", "full"), on_progress=on_progress))
    else:
        res = call(model, url, messages, OUTPUT_SCHEMA, key, stream=prov["stream"], extra=extra)
        rec.update(res, prediction=json.loads(res["content"]), finish=res["finish_reason"], turns=1)
    if config.get("convert_ipa") and rec.get("prediction"):
        from ..convert import convert_prediction
        rec["prediction"] = convert_prediction(rec["prediction"])
    return rec
