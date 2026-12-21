# LLM-as-a-judge on the steps (test)

Judge: Claude Opus 5.5, with the same method as on dev (see `judge_dev.md`), on the 3 test words.
All verdicts, step by step: `judge_test.csv`.

| config | runs | words | steps with a change | 1. change in the jury's steps | 2. and conditions met | 3. and applied right (= fully right) | fully right steps per word |
|---|---|---|---|---|---|---|---|
| qwen8b_ipa-conversion (baseline) | 3 | 9 | 29 | 15 (52%) | 15 (52%) | **15 (52%)** | 1.7 |
| gpt5-v4 (baseline) | 3 | 9 | 86 | 69 (80%) | 65 (76%) | **63 (73%)** | 7.0 |
| rules (heuristic) | 1 | 3 | 46 | 38 (83%) | 38 (83%) | **38 (83%)** | 12.7 |
| qwen8b_agent-period-apply (Loop 5) | 3 | 9 | 29 | 23 (79%) | 23 (79%) | **23 (79%)** | 2.6 |
| gpt5_agent-period-apply (Loop 5) | 1 | 3 | 46 | 42 (91%) | 42 (91%) | **42 (91%)** | 14.0 |

The heuristic and the Qwen3-8B baseline were not judged on dev.
