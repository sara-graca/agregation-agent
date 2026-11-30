"""
Evaluates a predicted phonetic derivation (Latin etymon > ... > modern French)
against the agrégation jury's answer. The jury's explanations are not evaluated here.

- Forms are compared letter by letter after Unicode normalisation: the order of
  stacked diacritics does not matter and an omitted vowel length is accepted.
- Etymon: starts at 1.00 and loses points for each error (stress, letters,
  quantity, brackets, IPA symbols).
- Steps: each predicted step is paired with at most one gold step (any accepted
  form counts; repeated consecutive forms count once). From these pairs come recall,
  precision, order, final form (also checked against `final_form`) and dates, a
  weighted score, and exact-match recall/precision.
- Every predicted step gets tags naming its errors (stress, ipa_symbol, ...).

Usage (each file may hold a list of entries or a single entry):
    python bourciez_evaluator.py dev.json predictions.json
"""

from dataclasses import asdict, dataclass, field
import itertools
import json
import sys
import re
import unicodedata
from typing import Dict, List, Optional, Tuple, Union

from scipy.optimize import linear_sum_assignment


ACUTE = "\u0301"       # ´ (tonic stress)
MACRON = "\u0304"      # ¯ (long vowel)
BREVE = "\u0306"       # ˘ (short vowel)
TIE_BELOW = "\u035c"   # ͜ (combining double breve below, e.g. t͜š)
TIE_ABOVE = "\u0361"   # ͡ (combining double inverted breve, e.g. t͡š)
TIE_BARS = {TIE_BELOW, TIE_ABOVE}

# IPA symbols that should never appear in a Bourciez transcription
FORBIDDEN_IPA_CHARS: Dict[str, str] = {
    "j": "Use Bourciez 'y' instead of IPA 'j'",
    "ŋ": "Use Bourciez 'ṅ' instead of IPA 'ŋ'",
    "ˈ": "Use acute accent (´) on the stressed vowel instead of IPA 'ˈ'",
    "ˌ": "Secondary stress mark 'ˌ' is IPA, not Bourciez",
    "ː": "Use macron (¯) instead of IPA length mark 'ː'",
    "ə": "IPA 'ə' is not used in Bourciez transcriptions",
    "ʃ": "Use Bourciez 'š' instead of IPA 'ʃ'",
    "ʒ": "Use Bourciez 'ž' instead of IPA 'ʒ'",
    "ɲ": "Use Bourciez 'n̮' instead of IPA 'ɲ'",
    "ʎ": "Use Bourciez 'l̮' instead of IPA 'ʎ'",
}


@dataclass(frozen=True)
class PhoneticUnit:
    base: str
    other_diacritics: frozenset
    has_acute: bool
    quantity: Optional[str]  # "long", "short", or None


@dataclass
class EtymonScoreResult:
    score: float
    deductions: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    segmental_edits: int = 0
    stress_ok: bool = True
    has_brackets: bool = True
    has_ipa: bool = False
    tags: List[str] = field(default_factory=list)


@dataclass
class TransformationScoreResult:
    score: float
    base_score: float
    recall: float
    order: float
    precision: float
    final_form: float
    matches: List[Tuple[int, int, float]] = field(default_factory=list)
    deductions: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    exact_recall: float = 0.0
    exact_precision: float = 0.0
    date_accuracy: Optional[float] = None
    steps: List[dict] = field(default_factory=list)
    missing_gold_steps: List[int] = field(default_factory=list)


# Shared Normalization & Parsing

def _has_brackets(text: str) -> bool:
    s = text.strip()
    return s.startswith("[") and s.endswith("]")


def _strip_brackets(text: str) -> str:
    s = text.strip()
    if s.startswith("[") and s.endswith("]"):
        return s[1:-1].strip()
    return s


def _detect_ipa(inner_text: str) -> List[str]:
    nfd = unicodedata.normalize("NFD", inner_text)
    found: List[str] = []
    for ipa_char, msg in FORBIDDEN_IPA_CHARS.items():
        if ipa_char in nfd:
            found.append(f"IPA symbol '{ipa_char}': {msg}")
    return found


