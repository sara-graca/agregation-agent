"""Which kinds of changes each version finds: lost sounds, vowels, consonants, others.

    python -m src.change_types      
    python -m src.change_types --symbols  also accepts other symbols for the same sound, e.g. č for t͜š

Uses the pairing of src/change_metric.py and the saved predictions: no model call.
All the changes of all the runs are counted together (not averaged word by word).
"""

import sys
import unicodedata
from collections import Counter

from .change_metric import NOTHING, ROOT, VOWELS, score_word
from .evaluation import load_entries

VERSIONS = {
    "Qwen3-8B baseline": "simple_model/qwen8b_ipa-conversion",
    "Qwen3-8B Agent 5": "react/loop5/qwen8b_agent-period-apply",
    "GPT-5 baseline": "baselines/gpt5-v4",
    "GPT-5 Agent 5": "react/loop5/gpt5_agent-period-apply",
    "Heuristic": "baselines/rules",
}

SYMBOLS = {"č": "t͜š", "ǧ": "d͜ž", "ñ": "n̮", "ľ": "l̮", "é": "ẹ́", "è": "ę", "ò": "ǫ", "ǝ": "œ"}


def other_symbols(form: str) -> str:
    form = unicodedata.normalize("NFC", form)
    for symbol, bourciez in SYMBOLS.items():
        form = form.replace(symbol, bourciez)
    return form


def is_vowel(sound: str) -> bool:
    return unicodedata.normalize("NFD", sound)[0] in VOWELS


def change_type(c: dict) -> str:
    if c["new"] == NOTHING:
        return "lost sound"
    if c["old"] == NOTHING or c["old"].startswith("accent"):
        return "other"                                   # a new sound, or the stress moves
    old, new = is_vowel(c["old_letter"]), is_vowel(c["new"])
    if old != new:
        return "other"                                   # i > y, ł > u
    return "vowel" if new else "consonant"


def main() -> None:
    for split in ("dev", "test"):
        gold = load_entries(ROOT / f"data/dataset/phonetics/{split}.json")
        for name, folder in VERSIONS.items():
            found, total = Counter(), Counter()
            paths = sorted((ROOT / "runs" / folder).glob(f"{split}_predictions*.json"))
            for path in paths:
                preds = load_entries(path)
                for i in gold:
                    if i not in preds:
                        continue
                    if "--symbols" in sys.argv:
                        for step in preds[i]["steps"]:
                            step["form"] = other_symbols(step["form"])
                    for c in score_word(preds[i], gold[i])["jury"]:
                        total[change_type(c)] += 1
                        found[change_type(c)] += "pair" in c
            print(split, name, {k: f"{found[k]}/{total[k]} = {found[k] / total[k]:.2f}" for k in sorted(total)})


if __name__ == "__main__":
    main()
