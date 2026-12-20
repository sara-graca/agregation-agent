# gpt5_agent-period-apply-rebuilt — dev

Model `gpt-5`, prompt `react-period-apply`, last run 2026-12-20T01:22:38+00:00.

Change from `react/loop6/qwen8b_agent-period-apply-rebuilt`: Loop 6 with GPT-5: same tools, prompt, context and max_turns as qwen8b_agent-period-apply-rebuilt

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 2/8 |
| jury steps found, exact (recall) | 0.39 |
| model steps that are right, exact (precision) | 0.38 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.98 |
| weighted score: etymon / steps | 1.00 / 0.47 |

Errors (number of model steps with each tag): diacritic 50, substituted_chars 17, missing_chars 13, extra_chars 8, stress 5, parentheses 3, tie_bar 1, unrelated 1, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 2/13 | 2/12 | 1.00 | ✗ | 1.00 | diacritic, missing_chars |
| bonitate > bonté | ✓ | 8/15 | 8/14 | 1.00 | ✗ | 1.00 | extra_chars, diacritic, substituted_chars |
| pugnos > poinz | ✓ | 4/17 | 4/9 | 1.00 | ✗ | 1.00 | substituted_chars, diacritic, missing_chars |
| regem > rei | ✓ | 9/11 | 9/13 | 1.00 | ✓ | 1.00 | diacritic, missing_chars, stress |
| peccatos > pechiez | ✓ | 0/24 | 0/17 | – | ✗ | – | diacritic, stress, substituted_chars |
| cinerem > cendre | ✗ | 7/10 | 7/16 | 1.00 | ✓ | 0.86 | diacritic, missing_chars, substituted_chars |
| meliorem > meillor | ✗ | 1/12 | 1/15 | – | ✗ | 1.00 | diacritic, substituted_chars, extra_chars |
| calidum > chaut | ✓ | 9/16 | 9/13 | 1.00 | ✗ | 1.00 | parentheses, missing_chars |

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
| 11 | [šãntẹ́r] | | not found |
| 12 | [šãntẹ́] | | not found |
| 13 | [šãtẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantárę] | 1: [kantáre] | diacritic:1 |
| 2 | [k̮antárę] | 2: [k̮antáre] | diacritic:1 |
| 3 | [t̮antárę] | 3: [t̮antáre] | diacritic:1 |
| 4 | [t͜šantárę] | 4: [t͜šantáre] | diacritic:1 |
| 5 | [t͜šantáęrę] | 5: [t͜šantáęre] | diacritic:1 |
| 6 | [t͜šantę́rę] | 6: [t͜šantę̄́re] | diacritic:1 |
| 7 | [tšantę́rę] | 7: [tšantę̄́re] | diacritic:1 |
| 10 | [šãntę́r] | 9: [tšãntę̄́r] | missing_chars:1 |
| 11 | [šãntę́] | 12: [šãntẹ́] | diacritic:1 |
| 12 | [šãtę́] | 13: [šãtẹ́] | diacritic:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | [bǫnĭtátę] (step 1) | ✓ |
| 2 | [bǫnẹtā́tę] | [bǫnẹtátę] (step 2) | ✓ |
| 3 | [bǫntā́tę] | [bǫntátę] (step 3) | ✓ |
| 4 | [bọntā́tę] | [bọntátę] (step 4) | ✓ |
| 5 | [bọntā́dę] | [bọntádę] (step 5) | ✓ |
| 6 | [bọntā́δę] | | not found |
| 7 | [bọntáęδę] | [bọntáęδę] (step 7) | ✓ |
| 8 | [bọntę̄́δę] | [bọntę́δę] (step 8) | ✓ |
| 9 | [bọntę̄́δ] | [bọntę́δ] (step 9) | ✓ |
| 10 | [bọntę̄́θ] | | not found |
| 11 | [bọntę̄́] | | not found |
| 12 | [bọntẹ̄́] | | not found |
| 13 | [bọ̃ntẹ̄́] | | not found |
| 14 | [bǫ̃ntẹ̄́] | | not found |
| 15 | [bǫ̃tẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 6 | [bọntáędę] | 5: [bọntā́dę] | extra_chars:1 |
| 10 | [bọntẹ́δ] | 9: [bọntę̄́δ] | diacritic:1 |
| 11 | [bọ̃ntẹ́δ] | 13: [bọ̃ntẹ̄́] | extra_chars:1 |
| 12 | [bǫ̃ntẹ́δ] | 14: [bǫ̃ntẹ̄́] | extra_chars:1 |
| 13 | [bǫ̃tẹ́δ] | 15: [bǫ̃tẹ́] | extra_chars:1 |
| 14 | [bǫ̃tę́δ] | 9: [bọntę̄́δ] | substituted_chars:1, missing_chars:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] | ✓ |
| 1 | [pŭ́ṅnọs] | [púṅnọs] (step 1) | ✓ |
| 2 | [pŭ́yn̮n̮ọs] | [púyn̮n̮ọs] (step 2) | ✓ |
| 3 | [pọ́yn̮n̮ọs] | [pọ́yn̮n̮ọs] (step 3) | ✓ |
| 4 | [pọ́yn̮ọs] | [pọ́yn̮ọs] (step 4) | ✓ |
| 5 | [pọ́yn̮s] | | not found |
| 6 | [pọ́yn̮ts] | | not found |
| 7 | [pọ́i̯nts] | | not found |
| 8 | [pọ́ĩnts] | | not found |
| 9 | [pọ̃́ĩnts] | | not found |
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
| 5 | [pọ́i̯n̮ọs] | 4: [pọ́yn̮ọs] | substituted_chars:1 |
| 6 | [pọ́ĩn̮ọs] | 4: [pọ́yn̮ọs] | substituted_chars:1 |
| 7 | [pọ̃́ĩn̮ọs] | 4: [pọ́yn̮ọs] | diacritic:1, substituted_chars:1 |
| 8 | [pǫ̃́ĩn̮ọs] | 4: [pọ́yn̮ọs] | diacritic:1, substituted_chars:1 |
| 9 | [pǫ̃́ĩn̮ọ] | 4: [pọ́yn̮ọs] | diacritic:1, substituted_chars:1, missing_chars:1 |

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
| 4 | [rẹ́yy] | 3: [rẹ́yye] | missing_chars:1 |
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
| 16 | [pẹtšíẹts] | | not found |
| 17 | [pe̥tšíẹts] / [pẹtšíẹts] | | not found |
| 18 | [pe̥tšiẹ́ts] / [pẹtšiẹ́ts] | | not found |
| 19 | [pe̥tšyẹ́ts] / [pẹtšyẹ́ts] | | not found |
| 20 | [pe̥šyẹ́s] / [pẹšyẹ́s] | | not found |
| 21 | [pe̥šyẹ́(z)] / [pẹšyẹ́(z)] | | not found |
| 22 | [pe̥š(y)ẹ́(z)] / [pẹš(y)ẹ́(z)] | | not found |
| 23 | [pœšẹ́(z)] / [pẹšẹ́(z)] | | not found |
| 24 | [pẹšẹ́(z)] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pękkátọs] | 1: [pẹkkā́tos] | diacritic:2 |
| 2 | [pẹkkátọs] | 1: [pẹkkā́tos] | diacritic:1 |
| 3 | [pẹkkádọs] | 2: [pẹkkā́dos] | diacritic:1 |
| 4 | [pẹkk̮ádọs] | 3: [pẹkk̮ā́dos] | diacritic:1 |
| 5 | [pẹtt̮ádọs] | 4: [pẹtt̮ā́dos] | diacritic:1 |
| 6 | [pẹtt͜šádọs] | 5: [pẹtt͜šā́dos] | diacritic:1 |
| 7 | [pẹtt͜šẹ́dọs] | 5: [pẹtt͜šā́dos] | diacritic:1, substituted_chars:1 |
| 8 | [pẹtt͜šíẹdọs] | 10: [pẹtt͜šíẹdos] | diacritic:1 |
| 9 | [pẹtt͜šíẹδọs] | 11: [pẹtt͜šiẹ́δos] | stress, diacritic:1 |
| 10 | [pẹttšíẹδọs] | 11: [pẹtt͜šiẹ́δos] | stress, tie_bar, diacritic:1 |
| 11 | [pẹtšíẹδọs] | 11: [pẹtt͜šiẹ́δos] | stress, diacritic:1, missing_chars:1 |
| 12 | [pętšíẹδọs] | 11: [pẹtt͜šiẹ́δos] | stress, diacritic:2, missing_chars:1 |
| 13 | [pętšiẹ́δọs] | 11: [pẹtt͜šiẹ́δos] | diacritic:2, missing_chars:1 |
| 14 | [pętšyẹ́δọs] | 19: [pe̥tšyẹ́ts] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 15 | [pęšyẹ́δọs] | 20: [pe̥šyẹ́s] | diacritic:1, extra_chars:2 |
| 16 | [pęšẹ́δọs] | 20: [pe̥šyẹ́s] | unrelated |
| 17 | [pęšẹ́δọ] | 23: [pœšẹ́(z)] | substituted_chars:2, extra_chars:1 |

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
| 9 | [sã́drœ] | [sã́drœ] (step 14) | ✓ |
| 10 | [sã́dR] | [sã́dR] (step 16) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nĕrĕ] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [kĭ́nrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [kẹ́nrĕ] | 1: [kẹ́nęrę] | diacritic:1, missing_chars:1 |
| 4 | [k̮ẹ́nrĕ] | 1: [kẹ́nęrę] | diacritic:2, missing_chars:1 |
| 5 | [t̮ẹ́nrĕ] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 6 | [t͜sẹ́nrĕ] | 2: [t͜sẹ́ndrę] | diacritic:1, missing_chars:1 |
| 7 | [t͜sẹ́ndrĕ] | 2: [t͜sẹ́ndrę] | diacritic:1 |
| 8 | [tsẹ́ndrĕ] | 3: [tsẹ́ndrę] | diacritic:1 |
| 15 | [sã́dRœ] | 9: [sã́drœ] | substituted_chars:1 |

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
| 3 | [męlyọ́rę] | 1: [melyṓre] | diacritic:3 |
| 4 | [męl̮ọ́rę] | 2: [mel̮ọ́re] | diacritic:2 |
| 5 | [mẹl̮ọ́rę] | 3: [mẹl̮ọ́re] | diacritic:1 |
| 6 | [mẹl̮ọ́u̯rę] | 3: [mẹl̮ọ́re] | diacritic:1, extra_chars:1 |
| 7 | [mẹl̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:1 |
| 8 | [me̥l̮ọ́u̯r] | 5: [mẹl̮ọ́ur] | diacritic:2 |
| 9 | [me̥l̮ẹ́u̯r] | 6: [mẹl̮ẹ́ur] | diacritic:2 |
| 10 | [me̥l̮œ̣́u̯r] | 7: [męl̮œ̣́ur] | diacritic:2 |
| 11 | [me̥l̮œ̣́r] | 8: [męl̮œ̣́r] | diacritic:1 |
| 12 | [me̥yœ̣́r] | 9: [męyœ̣́r] | diacritic:1 |
| 13 | [mœyœ̣́r] | 9: [męyœ̣́r] | substituted_chars:1 |
| 14 | [mœyœ̨́r] | 9: [męyœ̣́r] | diacritic:1, substituted_chars:1 |
| 15 | [mœyœ̨́R] | 12: [męyœ̨́R] | substituted_chars:1 |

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
| 8 | [tšáłdọ] | [tšắłdọ] (step 8) | ✓ |
| 9 | [tšáłd] | [tšắłd] (step 9) | ✓ |
| 10 | [tšáłt] | [tšắłt] (step 10) | ✓ |
| 11 | [tšáu̯t] | [tšắu̯t] (step 11) | ✓ |
| 12 | [šáu̯t] | | not found |
| 13 | [šáu̯(t)] | [šắu̯] (step 13) | ≈ parentheses |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 12 | [tšắu̯] | 11: [tšáu̯t] | missing_chars:1 |