def _normalize_final_m(text: str) -> str:
    """Treat optional parentheses around final -m as equivalent to -m."""
    return re.sub(r"\(m\)$", "m", text)


def _parse_units(inner_text: str, normalize_final_m: bool = False) -> Tuple[List[PhoneticUnit], List[str]]:
    """
    Parse an inner transcription string into PhoneticUnit objects.
    Applies canonical NFD decomposition and groups combining marks per base
    character into a frozenset so stacked diacritic order never matters.
    """
    nfd = unicodedata.normalize("NFD", inner_text)
    if normalize_final_m:
        nfd = _normalize_final_m(nfd)

    units: List[PhoneticUnit] = []
    parse_warnings: List[str] = []

    i = 0
    while i < len(nfd):
        ch = nfd[i]
        if unicodedata.combining(ch):
            # Attach orphan combining mark as its own unit if encountered
            units.append(PhoneticUnit(base=ch, other_diacritics=frozenset(), has_acute=False, quantity=None))
            parse_warnings.append(f"Orphan combining mark {repr(ch)} at index {i}")
            i += 1
            continue

        marks: List[str] = []
        j = i + 1
        while j < len(nfd) and unicodedata.combining(nfd[j]):
            marks.append(nfd[j])
            j += 1

        has_acute = ACUTE in marks
        has_macron = MACRON in marks
        has_breve = BREVE in marks

        if has_macron and has_breve:
            parse_warnings.append(f"Both macron and breve on '{ch}' at index {i}")

        quantity: Optional[str] = None
        if has_macron:
            quantity = "long"
        elif has_breve:
            quantity = "short"

        other = frozenset(m for m in marks if m not in {ACUTE, MACRON, BREVE})
        units.append(
            PhoneticUnit(
                base=ch,
                other_diacritics=other,
                has_acute=has_acute,
                quantity=quantity,
            )
        )
        i = j

    return units, parse_warnings


# Part 1: Etymon Transcription Scoring (Deduction-Based)

def _align_units(
    pred_units: List[PhoneticUnit],
    ref_units: List[PhoneticUnit],
) -> List[Tuple[Optional[PhoneticUnit], Optional[PhoneticUnit], str]]:
    """
    Levenshtein dynamic-programming alignment over segmental skeletons
    (base char + non-prosodic diacritics).
    Returns a list of (pred_unit, ref_unit, op) where op is 'match', 'sub', 'ins', or 'del'.
    """
    n, m = len(pred_units), len(ref_units)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = i
    for j in range(1, m + 1):
        dp[0][j] = j

    def skel(u: PhoneticUnit) -> Tuple[str, frozenset]:
        return (u.base, u.other_diacritics)

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            sub_cost = 0 if skel(pred_units[i - 1]) == skel(ref_units[j - 1]) else 1
            dp[i][j] = min(
                dp[i - 1][j - 1] + sub_cost,  # match or sub
                dp[i - 1][j] + 1,             # insertion in pred
                dp[i][j - 1] + 1,             # deletion from ref
            )

    aligned: List[Tuple[Optional[PhoneticUnit], Optional[PhoneticUnit], str]] = []
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            is_match = skel(pred_units[i - 1]) == skel(ref_units[j - 1])
            sub_cost = 0 if is_match else 1
            if dp[i][j] == dp[i - 1][j - 1] + sub_cost:
                aligned.append((pred_units[i - 1], ref_units[j - 1], "match" if is_match else "sub"))
                i -= 1
                j -= 1
                continue
        if i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            aligned.append((pred_units[i - 1], None, "ins"))
            i -= 1
        else:
            aligned.append((None, ref_units[j - 1], "del"))
            j -= 1

    aligned.reverse()
    return aligned


