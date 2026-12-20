# gpt5_agent-period-apply — dev

Model `gpt-5`, prompt `react-period-apply`, last run 2026-12-20T12:29:06+00:00.

Change from `react/loop5/qwen8b_agent-period-apply`: Loop 5 with GPT-5: same tools, prompt and max_turns as qwen8b_agent-period-apply

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 5/8 |
| jury steps found, exact (recall) | 0.44 |
| model steps that are right, exact (precision) | 0.46 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.89 |
| weighted score: etymon / steps | 1.00 / 0.60 |

Errors (number of model steps with each tag): diacritic 35, missing_chars 11, substituted_chars 11, extra_chars 7, wrong_date 5, parentheses 4, tie_bar 3, unrelated 2, stress 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 5/13 | 5/13 | 1.00 | ✓ | 0.60 | diacritic, missing_chars, wrong_date |
| bonitate > bonté | ✓ | 8/15 | 8/11 | 1.00 | ✓ | 1.00 | substituted_chars, extra_chars |
| pugnos > poinz | ✓ | 9/17 | 9/13 | 1.00 | ✗ | 1.00 | missing_chars, diacritic, unrelated |
| regem > rei | ✓ | 9/11 | 9/13 | 1.00 | ✓ | 1.00 | diacritic, extra_chars, stress |
| peccatos > pechiez | ✓ | 4/24 | 4/15 | 1.00 | ✓ | 0.80 | diacritic, extra_chars, missing_chars |
| cinerem > cendre | ✗ | 6/10 | 6/16 | 1.00 | ✓ | 0.83 | diacritic, substituted_chars, missing_chars |
| meliorem > meillor | ✗ | 1/12 | 1/13 | – | ✗ | 1.00 | diacritic, substituted_chars, extra_chars |
| calidum > chaut | ✓ | 7/16 | 7/14 | 1.00 | ✗ | 0.92 | parentheses, tie_bar, wrong_date |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantā́rĕ] | ✓ |
| 1 | [kantáre] | | not found |
| 2 | [k̮antáre] | | not found |
| 3 | [t̮antáre] | | not found |
| 4 | [t͜šantáre] | | not found |
| 5 | [t͜šantáęre] | | not found |
| 6 | [t͜šantę̄́re] | | not found |
| 7 | [tšantę̄́re] | | not found |
| 8 | [tšantę̄́r] | [tšantę́r] (step 8) | ✓ |
| 9 | [tšãntę̄́r] | [tšãntę́r] (step 9) | ✓ |
| 10 | [tšãntẹ̄́r] | | not found |
| 11 | [šãntẹ́r] | [šãntẹ́r] (step 11) | ✓ wrong_date |
| 12 | [šãntẹ́] | [šãntẹ́] (step 12) | ✓ wrong_date |
| 13 | [šãtẹ́] | [šãtẹ́] (step 13) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantárę] | 1: [kantáre] | diacritic:1 |
| 2 | [k̮antárę] | 2: [k̮antáre] | diacritic:1 |
| 3 | [t̮antárę] | 3: [t̮antáre] | diacritic:1 |
| 4 | [t͜šantárę] | 4: [t͜šantáre] | diacritic:1 |
| 5 | [t͜šantáęrę] | 5: [t͜šantáęre] | diacritic:1 |
| 6 | [t͜šantę́rę] | 6: [t͜šantę̄́re] | diacritic:1 |
| 7 | [t͜šantę́r] | 6: [t͜šantę̄́re] | missing_chars:1 |
| 10 | [šãntę́r] | 9: [tšãntę̄́r] | missing_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnĭtátę] (step 1) | ✓ |
| 2 | [bǫnẹtā́tę] | | not found |
| 3 | [bǫntā́tę] | [bǫntátę] (step 2) | ✓ |
| 4 | [bọntā́tę] | [bọntátę] (step 3) | ✓ |
| 5 | [bọntā́dę] | | not found |
| 6 | [bọntā́δę] | | not found |
| 7 | [bọntáęδę] | | not found |
| 8 | [bọntę̄́δę] | | not found |
| 9 | [bọntę̄́δ] | | not found |
| 10 | [bọntę̄́θ] | | not found |
| 11 | [bọntę̄́] | [bọntę́] (step 7) | ✓ |
| 12 | [bọntẹ̄́] | [bọntẹ́] (step 8) | ✓ |
| 13 | [bọ̃ntẹ̄́] | [bọ̃ntẹ́] (step 9) | ✓ |
| 14 | [bǫ̃ntẹ̄́] | [bǫ̃ntẹ́] (step 10) | ✓ |
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] (step 11) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 4 | [bọntáętę] | 4: [bọntā́tę] | extra_chars:1 |
| 5 | [bọntę́tę] | 4: [bọntā́tę] | substituted_chars:1 |
| 6 | [bọntę́t] | 9: [bọntę̄́δ] | substituted_chars:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] | ✓ |
| 1 | [pŭ́ṅnọs] | [púṅnọs] (step 1) | ✓ |
| 2 | [pŭ́yn̮n̮ọs] | [púyn̮n̮ọs] (step 2) | ✓ |
| 3 | [pọ́yn̮n̮ọs] | [pọ́yn̮n̮ọs] (step 3) | ✓ |
| 4 | [pọ́yn̮ọs] | [pọ́yn̮ọs] (step 4) | ✓ |
| 5 | [pọ́yn̮s] | [pọ́yn̮s] (step 5) | ✓ |
| 6 | [pọ́yn̮ts] | [pọ́yn̮ts] (step 6) | ✓ |
| 7 | [pọ́i̯nts] | [pọ́i̯nts] (step 7) | ✓ |
| 8 | [pọ́ĩnts] | [pọ́ĩnts] (step 8) | ✓ |
| 9 | [pọ̃́ĩnts] | [pọ̃́ĩnts] (step 9) | ✓ |
| 10 | [pọ̃́ẹ̃nts] | | not found |
| 11 | [pṹẹ̃nts] | | not found |
| 12 | [pũẹ̃́nts] | | not found |
| 13 | [pwẹ̃́nts] | | not found |
| 14 | [pwẹ̃́ns] | | not found |
| 15 | [pwę̃́ns] | | not found |
| 16 | [pwę̃́n(s)] | | not found |
| 17 | [pwę̃́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 10 | [pọ̃́ĩns] | 9: [pọ̃́ĩnts] | missing_chars:1 |
| 11 | [pǫ̃́ĩns] | 8: [pọ́ĩnts] | diacritic:1, missing_chars:1 |
| 12 | [pǫ̃́ĩn] | 8: [pọ́ĩnts] | diacritic:1, missing_chars:2 |
| 13 | [pǫ̃́ĩ] | 17: [pwę̃́] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgĕ] (step 1) | ✓ |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] (step 5) | ✓ |
| 5 | [rẹ́i̯] | [rẹ́i̯] (step 6) | ✓ |
| 6 | [rǫ́i̯] | [rǫ́i̯] (step 7) | ✓ |
| 7 | [rúẹ̯] | [rúẹ̯] (step 8) | ✓ |
| 8 | [rwẹ́] | [rwẹ́] (step 10) | ✓ |
| 9 | [rwę́] | [rwę́] (step 11) | ✓ |
| 10 | [Rwę́] | [Rwę́] (step 12) | ✓ |
| 11 | [Rwá] | [Rwá] (step 13) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [rẹ́gę] | 2: [rẹ́ge] | diacritic:1 |
| 3 | [rẹ́yyę] | 3: [rẹ́yye] | diacritic:1 |
| 4 | [rẹ́yę] | 4: [rẹ́y] | extra_chars:1 |
| 9 | [ruẹ́] | 7: [rúẹ̯] | stress, diacritic:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pekkā́tōs] | ✓ |
| 1 | [pẹkkā́tos] | | not found |
| 2 | [pẹkkā́dos] | | not found |
| 3 | [pẹkk̮ā́dos] | | not found |
| 4 | [pẹtt̮ā́dos] | | not found |
| 5 | [pẹtt͜šā́dos] | | not found |
| 6 | [pẹtt͜šáędos] | | not found |
| 7 | [pẹtt͜šíaędos] | | not found |
| 8 | [pẹtt͜šíęędos] | | not found |
| 9 | [pẹtt͜šíędos] | | not found |
| 10 | [pẹtt͜šíẹdos] | | not found |
| 11 | [pẹtt͜šiẹ́δos] | | not found |
| 12 | [pẹtt͜šíẹδs] | | not found |
| 13 | [pẹtt͜šíẹθs] | | not found |
| 14 | [pẹtt͜šíẹts] | | not found |
| 15 | [pẹttšíẹts] | | not found |
| 16 | [pẹtšíẹts] | [pẹtšíẹts] (step 10) | ✓ |
| 17 | [pe̥tšíẹts] / [pẹtšíẹts] | | not found |
| 18 | [pe̥tšiẹ́ts] / [pẹtšiẹ́ts] | [pẹtšiẹ́ts] (step 11) | ✓ |
| 19 | [pe̥tšyẹ́ts] / [pẹtšyẹ́ts] | [pẹtšyẹ́ts] (step 12) | ✓ |
| 20 | [pe̥šyẹ́s] / [pẹšyẹ́s] | [pẹšyẹ́s] (step 13) | ✓ |
| 21 | [pe̥šyẹ́(z)] / [pẹšyẹ́(z)] | | not found |
| 22 | [pe̥š(y)ẹ́(z)] / [pẹš(y)ẹ́(z)] | | not found |
| 23 | [pœšẹ́(z)] / [pẹšẹ́(z)] | [pẹšẹ́] (step 15) | ≈ parentheses, wrong_date |
| 24 | [pẹšẹ́(z)] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pękkátọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 2 | [pękk̮átọs] | 1: [pẹkkā́tos] | diacritic:3 |
| 3 | [pẹkk̮átọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 4 | [pẹtt̮átọs] | 4: [pẹtt̮ā́dos] | diacritic:1, substituted_chars:1 |
| 5 | [pẹtt͜šátọs] | 5: [pẹtt͜šā́dos] | diacritic:1, substituted_chars:1 |
| 6 | [pẹtt͜šẹ́tọs] | 14: [pẹtt͜šíẹts] | stress, extra_chars:1, missing_chars:1 |
| 7 | [pẹtt͜šíẹtọs] | 14: [pẹtt͜šíẹts] | extra_chars:1 |
| 8 | [pẹt͜šíẹtọs] | 14: [pẹtt͜šíẹts] | extra_chars:1, missing_chars:1 |
| 9 | [pẹtšíẹtọs] | 16: [pẹtšíẹts] | extra_chars:1 |
| 14 | [pẹšẹ́s] | 20: [pẹšyẹ́s] | missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] | ✗ parentheses |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | | not found |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | [tsẹ́ndre̥] (step 9) | ✓ |
| 5 | [tsẹ̃́ndre̥] | [tsẹ̃́ndre̥] (step 10) | ✓ |
| 6 | [tsã́ndre̥] | [tsã́ndre̥] (step 11) | ✓ |
| 7 | [sã́ndre̥] | [sã́ndre̥] (step 12) | ✓ |
| 8 | [sã́ndrœ] | [sã́ndrœ] (step 13) | ✓ |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | [sã́dR] (step 16) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nĕrĕ] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kĭ́nrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [k̮ĭ́nrĕ] | 1: [kẹ́nęrę] | unrelated |
| 4 | [k̮ĭ́ndrĕ] | 7: [sã́ndre̥] | diacritic:1, substituted_chars:2 |
| 5 | [t̮ĭ́ndrĕ] | 7: [sã́ndre̥] | diacritic:1, substituted_chars:2 |
| 6 | [t͜sĭ́ndrĕ] | 2: [t͜sẹ́ndrę] | diacritic:1, substituted_chars:1 |
| 7 | [t͜sẹ́ndrĕ] | 2: [t͜sẹ́ndrę] | diacritic:1 |
| 8 | [tsẹ́ndrĕ] | 3: [tsẹ́ndrę] | diacritic:1 |
| 14 | [sã́ndr] | 7: [sã́ndre̥] | missing_chars:1 |
| 15 | [sã́dr] | 9: [sã́drœ] | missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | [mĕlyṓrĕ] (step 2) | ✓ |
| 2 | [meyl̮yọ́re] / [mel̮ọ́re] | | not found |
| 3 | [mẹyl̮yọ́re] / [mẹl̮ọ́re] | | not found |
| 4 | [mẹyl̮yọ́ure] / [mẹl̮ọ́ure] | | not found |
| 5 | [mẹl̮ọ́ur] | | not found |
| 6 | [mẹl̮ẹ́ur] | | not found |
| 7 | [męl̮œ̣́ur] | | not found |
| 8 | [męl̮œ̣́r] | | not found |
| 9 | [męl̮œ̣́r] / [męyœ̣́r] | | not found |
| 10 | [męl̮œ̣́] | | not found |
| 11 | [męl̮œ̨́R] | | not found |
| 12 | [męyœ̨́R] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [mĕlĭṓrĕ] | 1: [melyṓre] | substituted_chars:1 |
| 3 | [mĕl̮ṓrĕ] | 2: [mel̮ọ́re] | diacritic:1 |
| 4 | [męl̮ọ́rę] | 2: [mel̮ọ́re] | diacritic:2 |
| 5 | [mẹl̮ọ́rę] | 3: [mẹl̮ọ́re] | diacritic:1 |
| 6 | [mẹl̮ọ́u̯rę] | 3: [mẹl̮ọ́re] | diacritic:1, extra_chars:1 |
| 7 | [mẹl̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1 |
| 8 | [mẹl̮ẹ́u̯r] | 6: [mẹl̮ẹ́ur] | diacritic:1 |
| 9 | [mẹl̮œ̣́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1, substituted_chars:1 |
| 10 | [mẹl̮œ̣́r] | 8: [męl̮œ̣́r] | diacritic:1 |
| 11 | [mẹyœ̣́r] | 9: [męyœ̣́r] | diacritic:1 |
| 12 | [mẹyœ̨́r] | 9: [męyœ̣́r] | diacritic:2 |
| 13 | [mẹyœ̨́R] | 12: [męyœ̨́R] | diacritic:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | [kắlĭdŭ] (step 1) | ≈ parentheses |
| 2 | [kál(ĭ)dŭ] | [kắldŭ] (step 2) | ≈ parentheses |
| 3 | [káłdŭ] | [kắłdŭ] (step 3) | ✓ |
| 4 | [k̮áłdŭ] | [k̮ắłdŭ] (step 4) | ✓ |
| 5 | [t̮áłdŭ] | [t̮ắłdŭ] (step 5) | ✓ |
| 6 | [t͜šáłdŭ] | [t͜šắłdŭ] (step 6) | ✓ |
| 7 | [t͜šáłdọ] | [t͜šắłdọ] (step 7) | ✓ |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | [t͜šắłd] (step 8) | ≈ tie_bar |
| 10 | [tšáłt] | [t͜šắłt] (step 9) | ≈ tie_bar |
| 11 | [tšáu̯t] | [tšắu̯t] (step 11) | ✓ wrong_date |
| 12 | [šáu̯t] | [šắu̯t] (step 12) | ✓ |
| 13 | [šáu̯(t)] | [šắu̯] (step 13) | ≈ parentheses |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 10 | [t͜šắu̯t] | 11: [tšáu̯t] | tie_bar |
| 14 | [šǫ́] | 16: [šọ́] | diacritic:1 |
