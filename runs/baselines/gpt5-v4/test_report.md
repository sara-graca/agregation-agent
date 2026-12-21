# gpt5-v4 — test

Model `gpt-5`, prompt `v4`, last run 2026-12-21T00:10:34+00:00.

Change from `baselines/gpt5`: prompt v4 instead of v1 (says to derive the word down to modern French) and IPA symbols converted to Bourciez, like qwen8b_ipa-conversion and the agents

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
| weighted score: etymon / steps | 0.83 / 0.00 |

Errors (number of model steps with each tag): substituted_chars 14, diacritic 12, stress 10, missing_chars 6, unrelated 5, extra_chars 5

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| *ma(n)sionem > maison | ✓ | 0/15 | 0/11 | – | ✗ | – | stress, missing_chars, substituted_chars |
| ingenium > engien | ✓ | 0/24 | 0/8 | – | ✗ | – | substituted_chars, diacritic, unrelated |
| canes > chiens | ✗ | 0/13 | 0/9 | – | ✗ | – | diacritic, substituted_chars, stress |

## *ma(n)sionem > maison (2024_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [mansĭṓnem] | [mansiṓnem] | ✓ |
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
| 1 | [mansiṓne] | 1: [ma(n)sĭṓnem] | missing_chars:1 |
| 2 | [mansyōnẹ́] ← [mansjōne] | 1: [ma(n)sĭṓnem] | stress, substituted_chars:2, missing_chars:1 |
| 3 | [manzyōnẹ́] ← [manzjōne] | 1: [ma(n)sĭṓnem] | stress, substituted_chars:3, missing_chars:1 |
| 4 | [mainzyōnẹ́] ← [mainzjōne] | 1: [ma(n)sĭṓnem] | unrelated |
| 5 | [maizyōnẹ́] ← [maizjōne] | 2: [masyṓne(m)] | stress, substituted_chars:2, extra_chars:1, missing_chars:1 |
| 6 | [maizyọ̄́n] ← [maizjōn] | 3: [masyọ́ne] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 7 | [maizyọ̃́n] ← [maizjõn] | 8: [mai̯zọ́un] | stress, diacritic:1, substituted_chars:2 |
| 8 | [maizyọ̃́] ← [maizjõ] | 8: [mai̯zọ́un] | unrelated |
| 9 | [maizõ] | 15: [męzǫ̃́] | unrelated |
| 10 | [mèzõ] | 15: [męzǫ̃́] | stress, diacritic:2 |
| 11 | [mèzò̃] | 15: [męzǫ̃́] | stress, diacritic:2 |

## ingenium > engien (2025_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [ĭngĕ́nĭŭm] | [ingénium] | ✓ |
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
| 1 | [engénium] | 1: [ĭngĕ́nyŭ(m)] | substituted_chars:2 |
| 2 | [enǧénium] | 1: [ĭngĕ́nyŭ(m)] | diacritic:1, substituted_chars:2 |
| 3 | [enǧényo] | 1: [ĭngĕ́nyŭ(m)] | diacritic:1, substituted_chars:2, missing_chars:1 |
| 4 | [enǧyén] | 19: [ãndžín] | unrelated |
| 5 | [enžyén] | 20: [ãnžín] | substituted_chars:2, extra_chars:1 |
| 6 | [enžén] | 20: [ãnžín] | substituted_chars:2 |
| 7 | [enžẽ] | 20: [ãnžín] | unrelated |
| 8 | [ãžẽ] | 24: [ãžę̃́] | stress, diacritic:1 |

## canes > chiens (2026_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kánes] | [kanḗs] | ✗ stress |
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
| 1 | [kyanẹ̄́s] ← [kjanēs] | 1: [kánes] | stress, diacritic:1, extra_chars:1 |
| 2 | [čanēs] | 1: [kánes] | stress, substituted_chars:1 |
| 3 | [čenēs] | 1: [kánes] | stress, substituted_chars:2 |
| 4 | [čyénes] ← [čjénes] | 1: [kánes] | substituted_chars:2, extra_chars:1 |
| 5 | [čyéns] ← [čjéns] | 11: [šyę̃́ns] | diacritic:1, substituted_chars:1 |
| 6 | [šyéns] ← [šjéns] | 11: [šyę̃́ns] | diacritic:1 |
| 7 | [šyén] ← [šjén] | 12: [šyę̃́n] | diacritic:1 |
| 8 | [šyẹ̀́n] ← [šjèn] | 12: [šyę̃́n] | diacritic:1 |
| 9 | [šyẹ̃́] ← [šjẽ] | 13: [šyę̃́] | diacritic:1 |