def score_etymon(pred: str, ref: str) -> EtymonScoreResult:
    """
    Score a predicted Latin-to-Bourciez etymon transcription against a jury reference.
    Starts at 1.00 and applies fixed deductions (clamped at 0.00):
      - Missing [...] brackets: -0.25
      - IPA symbols mixed into Bourciez: -0.50
      - Missing, duplicated, or misplaced tonic stress (´): -0.50
      - Segmental edits (ins/del/sub via Levenshtein alignment): -0.35 each
      - Contradictory quantity (¯ vs ˘): -0.25 tonic, -0.10 atonic (0.00 on atonic 'a')
      - Omitted quantities and -(m) vs -m: 0.00 penalty
    """
    score = 1.00
    deductions: List[str] = []
    warnings: List[str] = []

    has_brackets = _has_brackets(pred)
    if not has_brackets:
        score -= 0.25
        deductions.append("Missing enclosing square brackets '[...]' (-0.25)")

    pred_inner = _strip_brackets(pred)
    ref_inner = _strip_brackets(ref)

    ipa_issues = _detect_ipa(pred_inner)
    has_ipa = len(ipa_issues) > 0
    if has_ipa:
        score -= 0.50
        deductions.append(f"IPA symbol(s) in Bourciez transcription (-0.50): {'; '.join(ipa_issues)}")

    pred_units, p_warns = _parse_units(pred_inner, normalize_final_m=True)
    ref_units, r_warns = _parse_units(ref_inner, normalize_final_m=True)
    warnings.extend(p_warns)
    warnings.extend(r_warns)

    alignment = _align_units(pred_units, ref_units)

    # 1. Segmental edits
    segmental_edits = sum(1 for _, _, op in alignment if op in {"sub", "ins", "del"})
    if segmental_edits > 0:
        penalty = round(0.35 * segmental_edits, 4)
        score -= penalty
        deductions.append(f"Segmental edits: {segmental_edits} (-{penalty:.2f})")

    # 2. Tonic stress check (post-alignment)
    pred_acute_count = sum(1 for u in pred_units if u.has_acute)
    ref_acute_count = sum(1 for u in ref_units if u.has_acute)
    stress_ok = (pred_acute_count == ref_acute_count == 1)
    if stress_ok:
        for p_u, r_u, _ in alignment:
            p_ac = p_u.has_acute if p_u is not None else False
            r_ac = r_u.has_acute if r_u is not None else False
            if p_ac != r_ac:
                stress_ok = False
                break

    if not stress_ok:
        score -= 0.50
        deductions.append("Missing, duplicated, or misplaced tonic stress (´) (-0.50)")

    # 3. Asymmetric vowel quantity check
    for p_u, r_u, op in alignment:
        if p_u is None or r_u is None or op == "sub":
            continue
        if r_u.quantity is not None and p_u.quantity is not None:
            if p_u.quantity != r_u.quantity:
                if r_u.has_acute:
                    score -= 0.25
                    deductions.append(
                        f"Contradictory tonic quantity on '{r_u.base}' "
                        f"({p_u.quantity} vs {r_u.quantity}) (-0.25)"
                    )
                elif r_u.base.lower() == "a":
                    warnings.append(
                        f"Contradictory quantity on atonic 'a' ({p_u.quantity} vs {r_u.quantity}, 0.00 penalty)"
                    )
                else:
                    score -= 0.10
                    deductions.append(
                        f"Contradictory atonic quantity on '{r_u.base}' "
                        f"({p_u.quantity} vs {r_u.quantity}) (-0.10)"
                    )
        elif r_u.quantity is not None and p_u.quantity is None:
            warnings.append(f"Quantity ({r_u.quantity}) omitted on '{r_u.base}' (0.00 penalty)")

    return EtymonScoreResult(
        score=max(0.0, round(score, 4)),
        deductions=deductions,
        warnings=warnings,
        segmental_edits=segmental_edits,
        stress_ok=stress_ok,
        has_brackets=has_brackets,
        has_ipa=has_ipa,
        tags=step_error_tags(pred, ref),
    )


# Part 2: Transformation Chain Scoring (Alignment + Weighted Score)

