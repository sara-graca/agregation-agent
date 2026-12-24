# LLM Agents for French Historical Phonetics

From a Latin word to modern French: every sound change, with its date, in Bourciez notation, as in the
*agrégation de lettres modernes*.

## Run the interface

The first start needs an internet connection. No API key and no model are needed.

### On Windows or Linux, with Pixi

1. Install [Pixi](https://pixi.sh), then close the terminal and open a new one.
   - Windows (PowerShell): `powershell -ExecutionPolicy Bypass -c "irm -useb https://pixi.sh/install.ps1 | iex"`
   - Linux: `curl -fsSL https://pixi.sh/install.sh | sh`
2. In the project folder (the one with `pixi.toml`), run:

       pixi run gui

   The first time, this also installs Python and the libraries.
3. Open <http://127.0.0.1:7860>. To stop, press Ctrl+C in the terminal.

### On any system, with Docker (use this one on a Mac)

    docker build --platform linux/amd64 -t agregation-agent .
    docker run --platform linux/amd64 -p 7860:7860 agregation-agent

Then open <http://localhost:7860>. If you have a `.env` file, add `--env-file .env` after `docker run`.

## What is in the interface

- **Derive a word**: choose an exam word or type your own, and get its sound changes. A checkbox compares them
  with the jury's answer. The rules work for any Latin word in the dictionary. The Qwen systems show their saved answers.
- **Results**: the scores of the systems on the development and test words.
- **Traces**: one line per model call of a saved run. Click a line to see the thinking, the call and its result.

## Run a Qwen model live (optional)

Copy `.env.example` to `.env`, fill in one line, and restart the interface.

- `GROQ_API_KEY`: for Qwen 27B, a key from <https://console.groq.com>.
- `KAGGLE_BASE_URL`: for Qwen3-8B and Qwen3-14B, the address of an Ollama server, with `/v1` at the end.
  For [Ollama](https://ollama.com) on your own computer, run `ollama pull qwen3:8b` and use `http://localhost:11434/v1`.
  From Docker, use `http://host.docker.internal:11434/v1` instead.

The page then offers **Run it now** when you choose that model.

## Other commands

    pixi run python -m src.rule_engine cantare                              # the rules, in the terminal
    pixi run python -m src.run configs/qwen8b_agent-period-apply.json       # run and evaluate a system
    pixi run python -m src.mcp_server                                       # the tools as an MCP server

## Code

- `src/app.py` and `src/gui/`: the interface
- `src/agent.py`: the ReAct agents (Agents 1 to 6; their results are in `runs/react/loop1` to `loop6`)
- `src/agent_steps.py`: the workflow by century
- `src/rule_engine.py` and `src/tools/`: the rules and the tools
- `src/evaluation.py`, `src/change_metric.py`: the scores
- `configs/`, `data/`, `runs/`: the settings, the dataset and the saved results

The font Charis (in `src/gui/fonts/`) is by SIL Global, under the SIL Open Font License.
