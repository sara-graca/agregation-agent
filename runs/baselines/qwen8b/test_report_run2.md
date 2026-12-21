# qwen8b — test, run 2

Model `qwen3:8b`, prompt `v4`, last run 2026-12-21T00:30:41+00:00.

## Summary

| | |
|---|---|
| words scored | 3/3 |
| Latin form correct | 0/3 |
| final form correct | 0/3 |
| jury steps found, exact (recall) | 0.00 |
| model steps that are right, exact (precision) | 0.00 |
| order (words with 2+ steps found) | – |
| dates | – |
| weighted score: etymon / steps | 0.17 / 0.00 |

Errors (number of model steps with each tag): unrelated 7, ipa_symbol 5, stress 3, substituted_chars 2, extra_chars 1, diacritic 1, missing_chars 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| *ma(n)sionem > maison | ✗ | 0/15 | 0/1 | – | ✗ | – | unrelated |
| ingenium > engien | ✗ | 0/24 | 0/4 | – | ✗ | – | ipa_symbol, unrelated |
| canes > chiens | ✗ | 0/13 | 0/5 | – | ✗ | – | stress, substituted_chars, unrelated |

## *ma(n)sionem > maison (2024_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [mansĭṓnem] | [ma(n)isɔ̃nem] | ✗ stress, substituted_chars:3 |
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
| 1 | [ma(n)isɔ̃n] | 8: [mai̯zọ́un] | unrelated |

## ingenium > engien (2025_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [ĭngĕ́nĭŭm] | [ɪŋˈʒeː.njʊm] | ✗ ipa_symbol:j, ipa_symbol:ŋ, ipa_symbol:ˈ, ipa_symbol:ː, ipa_symbol:ʒ, stress, substituted_chars:5, extra_chars:1 |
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
| 1 | [ɪŋˈʒeː.njʊm] | 1: [ĭngĕ́nyŭ(m)] | ipa_symbol:j, ipa_symbol:ŋ, ipa_symbol:ˈ, ipa_symbol:ː, ipa_symbol:ʒ, unrelated |
| 2 | [ɪŋˈʒeː.njʊ] | 1: [ĭngĕ́nyŭ(m)] | ipa_symbol:j, ipa_symbol:ŋ, ipa_symbol:ˈ, ipa_symbol:ː, ipa_symbol:ʒ, unrelated |
| 3 | [ɪŋˈʒeː.nj] | 19: [ãndžín] | ipa_symbol:j, ipa_symbol:ŋ, ipa_symbol:ˈ, ipa_symbol:ː, ipa_symbol:ʒ, unrelated |
| 4 | [ɑ̃ˈʒɛ̃] | 24: [ãžę̃́] | ipa_symbol:ˈ, ipa_symbol:ʒ, unrelated |

## canes > chiens (2026_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kánes] | [kānes] | ✗ stress |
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
| 1 | [kānes] | 1: [kánes] | stress |
| 2 | [chānes] | 1: [kánes] | stress, substituted_chars:1, extra_chars:1 |
| 3 | [čiēns] | 5: [t͜šíẹns] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 4 | [čiēn] | 12: [šyę̃́n] | unrelated |
| 5 | [ʃjɛ̃] | 13: [šyę̃́] | ipa_symbol:j, ipa_symbol:ʃ, unrelated |