def _units_match(u1: List[PhoneticUnit], u2: List[PhoneticUnit], strip_tie: bool = False) -> bool:
    """Compare two unit lists ignoring omitted quantities, rejecting contradictory ones."""
    if len(u1) != len(u2):
        return False
    for a, b in zip(u1, u2):
        d_a = a.other_diacritics - TIE_BARS if strip_tie else a.other_diacritics
        d_b = b.other_diacritics - TIE_BARS if strip_tie else b.other_diacritics
        if a.base != b.base or d_a != d_b or a.has_acute != b.has_acute:
            return False
        if a.quantity is not None and b.quantity is not None and a.quantity != b.quantity:
            return False
    return True


def _parenthesis_variants(text: str) -> List[str]:
    """
    Generate variants for optional parenthesized groups like '(t)' or '(m)':
    each '(x)' can be kept as 'x' or dropped ''.
    """
    parts = re.split(r"(\([^()]+\))", text)
    options: List[List[str]] = []
    for part in parts:
        if part.startswith("(") and part.endswith(")"):
            inner = part[1:-1]
            options.append([inner, ""])
        elif part:
            options.append([part])
    if not options:
        return [text]
    # Cap combinatorial explosion on pathological inputs
    variants = ["".join(combo) for combo in itertools.islice(itertools.product(*options), 16)]
    return variants


def step_similarity(pred_step: str, ref_step: str) -> float:
    """
    Compute step-level similarity:
      - 1.0: Exact normalized match (NFD + diacritic sorting, asymmetric quantity)
      - 0.5: Minor editorial near-match (differing only by tie bars or parentheses)
      - 0.0: Otherwise
    """
    p_inner = _strip_brackets(pred_step)
    r_inner = _strip_brackets(ref_step)

    p_units, _ = _parse_units(p_inner, normalize_final_m=False)
    r_units, _ = _parse_units(r_inner, normalize_final_m=False)

    if _units_match(p_units, r_units, strip_tie=False):
        return 1.0

    # Variant-tolerant tier (0.5): strip tie bars and expand/drop parentheses
    p_vars = [_parse_units(v, normalize_final_m=False)[0] for v in _parenthesis_variants(p_inner)]
    r_vars = [_parse_units(v, normalize_final_m=False)[0] for v in _parenthesis_variants(r_inner)]

    for pv in p_vars:
        for rv in r_vars:
            if _units_match(pv, rv, strip_tie=True):
                return 0.5

    return 0.0


