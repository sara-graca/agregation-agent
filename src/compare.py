"""Compare every baseline and run on one split: average over their runs, with the range.

    python -m src.compare            (dev)
    python -m src.compare --split test

Prints the table and writes it to data/comparison_<split>.md, ready for the report.
"""

import argparse
from pathlib import Path

from .evaluation import RUN_COLUMNS, load_runs, mean_and_range

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev")
    args = ap.parse_args()

    lines = ["| config | runs | " + " | ".join(c[0] for c in RUN_COLUMNS) + " |",
             "|---" * (len(RUN_COLUMNS) + 2) + "|"]
    for group in ("baselines", "runs"):
        for folder in sorted((ROOT / "data" / group).glob("*/")):
            runs = load_runs(folder, args.split)
            if runs:
                lines.append(f"| {group}/{folder.name} | {len(runs)} | "
                             + " | ".join(mean_and_range(runs, k, f) for _, k, f in RUN_COLUMNS) + " |")
    table = "\n".join(lines) + "\n"
    print(table)
    path = ROOT / "data" / f"comparison_{args.split}.md"
    path.write_text(f"# All configs on {args.split} (average over runs, min–max in brackets)\n\n" + table,
                    encoding="utf-8")
    print(f"-> {path}")


if __name__ == "__main__":
    main()