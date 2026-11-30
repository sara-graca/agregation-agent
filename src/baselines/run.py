"""Run a baseline on a dataset split; resumable.

    python3 -m src.baselines.run --provider groq --split dev

Writes data/baselines/<name>/<split>.jsonl (raw log; <name> set in providers.py) and
<split>_predictions.json (input for evaluation.py).
Set the API_KEY env var (the provider key).
Provider settings live in providers.py; --model, --sleep and --extra override them.
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from .client import HTTPError, call
from .prompt import OUTPUT_SCHEMA, build_messages
from .providers import PROVIDERS

ROOT = Path(__file__).resolve().parents[2]


def load_log(path: Path) -> dict:
    done = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                done[rec["id"]] = rec
    return done


def export(log: dict, path: Path) -> int:
    preds = [{"id": i, **r["prediction"]} for i, r in log.items() if r.get("prediction")]
    path.write_text(json.dumps(preds, ensure_ascii=False, indent=2), encoding="utf-8")
    return len(preds)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", choices=PROVIDERS, default="groq")
    ap.add_argument("--model", help="override the provider's default model")
    ap.add_argument("--split", default="dev")
    ap.add_argument("--sleep", type=float, help="seconds between requests (override)")
    ap.add_argument("--retries", type=int, default=3)
    ap.add_argument("--extra", type=json.loads, help="JSON request settings (replaces the provider's)")
    ap.add_argument("--retry-errors", action="store_true", help="redo ids logged with an error")
    args = ap.parse_args()
    prov = PROVIDERS[args.provider]
    model = args.model or prov["model"]
    sleep = args.sleep if args.sleep is not None else prov["sleep"]
    extra = args.extra if args.extra is not None else prov["extra"]

    entries = json.loads((ROOT / f"data/dataset/phonetics/{args.split}.json").read_text(encoding="utf-8"))
    out_dir = ROOT / "data/baselines" / prov["name"]
    out_dir.mkdir(parents=True, exist_ok=True)
    log_path = out_dir / f"{args.split}.jsonl"
    log = load_log(log_path)
    api_key = os.environ.get(prov["api_key_env"])
    if not api_key:
        sys.exit(f"Set the {prov['api_key_env']} environment variable first")

    todo = [e for e in entries
            if e["id"] not in log or (args.retry_errors and not log[e["id"]].get("prediction"))]
    print(f"{len(todo)} to do, {len(entries) - len(todo)} already done")

    for n, e in enumerate(todo):
        if n:
            time.sleep(sleep)
        messages = build_messages(e["etymon"], e["text_form"])
        rec = {"id": e["id"], "model": model, "input": {"etymon": e["etymon"], "french": e["text_form"]}}
        for attempt in range(args.retries):
            try:
                res = call(model, prov["base_url"], messages, OUTPUT_SCHEMA, api_key,
                           stream=prov["stream"], extra=extra)
                rec.update(res, prediction=None)  # keep raw output even if parsing fails
                rec.update(prediction=json.loads(res["content"]), error=None)
                break
            except Exception as ex:  # network, HTTP, or invalid JSON
                rec.update(prediction=None, error=f"{type(ex).__name__}: {ex}")
                print(f"  {e['id']} attempt {attempt + 1} failed: {rec['error']}")
                if isinstance(ex, HTTPError) and ex.code in (400, 401, 402, 403, 404):
                    sys.exit("  not retryable (bad request, key, balance or model): stopping")
                if attempt + 1 < args.retries:
                    time.sleep(sleep * 2 ** (attempt + 1))
        rec["timestamp"] = datetime.now(timezone.utc).isoformat()
        log[e["id"]] = rec
        with log_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"[{n + 1}/{len(todo)}] {e['id']}: {'ok' if rec['prediction'] else 'ERROR'}")

    n_ok = export(log, out_dir / f"{args.split}_predictions.json")
    print(f"{n_ok}/{len(entries)} predictions -> {out_dir / f'{args.split}_predictions.json'}")


if __name__ == "__main__":
    main()