def score_transformations(
    preds: List[str],
    refs: List[Union[str, List[str]]],
    gold_final_form: Optional[str] = None,
    pred_periods: Optional[List[Optional[dict]]] = None,
    ref_periods: Optional[List[Optional[dict]]] = None,
) -> TransformationScoreResult:
    """
    Score a predicted transformation chain against a golden reference chain.
    Base score (0.00 - 1.00):
      0.50 * Milestone Recall + 0.25 * Chronological Order +
      0.10 * Precision        + 0.15 * Final Form Anchor
    Chronological Order is 0 when fewer than 2 steps are matched (1.0 only if the
    reference itself has a single step and it was matched).
    Notation deductions (clamped at 0.00):
      - Missing [...] brackets on any step: -0.10
      - IPA symbols in any step: -0.30
    """
    deductions: List[str] = []
    warnings: List[str] = []

    if not refs:
        return TransformationScoreResult(
            score=1.0 if not preds else 0.0,
            base_score=1.0 if not preds else 0.0,
            recall=1.0, order=1.0, precision=1.0, final_form=1.0,
        )

    n_p = len(preds)
    n_r = len(refs)

    # Check notation across all predicted steps
    missing_brackets = any(not _has_brackets(p) for p in preds)
    ipa_steps = [i for i, p in enumerate(preds) if _detect_ipa(_strip_brackets(p))]

    # Optimal 1-to-1 matching via Hungarian algorithm
    matches: List[Tuple[int, int, float]] = []
    if n_p > 0:
        sim_matrix = [[best_similarity(preds[i], refs[j]) for j in range(n_r)] for i in range(n_p)]
        cost_matrix = [[0.0] * n_r for _ in range(n_p)]
        for i in range(n_p):
            for j in range(n_r):
                w = sim_matrix[i][j]
                if w > 0.0:
                    # Tiny chronological tie-breaker
                    tie_break = 1e-5 * abs((i / max(1, n_p)) - (j / max(1, n_r)))
                    cost_matrix[i][j] = -(w - tie_break)
                else:
                    cost_matrix[i][j] = 0.0

        row_ind, col_ind = linear_sum_assignment(cost_matrix)
        for i, j in zip(row_ind, col_ind):
            w = sim_matrix[i][j]
            if w > 0.0:
                matches.append((int(i), int(j), w))
        matches.sort(key=lambda x: x[0])

    # Sub-scores
    recall = sum(w for _, _, w in matches) / n_r

    # Order is only meaningful with at least 2 matched steps. With fewer, there is
    # no ordering evidence, so it earns nothing (otherwise an empty or entirely
    # wrong chain would collect the full 0.25 weight for free). The one exception
    # is a single-step reference that was matched: nothing could be misordered.
    if len(matches) == 0:
        order = 0.0
    elif len(matches) == 1:
        order = 1.0 if n_r == 1 else 0.0
    else:
        in_order = 0
        total_pairs = 0
        for a in range(len(matches)):
            for b in range(a + 1, len(matches)):
                total_pairs += 1
                if matches[a][1] < matches[b][1]:
                    in_order += 1
        order = in_order / total_pairs

    precision = len(matches) / n_p if n_p > 0 else 0.0

    # The last step may match the last gold step or the entry's final_form
    final_targets = _alternatives(refs[-1]) + ([gold_final_form] if gold_final_form else [])
    final_form = best_similarity(preds[-1], final_targets) if n_p > 0 else 0.0

    base_score = 0.50 * recall + 0.25 * order + 0.10 * precision + 0.15 * final_form
    score = base_score

    if missing_brackets:
        score -= 0.10
        deductions.append("Missing '[...]' brackets on one or more steps (-0.10)")

    if ipa_steps:
        score -= 0.30
        deductions.append(f"IPA symbol(s) detected in step(s) {ipa_steps} (-0.30)")

    # Exact-match recall/precision: only identical forms count, near-matches do not
    exact_pairs: List[Tuple[int, int]] = []
    if n_p > 0:
        exact_cost = [[-1.0 if sim_matrix[i][j] == 1.0 else 0.0 for j in range(n_r)] for i in range(n_p)]
        rows, cols = linear_sum_assignment(exact_cost)
        exact_pairs = [(int(i), int(j)) for i, j in zip(rows, cols) if sim_matrix[i][j] == 1.0]
    exact_recall = len(exact_pairs) / n_r
    exact_precision = len(exact_pairs) / n_p if n_p > 0 else 0.0

    # Dates: checked on matched steps that have a predicted period
    def date_ok(i: int, j: int) -> Optional[bool]:
        if not pred_periods or not ref_periods or not pred_periods[i] or not ref_periods[j]:
            return None
        return periods_overlap(pred_periods[i], ref_periods[j])

    dated = [date_ok(i, j) for i, j, _ in matches if date_ok(i, j) is not None]
    date_accuracy = round(sum(dated) / len(dated), 4) if dated else None

    # Error tags for every predicted step
    steps, missing_gold_steps = _tag_steps(preds, refs, matches, date_ok)

    return TransformationScoreResult(
        score=max(0.0, round(score, 4)),
        base_score=round(base_score, 4),
        recall=round(recall, 4),
        order=round(order, 4),
        precision=round(precision, 4),
        final_form=round(final_form, 4),
        matches=matches,
        deductions=deductions,
        warnings=warnings,
        exact_recall=round(exact_recall, 4),
        exact_precision=round(exact_precision, 4),
        date_accuracy=date_accuracy,
        steps=steps,
        missing_gold_steps=missing_gold_steps,
    )


# helpers for alternatives, merging, dates and error tags

def _alternatives(ref: Union[str, List[str]]) -> List[str]:
    return [ref] if isinstance(ref, str) else list(ref)


def best_similarity(pred: str, ref: Union[str, List[str]]) -> float:
    """A gold step may list several accepted forms: keep the best similarity."""
    return max(step_similarity(pred, r) for r in _alternatives(ref))


