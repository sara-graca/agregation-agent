# rules — test

Model `none (rules.csv)`, prompt `v1`, last run 2026-12-21T00:08:18+00:00.

## Summary

| | |
|---|---|
| words scored | 3/3 |
| Latin form correct | 3/3 |
| final form correct | 0/3 |
| jury steps found, exact (recall) | 0.10 |
| model steps that are right, exact (precision) | 0.08 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.88 |
| weighted score: etymon / steps | 1.00 / 0.24 |

Errors (number of model steps with each tag): diacritic 28, substituted_chars 16, missing_chars 8, unrelated 7, extra_chars 3, stress 3, parentheses 2, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| *ma(n)sionem > maison | ✓ | 0/15 | 0/16 | – | ✗ | 1.00 | substituted_chars, diacritic, parentheses |
| ingenium > engien | ✓ | 0/24 | 0/14 | – | ✗ | – | diacritic, unrelated, missing_chars |
| canes > chiens | ✓ | 4/13 | 4/16 | 1.00 | ✗ | 0.75 | diacritic, missing_chars, substituted_chars |

## *ma(n)sionem > maison (2024_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [mansĭṓnem] | [mansĭṓnĕm] | ✓ |
| 1 | [ma(n)sĭṓnem] | [masiónem] (step 1) | ≈ parentheses |
| 2 | [masyṓne(m)] | [masyóne] (step 3) | ≈ parentheses |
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
| 2 | [masióne] | 1: [ma(n)sĭṓnem] | missing_chars:2 |
| 4 | [masyọ́nę] | 3: [masyọ́ne] | diacritic:1 |
| 5 | [mas̮ọ́nę] | 3: [masyọ́ne] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 6 | [mays̮ọ́nę] | 3: [masyọ́ne] | diacritic:1, substituted_chars:2 |
| 7 | [mays̮ọ́u̯nę] | 3: [masyọ́ne] | diacritic:1, substituted_chars:2, extra_chars:1 |
| 8 | [mays̮ọ́u̯n] | 8: [mai̯zọ́un] | diacritic:1, substituted_chars:2 |
| 9 | [maysọ́u̯n] | 8: [mai̯zọ́un] | diacritic:1, substituted_chars:2 |
| 10 | [mai̯sọ́u̯n] | 8: [mai̯zọ́un] | diacritic:1, substituted_chars:1 |
| 11 | [mai̯sẹ́u̯n] | 8: [mai̯zọ́un] | diacritic:1, substituted_chars:2 |
| 12 | [mai̯sœ̣́u̯n] | 8: [mai̯zọ́un] | diacritic:1, substituted_chars:2 |
| 13 | [mẹi̯sœ̣́u̯n] | 8: [mai̯zọ́un] | unrelated |
| 14 | [męsœ̣́u̯n] | 11: [męzọ̃́ũn] | diacritic:1, substituted_chars:2 |
| 15 | [męsœ̣́n] | 13: [męzọ̃́n] | substituted_chars:2 |
| 16 | [męsœ̨́n] | 13: [męzọ̃́n] | substituted_chars:2 |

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
| 1 | [iṅgéniu] | 1: [ĭngĕ́nyŭ(m)] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 2 | [iṅgényu] | 1: [ĭngĕ́nyŭ(m)] | diacritic:1, missing_chars:1 |
| 3 | [iṅgę́nyu] | 2: [ĭngę́nyŭ] | diacritic:1 |
| 4 | [iṅgę́n̮u] | 3: [ĭngę́n̮ŭ] | diacritic:1 |
| 5 | [ẹṅgę́n̮u] | 4: [ẹngę́n̮ŭ] | diacritic:1 |
| 6 | [ẹṅgíęn̮u] | 4: [ẹngę́n̮ŭ] | stress, diacritic:1, extra_chars:1 |
| 7 | [ẹṅgíęn̮ọ] | 4: [ẹngę́n̮ŭ] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 8 | [ẹṅgíẹn̮ọ] | 12: [ẹndžíẹn̮ọ] | substituted_chars:2, missing_chars:1 |
| 9 | [ẹṅgíẹn̮] | 4: [ẹngę́n̮ŭ] | unrelated |
| 10 | [ẹṅgíẹi̯n] | 14: [ẹndžíẹi̯n̮] | diacritic:1, substituted_chars:2, missing_chars:1 |
| 11 | [ẹṅgíẹĩn] | 4: [ẹngę́n̮ŭ] | unrelated |
| 12 | [ẹ̃ṅgíẹĩn] | 20: [ãnžín] | unrelated |
| 13 | [ãṅgíẹĩn] | 20: [ãnžín] | unrelated |
| 14 | [ãṅgíẹĩ] | 20: [ãnžín] | unrelated |

## canes > chiens (2026_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kánes] | [kā́nēs] | ✓ |
| 1 | [kánes] | | not found |
| 2 | [t͜šánes] | | not found |
| 3 | [t͜šẹ́nes] | | not found |
| 4 | [t͜šíẹnes] | | not found |
| 5 | [t͜šíẹns] | [t͜šíẹns] (step 7) | ✓ |
| 6 | [tšíẹns] | [tšíẹns] (step 8) | ✓ |
| 7 | [tšíẹ̃ns] | [tšíẹ̃ns] (step 9) | ✓ wrong_date |
| 8 | [tšiẹ̃́ns] | | not found |
| 9 | [tšyẹ̃́ns] | [tšyẹ̃́ns] (step 12) | ✓ |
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
| 10 | [tšĩ́ẹ̃ns] | 7: [tšíẹ̃ns] | diacritic:1 |
| 11 | [tšĩẹ̃́ns] | 7: [tšíẹ̃ns] | stress, diacritic:1 |
| 13 | [šyẹ̃́ns] | 9: [tšyẹ̃́ns] | missing_chars:1 |
| 14 | [šyẹ̃́n] | 12: [šyę̃́n] | diacritic:1 |
| 15 | [šẹ̃́n] | 12: [šyę̃́n] | diacritic:1, missing_chars:1 |
| 16 | [šẹ̃́] | 13: [šyę̃́] | unrelated |
