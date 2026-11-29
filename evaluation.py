"""
Evaluator for Bourciez phonetic transcriptions and diachronic transformation chains against agrégation jury corrections.
Doesn't account for the qualitative description of the transformations.

Implements:
  1. Shared Normalization Layer (NFD + per-unit diacritic sorting, asymmetric
     vowel quantity, optional -(m)/-m, tie bars, and parenthesized segments).
  2. Part 1 (score_etymon): Levenshtein unit alignment + deduction-based
     scoring from 1.00 (no hard 0.00 gates).
  3. Part 2 (score_transformations): 1-to-1 optimal step alignment +
     weighted Recall/Order/Precision/Final-Form scoring minus notation
     deductions.
"""

from dataclasses import dataclass, field
import itertools
import re
import unicodedata
from typing import Dict, List, Optional, Tuple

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


def score_transformations(preds: List[str], refs: List[str]) -> TransformationScoreResult:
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
        sim_matrix = [[step_similarity(preds[i], refs[j]) for j in range(n_r)] for i in range(n_p)]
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
    final_form = step_similarity(preds[-1], refs[-1]) if n_p > 0 else 0.0

    base_score = 0.50 * recall + 0.25 * order + 0.10 * precision + 0.15 * final_form
    score = base_score

    if missing_brackets:
        score -= 0.10
        deductions.append("Missing '[...]' brackets on one or more steps (-0.10)")

    if ipa_steps:
        score -= 0.30
        deductions.append(f"IPA symbol(s) detected in step(s) {ipa_steps} (-0.30)")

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
    )