def merge_repeated_steps(steps: List[dict]) -> List[dict]:
    """Consecutive steps with the same forms count as one step (their periods are merged)."""
    merged: List[dict] = []
    for s in steps:
        forms = s.get("forms") or [s["form"]]
        period = s.get("period")
        if merged and merged[-1]["forms"] == forms:
            p = merged[-1]["period"]
            if p and period:
                starts = [x for x in (p["start"], period["start"]) if x is not None]
                merged[-1]["period"] = {"start": min(starts) if starts else None,
                                        "end": max(p["end"], period["end"])}
        else:
            merged.append({"forms": forms, "period": period})
    return merged


def periods_overlap(pred: dict, gold: dict) -> bool:
    """{'start': 600, 'end': 699} vs {'start': 650, 'end': 699} -> True. A missing start means 'before the end'."""
    start = lambda p: p["start"] if p.get("start") is not None else float("-inf")
    return start(pred) <= gold["end"] and pred["end"] >= start(gold)


def _units_no_parens(text: str) -> List[PhoneticUnit]:
    return _parse_units(_strip_brackets(text).replace("(", "").replace(")", ""))[0]


def _edit_distance(pred: str, ref: str) -> int:
    return sum(op != "match" for _, _, op in _align_units(_units_no_parens(pred), _units_no_parens(ref)))


def _notation_tags(pred: str) -> List[str]:
    tags = [] if _has_brackets(pred) else ["missing_brackets"]
    nfd = unicodedata.normalize("NFD", pred)
    return tags + [f"ipa_symbol:{c}" for c in FORBIDDEN_IPA_CHARS if c in nfd]


def step_error_tags(pred: str, ref: str) -> List[str]:
    """
    Which kinds of errors separate a predicted form from a gold form.
      missing_brackets, ipa_symbol:<char>  notation
      tie_bar, parentheses                 near-match (step_similarity 0.5)
      stress                               acute missing, added or on another vowel
      quantity                             contradictory macron/breve
      diacritic:N                          N letters right but with a wrong diacritic (e.g. ẹ for ę)
      substituted_chars:N                  N letters replaced by another letter
      extra_chars:N / missing_chars:N      letters added / left out
    An empty list means the forms are identical.
    """
    tags = _notation_tags(pred)
    sim = step_similarity(pred, ref)
    if sim == 1.0:
        return tags
    if sim == 0.5:
        p_units, _ = _parse_units(_strip_brackets(pred))
        r_units, _ = _parse_units(_strip_brackets(ref))
        return tags + ["tie_bar" if _units_match(p_units, r_units, strip_tie=True) else "parentheses"]

    p_units, r_units = _units_no_parens(pred), _units_no_parens(ref)
    counts = {"diacritic": 0, "substituted_chars": 0, "extra_chars": 0, "missing_chars": 0}
    tie = quantity = False
    stress = sum(u.has_acute for u in p_units) != sum(u.has_acute for u in r_units)
    for p, r, op in _align_units(p_units, r_units):
        if op == "ins":
            counts["extra_chars"] += 1
        elif op == "del":
            counts["missing_chars"] += 1
        elif op == "sub" and p.base != r.base:
            counts["substituted_chars"] += 1
        elif op == "sub" and (p.other_diacritics ^ r.other_diacritics) <= TIE_BARS:
            tie = True
        elif op == "sub":
            counts["diacritic"] += 1
        if p is not None and r is not None:
            stress = stress or p.has_acute != r.has_acute
            quantity = quantity or (p.quantity is not None and r.quantity is not None and p.quantity != r.quantity)
    tags += ["stress"] * stress + ["quantity"] * quantity + ["tie_bar"] * tie
    tags += [f"{k}:{v}" for k, v in counts.items() if v]
    return tags or ["other"]


