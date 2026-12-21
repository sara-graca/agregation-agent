# gpt5-v4 — test, run 3

Model `gpt-5`, prompt `v4`, last run 2026-12-21T00:19:38+00:00.

Change from `baselines/gpt5`: prompt v4 instead of v1 (says to derive the word down to modern French) and IPA symbols converted to Bourciez, like qwen8b_ipa-conversion and the agents

## Summary

| | |
|---|---|
| words scored | 3/3 |
| Latin form correct | 1/3 |
| final form correct | 0/3 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | – |
| weighted score: etymon / steps | 0.77 / 0.00 |

Errors (number of model steps with each tag): substituted_chars 16, stress 13, diacritic 12, extra_chars 9, unrelated 9, missing_chars 6

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| *ma(n)sionem > maison | ✓ | 0/15 | 0/11 | – | ✗ | – | stress, diacritic, substituted_chars |
| ingenium > engien | ✗ | 0/24 | 0/10 | – | ✗ | – | unrelated, extra_chars, substituted_chars |
| canes > chiens | ✗ | 0/13 | 0/9 | – | ✗ | – | substituted_chars, extra_chars, unrelated |

## *ma(n)sionem > maison (2024_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [mansĭṓnem] | [mansiṓnem] | ✓ |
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
| 1 | [mansyōnẹ́m] ← [mansjōnem] | 1: [ma(n)sĭṓnem] | stress, diacritic:1, substituted_chars:1 |
| 2 | [mãsyōnẹ́m] ← [mãsjōnem] | 2: [masyṓne(m)] | stress, diacritic:2 |
| 3 | [mãzyōnẹ́m] ← [mãzjōnem] | 2: [masyṓne(m)] | stress, diacritic:2, substituted_chars:1 |
| 4 | [mãizyōnẹ́m] ← [mãizjōnem] | 2: [masyṓne(m)] | stress, diacritic:1, substituted_chars:2, extra_chars:1 |
| 5 | [maizyōnẹ́m] ← [maizjōnem] | 2: [masyṓne(m)] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 6 | [maizōnem] | 2: [masyṓne(m)] | stress, substituted_chars:2 |
| 7 | [maizōne] | 2: [masyṓne(m)] | stress, substituted_chars:2, missing_chars:1 |
| 8 | [maizōn] | 8: [mai̯zọ́un] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 9 | [maizõn] | 8: [mai̯zọ́un] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 10 | [mèzõn] | 13: [męzọ̃́n] | stress, diacritic:2 |
| 11 | [mèzõ] | 15: [męzǫ̃́] | stress, diacritic:2 |

## ingenium > engien (2025_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [ĭngĕ́nĭŭm] | [in'génium] | ✗ extra_chars:1 |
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
| 1 | [in'géniu] | 1: [ĭngĕ́nyŭ(m)] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 2 | [en'géniu] | 1: [ĭngĕ́nyŭ(m)] | substituted_chars:2, extra_chars:1, missing_chars:1 |
| 3 | [en'y̌éniu] ← [en'ǰéniu] | 1: [ĭngĕ́nyŭ(m)] | unrelated |
| 4 | [en'y̌ienú] ← [en'ǰienu] | 19: [ãndžín] | unrelated |
| 5 | [en'y̌iẹ́n] ← [en'ǰien] | 19: [ãndžín] | unrelated |
| 6 | [en'žien] | 19: [ãndžín] | stress, substituted_chars:2, extra_chars:1 |
| 7 | [en'žyẹ̃́] ← [en'žjẽ] | 15: [ẹndžín̮] | unrelated |
| 8 | [en'žẽ] | 15: [ẹndžín̮] | unrelated |
| 9 | [ẽ'žẽ] | 24: [ãžę̃́] | unrelated |
| 10 | [ã'žẽ] | 24: [ãžę̃́] | stress, diacritic:1, extra_chars:1 |

## canes > chiens (2026_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kánes] | [ká.nes] | ✗ extra_chars:1 |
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
| 1 | [ká.ne.s] | 1: [kánes] | extra_chars:2 |
| 2 | [tchá.ne.s] | 1: [kánes] | unrelated |
| 3 | [chá.ne.s] | 1: [kánes] | substituted_chars:1, extra_chars:3 |
| 4 | [cháines] | 1: [kánes] | substituted_chars:1, extra_chars:2 |
| 5 | [cháins] | 1: [kánes] | unrelated |
| 6 | [chyéns] ← [chjéns] | 9: [tšyẹ̃́ns] | diacritic:1, substituted_chars:2 |
| 7 | [chyẹ̀́ns] ← [chjèns] | 9: [tšyẹ̃́ns] | diacritic:1, substituted_chars:2 |
| 8 | [chyẹ̃́s] ← [chjẽs] | 9: [tšyẹ̃́ns] | substituted_chars:2, missing_chars:1 |
| 9 | [chyẹ̃́] ← [chjẽ] | 13: [šyę̃́] | unrelated |
