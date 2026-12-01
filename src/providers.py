"""Settings for each API provider; pick one with `run.py --provider <name>`."""

PROVIDERS = {
    "groq": {
        "name": "qwen",  # output folder: data/baselines/<name>/
        "api_key_env": "GROQ_API_KEY",
        "base_url": "https://api.groq.com/openai/v1",
        "model": "qwen/qwen3.8-27b",
        "stream": False,  # Groq doesn't allow streaming with json_schema
        "sleep": 60,      # free plan: 1,000 output tokens/min, one answer is ~2,300
        "extra": {
            "reasoning_effort": "medium",   # without it Qwen doesn't think on Groq
            "reasoning_format": "parsed",   # thinking in its own field, not in the JSON
            # reserved up front against the per-minute output quota; keep it modest
            "max_completion_tokens": 4000,
        },
    },
    "openai": {
        "name": "chatgpt5",
        "api_key_env": "OPENAI_API_KEY",
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-5",  # check the exact id available on the account
        "stream": True,
        "sleep": 1,
        "extra": {},
    },
    "azure": {  # GPT-5 deployed on the user's Azure AI Foundry resource
        "name": "chatgpt5",
        "api_key_env": "AZURE_OPENAI_API_KEY",
        "base_url": "https://manuelapacheco-de-andrade-5515-r.services.ai.azure.com/openai/v1",
        "model": "gpt-5",  # Azure deployment name
        "stream": True,
        "sleep": 1,
        "extra": {},
    },
}
