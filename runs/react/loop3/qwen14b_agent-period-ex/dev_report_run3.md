# qwen14b_agent-period-ex — dev, run 3

Model `qwen3:14b`, prompt `react-period-ex`, last run 2026-12-20T12:30:08+00:00.

Change from `react/loop2/qwen14b_agent-period`: one worked example (sancta > sainte) added to the prompt (prompt react-period-ex); replaces qwen14b_agent-latin-rules-ex, which also had search_rules and get_rule

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 6/8 |
| final form correct | 0/8 |
| jury steps found, exact (recall) | 0.01 |
| model steps that are right, exact (precision) | 0.03 |
| order (words with 2+ steps found) | – |
| dates | 1.00 |
| weighted score: etymon / steps | 1.00 / 0.01 |

Errors (number of model steps with each tag): substituted_chars 19, stress 16, diacritic 15, unrelated 12, extra_chars 6, missing_chars 6, quantity 3

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/2 | – | ✗ | – | unrelated |
| bonitate > bonté | ✓ | 0/15 | 0/2 | – | ✗ | – | diacritic, extra_chars, stress |
| pugnos > poinz | ✓ | 0/17 | 0/3 | – | ✗ | – | missing_chars, diacritic, substituted_chars |
| regem > rei | ✓ | 1/11 | 1/5 | – | ✗ | 1.00 | stress, diacritic |
| peccatos > pechiez | ✓ | 0/24 | 0/10 | – | ✗ | – | substituted_chars, diacritic, extra_chars |
| cinerem > cendre | ✗ | 0/10 | 0/10 | – | ✗ | – | unrelated, substituted_chars |
| meliorem > meillor | ✗ | 0/12 | 0/6 | – | ✗ | – | stress, diacritic, substituted_chars |
| calidum > chaut | ✓ | 0/16 | 0/4 | – | ✗ | – | stress, quantity, substituted_chars |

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
| 8 | [tšantę̄́r] | | not found |
| 9 | [tšãntę̄́r] | | not found |
| 10 | [tšãntẹ̄́r] | | not found |
| 11 | [šãntẹ́r] | | not found |
| 12 | [šãntẹ́] | | not found |
| 13 | [šãtẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantā́rĕ] > [kantā́r̮e̥] | 1: [kantáre] | unrelated |
| 2 | [kantā́r̮e̥] > [kantā́r̮e̥] > [kantā́r̮e̥] | 1: [kantáre] | unrelated |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bŏnĭtā́tĕ] | ✓ |
| 1 | [bǫnĭtátę] | | not found |
| 2 | [bǫnẹtā́tę] | | not found |
| 3 | [bǫntā́tę] | | not found |
| 4 | [bọntā́tę] | | not found |
| 5 | [bọntā́dę] | | not found |
| 6 | [bọntā́δę] | | not found |
| 7 | [bọntáęδę] | | not found |
| 8 | [bọntę̄́δę] | | not found |
| 9 | [bọntę̄́δ] | | not found |
| 10 | [bọntę̄́θ] | | not found |
| 11 | [bọntę̄́] | | not found |
| 12 | [bọntẹ̄́] | | not found |
| 13 | [bọ̃ntẹ̄́] | | not found |
| 14 | [bǫ̃ntẹ̄́] | | not found |
| 15 | [bǫ̃tẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bŏnẹtā́tĕ̥] | 2: [bǫnẹtā́tę] | diacritic:2 |
| 2 | [bõnę́tę̥] ← [bõnɛtɛ̥] | 11: [bọntę̄́] | stress, diacritic:2, extra_chars:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púṅnōs] | ✓ |
| 1 | [pŭ́ṅnọs] | | not found |
| 2 | [pŭ́yn̮n̮ọs] | | not found |
| 3 | [pọ́yn̮n̮ọs] | | not found |
| 4 | [pọ́yn̮ọs] | | not found |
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
| 1 | [púṅns] | 1: [pŭ́ṅnọs] | missing_chars:1 |
| 2 | [poi̯nz] | 7: [pọ́i̯nts] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 3 | [poi̯ñz] | 5: [pọ́yn̮s] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rḗgĕm] | ✓ |
| 1 | [rḗge] | [rḗgē] (step 1) | ✓ |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | | not found |
| 5 | [rẹ́i̯] | | not found |
| 6 | [rǫ́i̯] | | not found |
| 7 | [rúẹ̯] | | not found |
| 8 | [rwẹ́] | | not found |
| 9 | [rwę́] | | not found |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 2 | [rēgē] | 1: [rḗge] | stress |
| 3 | [rēgē̥] | 1: [rḗge] | stress, diacritic:1 |
| 4 | [rẹ̥i̯] | 5: [rẹ́i̯] | stress, diacritic:1 |
| 5 | [rẹi̯] | 5: [rẹ́i̯] | stress |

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
| 1 | [pek̮kā́tōs] | 1: [pẹkkā́tos] | diacritic:2 |
| 2 | [pekt̮ā́tōs] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1 |
| 3 | [pekt͜šā́tōs] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 4 | [pekt͜šā́t̥ōs] | 5: [pẹtt͜šā́dos] | diacritic:1, substituted_chars:2 |
| 5 | [pekt͜šā̃́t̥ōs] | 5: [pẹtt͜šā́dos] | diacritic:2, substituted_chars:2 |
| 6 | [pẹkt͜šẽ̥́t̥ōs] | 5: [pẹtt͜šā́dos] | substituted_chars:3 |
| 7 | [pẹkt͜šé̥t̥ōs] | 5: [pẹtt͜šā́dos] | substituted_chars:3 |
| 8 | [pẹkt͜šẽ̥́t̥ōs] | 5: [pẹtt͜šā́dos] | substituted_chars:3 |
| 9 | [pẹkt͜šé̥t̥ōs] | 5: [pẹtt͜šā́dos] | substituted_chars:3 |
| 10 | [pẹt͜šé̥t̥ōs] | 5: [pẹtt͜šā́dos] | substituted_chars:2, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kĭ́nĕrĕm] | ✗ parentheses |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | | not found |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | | not found |
| 5 | [tsẹ̃́ndre̥] | | not found |
| 6 | [tsã́ndre̥] | | not found |
| 7 | [sã́ndre̥] | | not found |
| 8 | [sã́ndrœ] | | not found |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kĭ́nrĕm] | 1: [kẹ́nęrę] | unrelated |
| 2 | [kẹ́nrĕm] | 1: [kẹ́nęrę] | substituted_chars:3 |
| 3 | [kẹ́n̮rĕm] | 1: [kẹ́nęrę] | unrelated |
| 4 | [kẹ́n̮r̥ĕm] | 1: [kẹ́nęrę] | unrelated |
| 5 | [kẹ́n̮r̥e̥m] | 1: [kẹ́nęrę] | unrelated |
| 6 | [kẹ́n̮r̥e̥] | 1: [kẹ́nęrę] | unrelated |
| 7 | [kẹ́n̮r̥] | 1: [kẹ́nęrę] | unrelated |
| 8 | [kẽ̥n̮r̥] | 10: [sã́dR] | unrelated |
| 9 | [kẽ̥n̮] | 10: [sã́dR] | unrelated |
| 10 | [kẽ̥] | 10: [sã́dR] | unrelated |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [mĕlĭṓrĕm] | ✗ parentheses |
| 1 | [melyṓre] | | not found |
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
| 1 | [mĕl̮ĭ̯ōr̮ĕm] | 1: [melyṓre] | stress, diacritic:2, substituted_chars:1, extra_chars:1 |
| 2 | [mĕl̮ẹ̯ōr̮ĕm] | 1: [melyṓre] | stress, diacritic:2, substituted_chars:1, extra_chars:1 |
| 3 | [mĕl̮ẹ̯õr̮ĕm] | 2: [mel̮ọ́re] | stress, diacritic:2, extra_chars:2 |
| 4 | [mĕl̮ęr̮ĕm] | 2: [mel̮ọ́re] | stress, diacritic:1, substituted_chars:1, extra_chars:1 |
| 5 | [mĕl̮ęr̮e] | 2: [mel̮ọ́re] | stress, diacritic:1, substituted_chars:1 |
| 6 | [mellor] | 1: [melyṓre] | stress, substituted_chars:1, missing_chars:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kắlĭdŭm] | ✓ |
| 1 | [kálĭdŭ(m)] | | not found |
| 2 | [kál(ĭ)dŭ] | | not found |
| 3 | [káłdŭ] | | not found |
| 4 | [k̮áłdŭ] | | not found |
| 5 | [t̮áłdŭ] | | not found |
| 6 | [t͜šáłdŭ] | | not found |
| 7 | [t͜šáłdọ] | | not found |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | | not found |
| 10 | [tšáłt] | | not found |
| 11 | [tšáu̯t] | | not found |
| 12 | [šáu̯t] | | not found |
| 13 | [šáu̯(t)] | | not found |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kălĭdŭ] | 2: [kál(ĭ)dŭ] | stress |
| 2 | [kălĭdō] | 2: [kál(ĭ)dŭ] | stress, quantity, substituted_chars:1 |
| 3 | [kălō̄] | 2: [kál(ĭ)dŭ] | stress, quantity, substituted_chars:1, missing_chars:2 |
| 4 | [kălō̥] | 2: [kál(ĭ)dŭ] | stress, quantity, substituted_chars:1, missing_chars:2 |
