# qwen8b_agent-period-apply — test

Model `qwen3:8b`, prompt `react-period-apply`, last run 2026-12-21T00:20:27+00:00.

Change from `react/loop2/qwen8b_agent-period`: Loop 5: new tools start_derivation, apply_rule and submit (tools/derivation.py). The model chooses the rules; the code of the heuristic checks their conditions and writes the forms (prompt react-period-apply); max_turns 15 -> 40 because each rule is one call

## Summary

| | |
|---|---|
| words scored | 3/3 |
| Latin form correct | 2/3 |
| final form correct | 0/3 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | – |
| weighted score: etymon / steps | 0.67 / 0.00 |

Errors (number of model steps with each tag): diacritic 9, substituted_chars 5, missing_chars 2, unrelated 2, stress 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| *ma(n)sionem > maison | ✗ | 0/15 | 0/1 | – | ✗ | – | missing_chars, stress, substituted_chars |
| ingenium > engien | ✓ | 0/24 | 0/5 | – | ✗ | – | diacritic, substituted_chars, unrelated |
| canes > chiens | ✓ | 0/13 | 0/6 | – | ✗ | – | diacritic, substituted_chars |

## *ma(n)sionem > maison (2024_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [mansĭṓnem] | [mánsĭō] | ✗ stress, missing_chars:3 |
| 1 | [ma(n)sĭṓnem] | | not found |
| 2 | [masyṓne(m)] | | not found |
| 3 | [masyọ́ne] | | not found |
| 4 | [maⁱs’ọ́ne] | | not found |
| 5 | [mai̯z’ọ́ne] | | not found |
| 6 | [mai̯z’ọ́ọne] | | not found |
| 7 | [mai̯z’ọ́une] | | not found |
| 8 | [mai̯zọ́un] | | not found |
| 9 | [mai̯zọ́ũn] | | not found |
| 10 | [męi̯zọ́ũn] | | not found |
| 11 | [męzọ̃́ũn] | | not found |
| 12 | [męzọ̃́ọ̃n] | | not found |
| 13 | [męzọ̃́n] | | not found |
| 14 | [męzǫ̃́n] | | not found |
| 15 | [męzǫ̃́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [mánsĭọ] | 1: [ma(n)sĭṓnem] | stress, substituted_chars:1, missing_chars:3 |

## ingenium > engien (2025_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [ĭngĕ́nĭŭm] | [ingĕ́nĭŭm] | ✓ |
| 1 | [ĭngĕ́nyŭ(m)] | | not found |
| 2 | [ĭngę́nyŭ] | | not found |
| 3 | [ĭngę́n̮ŭ] | | not found |
| 4 | [ẹngę́n̮ŭ] | | not found |
| 5 | [ẹng̮ę́n̮ŭ] | | not found |
| 6 | [ẹnd̮ę́n̮ŭ] | | not found |
| 7 | [ẹn̮d̮ž̮ę́n̮ŭ] | | not found |
| 8 | [ẹnd̮ž̮ę́n̮ọ] | | not found |
| 9 | [ẹnd̮ž̮ę́ęn̮ọ] | | not found |
| 10 | [ẹnd̮ž̮íęn̮ọ] | | not found |
| 11 | [ẹndžíęn̮ọ] | | not found |
| 12 | [ẹndžíẹn̮ọ] | | not found |
| 13 | [ẹndžíẹn̮(ọ)] | | not found |
| 14 | [ẹndžíẹi̯n̮] | | not found |
| 15 | [ẹndžín̮] | | not found |
| 16 | [ẹ̃ndžín̮] | | not found |
| 17 | [ę̃ndžín̮] | | not found |
| 18 | [ãndžín̮] | | not found |
| 19 | [ãndžín] | | not found |
| 20 | [ãnžín] | | not found |
| 21 | [ãnžĩ́n] | | not found |
| 22 | [ãnžẹ̃́n] | | not found |
| 23 | [ãnžę̃́n] | | not found |
| 24 | [ãžę̃́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [iṅgĕ́nĭŭ] | 1: [ĭngĕ́nyŭ(m)] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 2 | [iṅgę́nĭŭ] | 2: [ĭngę́nyŭ] | diacritic:1, substituted_chars:1 |
| 3 | [ẹṅgę́nẹŭ] | 2: [ĭngę́nyŭ] | diacritic:1, substituted_chars:2 |
| 4 | [ẹ̃ṅgę̃́nẹŭ] | 2: [ĭngę́nyŭ] | unrelated |
| 5 | [ãṅgę̃́nẹŭ] | 2: [ĭngę́nyŭ] | unrelated |

## canes > chiens (2026_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kánes] | [kā́nēs] | ✓ |
| 1 | [kánes] | | not found |
| 2 | [t͜šánes] | | not found |
| 3 | [t͜šẹ́nes] | | not found |
| 4 | [t͜šíẹnes] | | not found |
| 5 | [t͜šíẹns] | | not found |
| 6 | [tšíẹns] | | not found |
| 7 | [tšíẹ̃ns] | | not found |
| 8 | [tšiẹ̃́ns] | | not found |
| 9 | [tšyẹ̃́ns] | | not found |
| 10 | [tšyę̃́ns] | | not found |
| 11 | [šyę̃́ns] | | not found |
| 12 | [šyę̃́n] | | not found |
| 13 | [šyę̃́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kánẹs] | 1: [kánes] | diacritic:1 |
| 2 | [k̮ánẹs] | 1: [kánes] | diacritic:2 |
| 3 | [t̮ánẹs] | 1: [kánes] | diacritic:1, substituted_chars:1 |
| 4 | [t͜šánẹs] | 2: [t͜šánes] | diacritic:1 |
| 5 | [t͜šẹ́nẹs] | 3: [t͜šẹ́nes] | diacritic:1 |
| 6 | [t͜šíẹnẹs] | 4: [t͜šíẹnes] | diacritic:1 |
