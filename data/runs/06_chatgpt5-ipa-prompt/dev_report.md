# 06_chatgpt5-ipa-prompt — dev

Model `gpt-5`, prompt `v1-ipa`, last run 2026-12-01T18:30:09+00:00.

Change from `05_chatgpt5-ipa-conversion`: the prompt asks for IPA instead of Bourciez (prompt v1-ipa); answers converted to Bourciez

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 2/8 |
| final form correct | 5/8 |
| jury steps found, exact (recall) | 0.07 |
| model steps that are right, exact (precision) | 0.12 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.42 |
| weighted score: etymon / steps | 0.65 / 0.17 |

Errors (number of model steps with each tag): substituted_chars 34, diacritic 26, missing_chars 24, stress 18, extra_chars 9, wrong_date 4, unrelated 2

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 1/13 | 1/7 | – | ✓ | 0.00 | missing_chars, stress, substituted_chars |
| bonitate > bonté | ✗ | 1/15 | 1/5 | – | ✓ | 1.00 | diacritic, extra_chars, stress |
| pugnos > poinz | ✗ | 0/17 | 0/8 | – | ✗ | – | diacritic, substituted_chars, missing_chars |
| regem > rei | ✗ | 2/11 | 2/10 | 1.00 | ✓ | 0.50 | substituted_chars, stress, diacritic |
| peccatos > pechiez | ✗ | 0/24 | 0/11 | – | ✗ | – | missing_chars, substituted_chars, diacritic |
| cinerem > cendre | ✗ | 1/10 | 1/11 | – | ✓ | 1.00 | substituted_chars, diacritic, missing_chars |
| meliorem > meillor | ✗ | 1/12 | 1/4 | – | ✗ | 0.00 | diacritic, substituted_chars, wrong_date |
| calidum > chaut | ✓ | 1/16 | 1/10 | – | ✓ | 0.00 | substituted_chars, stress, missing_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantá̄re] ← [kanˈtaː.re] | ✓ |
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
| 13 | [šãtẹ́] | [šãtẹ́] ← [ʃɑ̃te] (step 7) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kantare] | 1: [kantáre] | stress |
| 2 | [kantar] | 1: [kantáre] | stress, missing_chars:1 |
| 3 | [t͜šantár] ← [t͡ʃantar] | 4: [t͜šantáre] | missing_chars:1 |
| 4 | [t͜šantẹ́r] ← [t͡ʃanter] | 4: [t͜šantáre] | substituted_chars:1, missing_chars:1 |
| 5 | [šantẹ́r] ← [ʃanter] | 11: [šãntẹ́r] | diacritic:1 |
| 6 | [šãtẹ́r] ← [ʃɑ̃ter] | 11: [šãntẹ́r] | missing_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bǫnitá̄te] ← [bɔ.nɪˈtaː.te] | ✗ diacritic:1 |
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
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] ← [bɔ̃te] (step 5) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bo.ni.ta.te] | 1: [bǫnĭtátę] | stress, diacritic:1, substituted_chars:1, extra_chars:3 |
| 2 | [bon.ta.te] | 1: [bǫnĭtátę] | stress, diacritic:2, substituted_chars:1, extra_chars:1 |
| 3 | [bon.te] | 11: [bọntę̄́] | stress, diacritic:2, extra_chars:1 |
| 4 | [bǫntẹ́] ← [bɔn.te] | 12: [bọntẹ̄́] | diacritic:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púgnōs] ← [ˈpʊɡnoːs] | ✗ substituted_chars:1 |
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
| 1 | [púgnos] ← [ˈpugnos] | 1: [pŭ́ṅnọs] | diacritic:1, substituted_chars:1 |
| 2 | [púyn̮os] ← [ˈpujɲos] | 2: [pŭ́yn̮n̮ọs] | diacritic:1, missing_chars:1 |
| 3 | [pọ́yn̮os] ← [ˈpojɲos] | 4: [pọ́yn̮ọs] | diacritic:1 |
| 4 | [pọ́yṅos] ← [ˈpojŋos] | 4: [pọ́yn̮ọs] | diacritic:2 |
| 5 | [pọ́yṅs] ← [pojŋs] | 5: [pọ́yn̮s] | diacritic:1 |
| 6 | [pọ́ỹs] ← [poj̃s] | 5: [pọ́yn̮s] | substituted_chars:1, missing_chars:1 |
| 7 | [pwẽs] | 14: [pwẹ̃́ns] | stress, substituted_chars:1, missing_chars:1 |
| 8 | [pwẽts] | 13: [pwẹ̃́nts] | stress, substituted_chars:1, missing_chars:1 |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rẹ́̄gęm] ← [ˈreː.ɡɛm] | ✗ diacritic:2 |
| 1 | [rḗge] | | not found |
| 2 | [rẹ́ge] | [rẹ́ge] ← [ˈre.ɡe] (step 2) | ✓ wrong_date |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | | not found |
| 5 | [rẹ́i̯] | | not found |
| 6 | [rǫ́i̯] | | not found |
| 7 | [rúẹ̯] | | not found |
| 8 | [rwẹ́] | | not found |
| 9 | [rwę́] | | not found |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | [Rwá] ← [ʁwa] (step 10) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [rẹ́̄ge] ← [ˈreː.ɡe] | 2: [rẹ́ge] |  |
| 3 | [rẹ́dže] ← [ˈre.dʒe] | 2: [rẹ́ge] | substituted_chars:1, extra_chars:1 |
| 4 | [rẹ́že] ← [ˈre.ʒe] | 2: [rẹ́ge] | substituted_chars:1 |
| 5 | [reyẹ́] ← [re.je] | 1: [rḗge] | stress, diacritic:1, substituted_chars:1 |
| 6 | [rei̯] | 5: [rẹ́i̯] | stress, diacritic:1 |
| 7 | [rọ́y] ← [roj] | 4: [rẹ́y] | substituted_chars:1 |
| 8 | [rwe] | 8: [rwẹ́] | stress, diacritic:1 |
| 9 | [rwa] | 8: [rwẹ́] | stress, substituted_chars:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pękká̄tōs] ← [pɛkˈkaːtoːs] | ✗ diacritic:1 |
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
| 1 | [pękká̄tum] ← [pɛkˈkaːtum] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:2 |
| 2 | [pękká̄to] ← [pɛkˈkaːto] | 1: [pẹkkā́tos] | diacritic:1, missing_chars:1 |
| 3 | [pękkáto] ← [pɛkˈkato] | 1: [pẹkkā́tos] | diacritic:1, missing_chars:1 |
| 4 | [pękkádo] ← [pɛkˈkado] | 2: [pẹkkā́dos] | diacritic:1, missing_chars:1 |
| 5 | [pękádo] ← [pɛkˈado] | 2: [pẹkkā́dos] | substituted_chars:1, missing_chars:2 |
| 6 | [pęt͜šádo] ← [pɛˈt͡ʃado] | 5: [pẹtt͜šā́dos] | substituted_chars:1, missing_chars:2 |
| 7 | [pęt͜šád] ← [pɛˈt͡ʃad] | 5: [pẹtt͜šā́dos] | substituted_chars:1, missing_chars:3 |
| 8 | [pęt͜šá] ← [pɛˈt͡ʃa] | 23: [pœšẹ́(z)] | unrelated |
| 9 | [pęt͜šẹ́] ← [pɛˈt͡ʃe] | 23: [pœšẹ́(z)] | unrelated |
| 10 | [pęt͜šyẹ́] ← [pɛˈt͡ʃje] | 20: [pe̥šyẹ́s] | substituted_chars:1, extra_chars:1, missing_chars:1 |
| 11 | [pet͜šyẹ́] ← [peˈt͡ʃje] | 20: [pe̥šyẹ́s] | substituted_chars:1, extra_chars:1, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kínęręm] ← [ˈkɪ.nɛ.rɛm] | ✗ diacritic:2 |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | | not found |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | | not found |
| 5 | [tsẹ̃́ndre̥] | | not found |
| 6 | [tsã́ndre̥] | | not found |
| 7 | [sã́ndre̥] | | not found |
| 8 | [sã́ndrœ] | | not found |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | [sã́dR] ← [sɑ̃dʁ] (step 11) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kínere] ← [ˈki.ne.re] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 2 | [t͜sínere] ← [ˈt͡si.ne.re] | 2: [t͜sẹ́ndrę] | diacritic:1, substituted_chars:2 |
| 3 | [t͜sẹ́nere] ← [ˈt͡se.ne.re] | 2: [t͜sẹ́ndrę] | diacritic:1, substituted_chars:1 |
| 4 | [sẹ́nere] ← [ˈse.ne.re] | 1: [kẹ́nęrę] | diacritic:2, substituted_chars:1 |
| 5 | [sẹ́nre] ← [ˈsen.re] | 1: [kẹ́nęrę] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 6 | [sę́nre] ← [ˈsɛn.re] | 7: [sã́ndre̥] | diacritic:1, substituted_chars:1, missing_chars:1 |
| 7 | [sę́ndre] ← [ˈsɛn.dre] | 7: [sã́ndre̥] | diacritic:1, substituted_chars:1 |
| 8 | [sę̃́dre̥] ← [ˈsɛ̃drə] | 7: [sã́ndre̥] | stress, substituted_chars:1, missing_chars:1 |
| 9 | [sã́dre̥] ← [sãdrə] | 7: [sã́ndre̥] | missing_chars:1 |
| 10 | [sã́dRe̥] ← [sɑ̃dʁə] | 10: [sã́dR] | extra_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [meliọ́rem] ← [me.liˈo.rem] | ✗ diacritic:1 |
| 1 | [melyṓre] | | not found |
| 2 | [meyl̮yọ́re] / [mel̮ọ́re] | [mel̮ọ́re] ← [meʎˈo.re] (step 3) | ✓ wrong_date |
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
| 1 | [meliọ́re] ← [me.liˈo.re] | 1: [melyṓre] | diacritic:1, substituted_chars:1 |
| 2 | [melyọ́re] ← [me.ljˈo.re] | 1: [melyṓre] | diacritic:1 |
| 4 | [mel̮ọ́r] ← [meʎˈor] | 2: [mel̮ọ́re] | missing_chars:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [kálidum] ← [ˈkalidʊm] | ✓ |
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
| 16 | [šọ́] | [šọ́] ← [ʃo] (step 10) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kalidu] | 2: [kál(ĭ)dŭ] | stress |
| 2 | [t͜šalidú] ← [t͡ʃalidu] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1, extra_chars:1 |
| 3 | [t͜šaldú] ← [t͡ʃaldu] | 6: [t͜šáłdŭ] | stress, substituted_chars:1 |
| 4 | [šaldú] ← [ʃaldu] | 2: [kál(ĭ)dŭ] | stress, substituted_chars:1, missing_chars:1 |
| 5 | [šawdú] ← [ʃawdu] | 3: [káłdŭ] | stress, substituted_chars:2 |
| 6 | [šáwd] ← [ʃawd] | 9: [tšáłd] | substituted_chars:1, missing_chars:1 |
| 7 | [šáwt] ← [ʃawt] | 12: [šáu̯t] | substituted_chars:1 |
| 8 | [šǫ́t] ← [ʃɔt] | 12: [šáu̯t] | stress, substituted_chars:1, missing_chars:1 |
| 9 | [šọ́t] ← [ʃot] | 16: [šọ́] | extra_chars:1 |
