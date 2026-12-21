# qwen8b_ipa-conversion — test

Model `qwen3:8b`, prompt `v4`, last run 2026-12-21T00:37:25+00:00.

Change from `baselines/qwen8b`: same answers as the qwen8b baseline (no new call), with IPA symbols converted to Bourciez notation

## Summary

| | |
|---|---|
| words scored | 3/3 |
| Latin form correct | 0/3 |
| final form correct | 1/3 |
| jury steps found, exact (recall) | 0.03 |
| model steps that are right, exact (precision) | 0.07 |
| order (words with 2+ steps found) | – |
| dates | 0.00 |
| weighted score: etymon / steps | 0.05 / 0.07 |

Errors (number of model steps with each tag): substituted_chars 7, stress 6, missing_chars 5, diacritic 4, unrelated 2, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| *ma(n)sionem > maison | ✗ | 0/15 | 0/3 | – | ✗ | – | missing_chars, stress, substituted_chars |
| ingenium > engien | ✗ | 0/24 | 0/4 | – | ✗ | – | unrelated, missing_chars, substituted_chars |
| canes > chiens | ✗ | 1/13 | 1/5 | – | ✓ | 0.00 | stress, diacritic, substituted_chars |

## *ma(n)sionem > maison (2024_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [mansĭṓnem] | [ma(n)sio(n)em] | ✗ stress |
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
| 1 | [ma(n)sion] | 1: [ma(n)sĭṓnem] | stress, missing_chars:2 |
| 2 | [maison] | 1: [ma(n)sĭṓnem] | stress, substituted_chars:1, missing_chars:3 |
| 3 | [mazǫ̃́] ← [ma.zɔ̃] | 15: [męzǫ̃́] | substituted_chars:1 |

## ingenium > engien (2025_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [ĭngĕ́nĭŭm] | [inžẹ́̄n̮ūm] ← [inˈʒeːnʲuːm] | ✗ stress, quantity, substituted_chars:3, missing_chars:1 |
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
| 1 | [enžẹ́̄n̮ūm] ← [enˈʒeːnʲuːm] | 3: [ĭngę́n̮ŭ] | unrelated |
| 2 | [enžẹ́̄n̮e] ← [enˈʒeːnʲe] | 3: [ĭngę́n̮ŭ] | unrelated |
| 3 | [enžẹ́̄n̮] ← [enˈʒeːnʲ] | 15: [ẹndžín̮] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 4 | [ãžẹ́̄n] ← [ɑ̃ˈʒeːn] | 20: [ãnžín] | substituted_chars:1, missing_chars:1 |

## canes > chiens (2026_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kánes] | [kānę́s] ← [kānɛs] | ✗ stress, diacritic:1 |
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
| 13 | [šyę̃́] | [šyę̃́] ← [ʃjɛ̃] (step 5) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kānę́s] ← [kānɛs] | 1: [kánes] | stress, diacritic:1 |
| 2 | [kānę́t] ← [kānɛt] | 1: [kánes] | stress, diacritic:1, substituted_chars:1 |
| 3 | [kānę́d] ← [kānɛd] | 1: [kánes] | stress, diacritic:1, substituted_chars:1 |
| 4 | [kānę̃́] ← [kānɛ̃] | 1: [kánes] | stress, substituted_chars:1, missing_chars:1 |
