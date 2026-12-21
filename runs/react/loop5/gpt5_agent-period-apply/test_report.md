# gpt5_agent-period-apply — test

Model `gpt-5`, prompt `react-period-apply`, last run 2026-12-21T00:18:38+00:00.

Change from `react/loop5/qwen8b_agent-period-apply`: Loop 5 with GPT-5: same tools, prompt and max_turns as qwen8b_agent-period-apply

## Summary

| | |
|---|---|
| words scored | 3/3 |
| Latin form correct | 3/3 |
| final form correct | 2/3 |
| jury steps found, exact (recall) | 0.22 |
| model steps that are right, exact (precision) | 0.20 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.83 |
| weighted score: etymon / steps | 1.00 / 0.41 |

Errors (number of model steps with each tag): diacritic 23, substituted_chars 11, unrelated 8, missing_chars 7, parentheses 2, stress 2, extra_chars 2, wrong_date 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| *ma(n)sionem > maison | ✓ | 3/15 | 3/15 | 1.00 | ✓ | 1.00 | diacritic, substituted_chars, missing_chars |
| ingenium > engien | ✓ | 0/24 | 0/16 | – | ✗ | – | diacritic, unrelated, substituted_chars |
| canes > chiens | ✓ | 6/13 | 6/15 | 1.00 | ✓ | 0.67 | diacritic, wrong_date, substituted_chars |

## *ma(n)sionem > maison (2024_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [mansĭṓnem] | [mansĭṓnĕm] | ✓ |
| 1 | [ma(n)sĭṓnem] | [masĭṓnĕm] (step 1) | ≈ parentheses |
| 2 | [masyṓne(m)] | [masyṓnĕ] (step 3) | ≈ parentheses |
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
| 13 | [męzọ̃́n] | [męzọ̃́n] (step 13) | ✓ |
| 14 | [męzǫ̃́n] | [męzǫ̃́n] (step 14) | ✓ |
| 15 | [męzǫ̃́] | [męzǫ̃́] (step 15) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [masĭṓnĕ] | 1: [ma(n)sĭṓnem] | missing_chars:2 |
| 4 | [masyọ́nę] | 3: [masyọ́ne] | diacritic:1 |
| 5 | [mas̮ọ́nę] | 3: [masyọ́ne] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 6 | [mays̮ọ́nę] | 3: [masyọ́ne] | diacritic:1, substituted_chars:2 |
| 7 | [maysọ́nę] | 3: [masyọ́ne] | diacritic:1, substituted_chars:2 |
| 8 | [mai̯sọ́nę] | 3: [masyọ́ne] | diacritic:1, substituted_chars:2 |
| 9 | [mai̯sọ́n] | 8: [mai̯zọ́un] | substituted_chars:1, missing_chars:1 |
| 10 | [mẹi̯sọ́n] | 8: [mai̯zọ́un] | substituted_chars:2, missing_chars:1 |
| 11 | [męsọ́n] | 13: [męzọ̃́n] | diacritic:1, substituted_chars:1 |
| 12 | [męzọ́n] | 13: [męzọ̃́n] | diacritic:1 |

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
| 1 | [iṅgĕ́nyŭm] | 1: [ĭngĕ́nyŭ(m)] | diacritic:1 |
| 2 | [iṅgĕ́nyŭ] | 1: [ĭngĕ́nyŭ(m)] | diacritic:1, missing_chars:1 |
| 3 | [iṅgę́nyŭ] | 2: [ĭngę́nyŭ] | diacritic:1 |
| 4 | [iṅgę́n̮ŭ] | 3: [ĭngę́n̮ŭ] | diacritic:1 |
| 5 | [iṅgę́n̮ọ] | 3: [ĭngę́n̮ŭ] | diacritic:1, substituted_chars:1 |
| 6 | [ẹṅgę́n̮ọ] | 4: [ẹngę́n̮ŭ] | diacritic:1, substituted_chars:1 |
| 7 | [ẹṅgíęn̮ọ] | 4: [ẹngę́n̮ŭ] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 8 | [ẹṅgíęn̮] | 4: [ẹngę́n̮ŭ] | stress, diacritic:1, extra_chars:1, missing_chars:1 |
| 9 | [ẹṅgíẹn̮] | 4: [ẹngę́n̮ŭ] | unrelated |
| 10 | [ẹṅgiẹ́n̮] | 4: [ẹngę́n̮ŭ] | unrelated |
| 11 | [ẹ̃ṅgiẹ̃́n̮] | 16: [ẹ̃ndžín̮] | unrelated |
| 12 | [ẹ̃ṅgiẹ̃́i̯n] | 20: [ãnžín] | unrelated |
| 13 | [ãṅgiẹ̃́i̯n] | 20: [ãnžín] | unrelated |
| 14 | [ãṅgiẹ̃́ĩn] | 20: [ãnžín] | unrelated |
| 15 | [ãṅgĩẹ̃́ĩn] | 21: [ãnžĩ́n] | unrelated |
| 16 | [ãṅgĩẹ̃́ĩ] | 21: [ãnžĩ́n] | unrelated |

## canes > chiens (2026_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kánes] | [kắnēs] | ✓ |
| 1 | [kánes] | | not found |
| 2 | [t͜šánes] | | not found |
| 3 | [t͜šẹ́nes] | | not found |
| 4 | [t͜šíẹnes] | | not found |
| 5 | [t͜šíẹns] | [t͜šíẹns] (step 7) | ✓ |
| 6 | [tšíẹns] | [tšíẹns] (step 8) | ✓ |
| 7 | [tšíẹ̃ns] | [tšíẹ̃ns] (step 9) | ✓ wrong_date |
| 8 | [tšiẹ̃́ns] | [tšiẹ̃́ns] (step 10) | ✓ |
| 9 | [tšyẹ̃́ns] | [tšyẹ̃́ns] (step 11) | ✓ |
| 10 | [tšyę̃́ns] | | not found |
| 11 | [šyę̃́ns] | | not found |
| 12 | [šyę̃́n] | | not found |
| 13 | [šyę̃́] | [šyę̃́] (step 15) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kánẹs] | 1: [kánes] | diacritic:1 |
| 2 | [k̮ánẹs] | 1: [kánes] | diacritic:2 |
| 3 | [t̮ánẹs] | 1: [kánes] | diacritic:1, substituted_chars:1 |
| 4 | [t͜šánẹs] | 2: [t͜šánes] | diacritic:1 |
| 5 | [t͜šẹ́nẹs] | 3: [t͜šẹ́nes] | diacritic:1 |
| 6 | [t͜šíẹnẹs] | 4: [t͜šíẹnes] | diacritic:1 |
| 12 | [šyẹ̃́ns] | 9: [tšyẹ̃́ns] | missing_chars:1 |
| 13 | [šyẹ̃́n] | 12: [šyę̃́n] | diacritic:1 |
| 14 | [šyẹ̃́] | 13: [šyę̃́] | diacritic:1 |
