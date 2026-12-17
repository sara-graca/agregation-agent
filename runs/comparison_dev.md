# All configs on dev (average over runs, min–max in brackets)

| config | runs | Latin form correct | final form correct | jury steps found | model steps right | order | dates |
|---|---|---|---|---|---|---|---|
| baselines/gpt5 | 1 | 2.0/8 | 0.0/8 | 0.01 | 0.03 | 1.00 | 0.00 |
| baselines/qwen27b | 3 | 0.3/8 (0–1) | 0.0/8 (0–0) | 0.00 (0.00–0.00) | 0.00 (0.00–0.00) | – | – |
| baselines/qwen8b | 3 | 0.0/8 (0–0) | 0.0/8 (0–0) | 0.00 (0.00–0.00) | 0.00 (0.00–0.00) | – | – |
| simple_model/gpt5_ipa-conversion | 1 | 2.0/8 | 0.0/8 | 0.01 | 0.03 | 1.00 | 0.00 |
| simple_model/qwen27b_ipa-conversion | 3 | 1.3/8 (1–2) | 3.7/8 (2–6) | 0.04 (0.02–0.07) | 0.07 (0.04–0.12) | 1.00 | 0.44 (0.33–0.67) |
| simple_model/qwen27b_modern-form | 3 | 0.7/8 (0–1) | 2.0/8 (2–2) | 0.03 (0.03–0.04) | 0.04 (0.03–0.06) | 1.00 (1.00–1.00) | 0.25 (0.00–0.75) |
| simple_model/qwen27b_notation-guide | 3 | 1.0/8 (0–2) | 0.0/8 (0–0) | 0.00 (0.00–0.00) | 0.00 (0.00–0.00) | – | – |
| simple_model/qwen27b_prompt-english | 3 | 1.7/8 (1–3) | 3.0/8 (2–4) | 0.03 (0.02–0.04) | 0.06 (0.03–0.08) | – | 0.33 (0.25–0.50) |
| simple_model/qwen8b_ipa-conversion | 3 | 0.3/8 (0–1) | 0.7/8 (0–2) | 0.01 (0.00–0.02) | 0.03 (0.00–0.09) | – | 0.50 |
| agent/gpt5_agent-rules | 1 | 1.0/1 | 1.0/1 | 0.77 | 0.83 | 1.00 | 0.90 |
| agent/qwen8b_agent-latin | 3 | 4.7/8 (4–5) | 0.7/8 (0–1) | 0.01 (0.00–0.02) | 0.04 (0.00–0.08) | – | 0.50 (0.00–1.00) |
| agent/qwen8b_agent-latin-rules | 3 | 3.7/8 (3–4) | 0.0/8 (0–0) | 0.00 (0.00–0.00) | 0.00 (0.00–0.00) | – | 0.00 |
| agent/qwen8b_agent-period-ex | 1 | 5.0/8 | 1.0/8 | 0.02 | 0.10 | – | 0.50 |
| agent/qwen8b_workflow-centuries | 1 | 2.0/8 | 0.0/8 | 0.01 | 0.02 | – | 1.00 |