def _tag_steps(preds, refs, matches, date_ok):
    """
    Tags for every predicted step. Matched steps are compared with their gold step.
    Wrong steps are compared with the closest gold step that was not found (by number
    of letter edits); this pairing is only used for the tags, not for any score.
    """
    matched = {i: j for i, j, _ in matches}
    left_p = [i for i in range(len(preds)) if i not in matched]
    left_r = [j for j in range(len(refs)) if j not in matched.values()]
    compared = dict(matched)
    if left_p and left_r:
        dist = [[min(_edit_distance(preds[i], f) for f in _alternatives(refs[j])) for j in left_r] for i in left_p]
        rows, cols = linear_sum_assignment(dist)
        compared.update({left_p[a]: left_r[b] for a, b in zip(rows, cols)})

    steps, latest = [], -1
    for i, pred in enumerate(preds):
        j = compared.get(i)
        if j is None:
            steps.append({"step": i + 1, "form": pred, "status": "extra", "gold_step": None,
                          "gold_form": None, "tags": ["extra_step"] + _notation_tags(pred)})
            continue
        gold_form = min(_alternatives(refs[j]),
                        key=lambda f: (-step_similarity(pred, f), _edit_distance(pred, f)))
        tags = step_error_tags(pred, gold_form)
        if i in matched:
            status = "exact" if best_similarity(pred, refs[j]) == 1.0 else "near"
            if j < latest:
                tags.append("out_of_order")
            latest = max(latest, j)
            if date_ok(i, j) is False:
                tags.append("wrong_date")
        else:
            status = "wrong"
        steps.append({"step": i + 1, "form": pred, "status": status, "gold_step": j + 1,
                      "gold_form": gold_form, "tags": tags})
    missing = [j + 1 for j in range(len(refs)) if j not in matched.values()]
    return steps, missing


# one JSON entry, and the command line

def score_entry(pred: dict, gold: dict) -> dict:
    gold_steps = merge_repeated_steps(gold["steps"])
    pred_steps = merge_repeated_steps(pred["steps"])
    etymon = score_etymon(pred.get("latin_form", ""), gold["latin_form"])
    chain = score_transformations(
        [s["forms"][0] for s in pred_steps],
        [s["forms"] for s in gold_steps],
        gold_final_form=gold.get("final_form"),
        pred_periods=[s["period"] for s in pred_steps],
        ref_periods=[s["period"] for s in gold_steps],
    )
    return {"id": gold["id"], "etymon": asdict(etymon), "transformations": asdict(chain)}


def load_entries(path: str) -> Dict[str, dict]:
    """A JSON file holding either a list of entries or a single entry."""
    data = json.load(open(path, encoding="utf-8"))
    return {e["id"]: e for e in (data if isinstance(data, list) else [data])}


def main(gold_path: str, pred_path: str, out_path: str = "evaluation_results.json") -> None:
    gold = load_entries(gold_path)
    preds = load_entries(pred_path)
    results = [score_entry(preds[i], gold[i]) for i in gold if i in preds]
    if not results:
        sys.exit("no prediction matches a gold id")

    def mean(key, part="transformations"):
        vals = [r[part][key] for r in results if r[part][key] is not None]
        return f"{sum(vals) / len(vals):.3f}" if vals else "-"

    print(f"entries scored: {len(results)}/{len(gold)}")
    print(f"etymon score        {mean('score', 'etymon')}")
    print(f"transformation score {mean('score')}  (before notation deductions: {mean('base_score')})")
    print(f"recall    weighted {mean('recall')}   exact {mean('exact_recall')}")
    print(f"precision weighted {mean('precision')}   exact {mean('exact_precision')}")
    print(f"order {mean('order')}   final form {mean('final_form')}   dates {mean('date_accuracy')}")
    tag_counts: Dict[str, int] = {}
    for r in results:
        for st in r["transformations"]["steps"]:
            for t in st["tags"]:
                name = t.split(":")[0]
                tag_counts[name] = tag_counts.get(name, 0) + 1
    if tag_counts:
        print("error tags:", ", ".join(f"{k} {v}" for k, v in sorted(tag_counts.items(), key=lambda x: -x[1])))
    json.dump(results, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"details per entry and per step: {out_path}")


if __name__ == "__main__":
    main(*sys.argv[1:])