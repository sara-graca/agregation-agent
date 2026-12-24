"""Web interface of the project.

    pixi run gui        then open http://127.0.0.1:7860

Derive a word   the main tab: a Latin word and its French form give the dated sound changes, next to
                the jury's answer when the word comes from a past exam. The rules need no model. The
                Qwen systems show their saved answers, or run live when .env has their server or key.
Results         the scores of the systems on the exam words.
Traces          what a system did on one word in a saved run, one line per model call.

The page is built here; src/gui/ has the data, the HTML pieces and the style.
"""

import base64
import queue
import threading
import time
from pathlib import Path

import gradio as gr

from .client import HTTPError
from .gui import data, html

HERE = Path(__file__).resolve().parent / "gui"
SAVED, LIVE = "Saved answer", "Run it now"


# ---------- derive a word ----------

def system_info(system: str) -> tuple:
    """The description of a system, and the choice of a live run when this machine can do one."""
    live = system != "rules" and not data.missing_setting(system)
    text = f"<p class='dim'>{html.esc(data.SYSTEMS[system]['about'])}</p>"
    if system != "rules" and not live:
        text += ("<p class='dim'>You see its saved answers.</p>"
                 f"<details class='dim'><summary>How to run it live</summary>{setup_steps(system)}</details>")
    return text, gr.update(visible=live, value=SAVED)


def setup_steps(system: str) -> str:
    """How to give this machine access to a model."""
    if data.SYSTEMS[system]["needs"] == "GROQ_API_KEY":
        line = ("Create a key on <a href='https://console.groq.com/keys' target='_blank'>console.groq.com</a> and put it in "
                "<code>.env</code>: <code>GROQ_API_KEY=your key</code>")
        first = ""
    else:
        config = data.config_of(system)
        model = html.esc(config.get("model") or data.PROVIDERS[config["provider"]]["model"])
        first = (f"<li>Start a server that has the model. On your computer, install <a href='https://ollama.com' target='_blank'>Ollama</a> "
                 f"and run <code>ollama pull {model}</code>. Or start the Kaggle notebook.</li>")
        line = ("Put its address in <code>.env</code>: <code>KAGGLE_BASE_URL=http://localhost:11434/v1</code> for Ollama, or the "
                "address of the Kaggle tunnel followed by <code>/v1</code>. That address changes each time the notebook restarts.")
    return (f"<div class='setup'><ol>{first}<li>{line}</li><li>Stop this interface with Ctrl+C and start it again with "
            "<code>pixi run gui</code>.</li></ol>The file <code>.env</code> is in the project folder. If it does not exist, copy "
            "<code>.env.example</code> and name the copy <code>.env</code>.</div>")


def live_error(system: str, error: Exception) -> str:
    """A failed live run, in plain words, with what to do."""
    label, code = html.esc(data.SYSTEMS[system]["label"]), getattr(error, "code", None)
    detail = f"<details class='dim'><summary>Technical detail</summary>{html.esc(type(error).__name__)}: {html.esc(str(error)[:400])}</details>"
    if code == 429:
        return html.message(f"{label} has reached the limit of its key. Wait a minute and try again.", "error") + detail
    if isinstance(error, (ValueError, KeyError)):  # the server answered, but not with a derivation
        return html.message(f"{label} did not give a readable answer. Try again, because its answers change each time.", "error") + detail
    if isinstance(error, HTTPError) and code == 400:
        return html.message(f"{label} did not follow the answer format. Try again, because its answers change each time.", "error") + detail
    why = ("its key was refused" if code in (401, 403) else "its server is offline or does not have the model")
    return (html.message(f"<b>{label} is not available: {why}.</b><br>The rules and the saved answers still work without it. "
                         "To make it work:", "error") + setup_steps(system) + detail)


def derive(text: str, system: str, mode: str, compare: bool):
    """Yields the HTML of the answer; a live run also shows each turn while it works."""
    etymon, french = data.parse_question(text)
    if not etymon:
        yield html.message("Write a Latin word and its French form, for example <i>cantare &gt; chanter</i>.")
        return
    gold = data.find_gold(etymon, french)
    label = html.esc(data.SYSTEMS[system]["label"])
    if system != "rules" and (mode != LIVE or data.missing_setting(system)):
        folder = data.system_folder(system)
        pred, rec = data.saved_answer(folder, gold["id"]) if gold and gold["id"] in data.saved_words(folder) else (None, None)
        if not pred:
            words = ", ".join(html.esc(data.gold()[i]["etymon"]) for i in data.saved_words(folder))
            yield html.message(f"{label} has no saved answer for <i>{html.esc(etymon)}</i>. It has one for {words}. "
                               "For any other word, choose the rules, or run the model live:") + setup_steps(system)
            return
        yield (html.derivation(pred, etymon, french or gold["text_form"], gold, compare, label.split(" (")[0])
               + _saved_note(folder, gold["id"]) + _how(rec))
        return
    if system != "rules" and not french:
        yield html.message("The models also need the French form, for example <i>cantare &gt; chanter</i>.")
        return
    if system == "rules":
        try:
            rec = data.solve_live(system, etymon, french or etymon)
        except Exception as ex:
            rec = {"trace": [{"error": f"{type(ex).__name__}: {ex}"}]}
    else:
        rec = None
        for rec, progress in _run_live(system, etymon, french):
            if progress:
                yield progress
        if rec.get("exception"):
            yield live_error(system, rec["exception"])
            return
    if not rec.get("prediction"):
        errors = [t["error"] for t in rec.get("trace") or [] if t.get("error")]
        why = rec.get("error") or (errors[0] if errors else "the model did not submit an answer")
        if "knows no analysis" in why:
            why = "the Latin dictionary does not know this word. Check its spelling"
        yield html.message(f"No derivation for <i>{html.esc(etymon)}</i>: {html.esc(why)}.", "error") + (
            _how(rec) if system != "rules" and rec.get("trace") else "")
        return
    yield (html.derivation(rec["prediction"], etymon, french or (gold or {}).get("text_form", ""), gold, compare,
                           "the rules" if system == "rules" else label.split(" (")[0])
           + (_how(rec) if system != "rules" else ""))


def _saved_note(folder: Path, word: str) -> str:
    right, runs = data.times_right(folder, word)
    if runs == 1:
        return "<p class='dim'>Answer saved during our experiments, from the only run.</p>"
    return (f"<p class='dim'>Answer saved during our experiments, from run 1 of {runs}. A model answers differently each time: "
            f"the final form of this word was right in {right} of the {runs} runs.</p>")


def _how(rec: dict) -> str:
    return (f"<details class='how'><summary>How the model worked</summary>{html.trace_summary(rec)}{html.trace(rec)}</details>"
            if rec else "")


def _run_live(system: str, etymon: str, french: str):
    """Runs the system in a thread. Yields (None, html of the progress), then (record, None)."""
    turns, stopped, done, start = queue.Queue(), threading.Event(), {}, time.time()

    def progress(trace):
        if stopped.is_set():
            raise InterruptedError("stopped")
        turns.put(trace)

    def work():
        try:
            data.check_server(system)
            done.update(data.solve_live(system, etymon, french, progress))
        except Exception as ex:  # server, key, network, invalid answer: see live_error
            done["exception"] = ex

    thread, trace = threading.Thread(target=work, daemon=True), []
    thread.start()
    try:
        while thread.is_alive():
            while not turns.empty():
                trace = turns.get()
            minutes, seconds = divmod(int(time.time() - start), 60)
            yield None, (html.message(f"{html.esc(data.SYSTEMS[system]['label'])} is working on <i>{html.esc(etymon)}</i>. "
                                      f"{minutes} min {seconds:02d} s, {len(trace)} turns finished.")
                         + (html.trace({"model": "", "trace": trace}) if trace else ""))
            thread.join(2)
    finally:
        stopped.set()  # Stop was pressed: the run ends after the current model call
    yield {"trace": trace, **done}, None


# ---------- traces and results ----------

def word_choices(folder: Path) -> list:
    return [(f"{data.question(data.gold()[i])} ({data.gold()[i]['year']})", i) for i in data.saved_words(folder)]


def choose_system(label: str, word: str) -> tuple:
    choices = word_choices(data.run_folders()[label])
    word = word if word in [i for _, i in choices] else choices[0][1]
    return gr.update(choices=choices, value=word), choose_word(label, word)


def choose_word(label: str, word: str):
    runs = data.run_numbers(data.run_folders()[label], data.gold()[word]["split"])
    return gr.update(choices=runs, value=runs[0], visible=len(runs) > 1)


def show_trace(label: str, word: str, run: int) -> str:
    gold = data.gold().get(word)
    folder = data.run_folders().get(label)
    if not gold or not folder or int(run or 1) not in data.run_numbers(folder, gold["split"]):
        return ""
    pred, rec = data.saved_answer(folder, word, int(run or 1))
    answer = (html.headline(pred, gold["etymon"], gold["text_form"]) if pred
              else html.message(f"No answer: {html.esc((rec or {}).get('error') or 'nothing saved')}", "error"))
    return answer + (html.trace_summary(rec) + html.trace(rec) if rec else "")


def show_scores(split: str, every: bool) -> str:
    return html.results([r for r in data.scores(split) if every or r["label"] in data.MAIN])


# ---------- page ----------

def css() -> str:
    font = base64.b64encode((HERE / "fonts/Charis-Regular.woff2").read_bytes()).decode()
    return (f"@font-face {{ font-family: Charis; src: url(data:font/woff2;base64,{font}) format('woff2'); }}\n"
            + (HERE / "style.css").read_text(encoding="utf-8"))


SANS = ["Segoe UI", "Helvetica Neue", "Arial", "sans-serif"]
THEME = gr.themes.Base(primary_hue="red", neutral_hue="zinc", radius_size=gr.themes.sizes.radius_sm,
                       font=[gr.themes.Font(f) for f in SANS], font_mono=[gr.themes.Font(f) for f in ("Consolas", "monospace")])


def build() -> gr.Blocks:
    folders = data.run_folders()
    first_run = next((label for label in folders if label.startswith("Qwen3-8B, Agent 5")), next(iter(folders)))
    words = word_choices(folders[first_run])
    questions = [data.question(g) for g in data.gold().values()]

    with gr.Blocks(title="From Latin to French, sound by sound", analytics_enabled=False) as page:
        gr.HTML("<header><h1>From Latin to French, sound by sound</h1>"
                "<p>Dated sound changes in Bourciez notation, as in the <i>agrégation</i></p></header>")
        with gr.Tabs():
            with gr.Tab("Derive a word"):
                with gr.Row(elem_classes="ask"):
                    text = gr.Dropdown(questions, value=questions[0], allow_custom_value=True, scale=4, elem_id="question",
                                       label="Choose an exam word, or type your own")
                    system = gr.Dropdown([(s["label"], k) for k, s in data.SYSTEMS.items()], value="rules", label="System",
                                         scale=4, elem_id="system")
                    go = gr.Button("Derive", variant="primary", scale=1, min_width=110, elem_id="derive")
                    stop = gr.Button("Stop", scale=1, min_width=80, visible=False, elem_id="stop")
                about = gr.HTML(system_info("rules")[0])
                mode = gr.Radio([SAVED, LIVE], value=SAVED, show_label=False, container=False, visible=False, elem_id="mode")
                compare = gr.Checkbox(False, label="Compare with the jury's answer, step by step", container=False, elem_id="compare")
                answer = gr.HTML(elem_id="answer")

                ask = [text, system, mode, compare]
                # a live run is long: only the button starts it
                refresh = lambda t, s, m, c: gr.skip() if m == LIVE else list(derive(t, s, m, c))[-1]
                go.click(lambda s, m: gr.update(visible=s != "rules" and m == LIVE), [system, mode], stop, show_progress="hidden")
                run = go.click(derive, ask, answer, show_progress="hidden")
                run.then(lambda: gr.update(visible=False), None, stop, show_progress="hidden")
                stop.click(lambda: (html.message("Stopped."), gr.update(visible=False)), None, [answer, stop], cancels=[run])
                text.input(refresh, ask, answer, show_progress="hidden")
                system.input(system_info, system, [about, mode], show_progress="hidden").then(refresh, ask, answer, show_progress="hidden")
                compare.input(refresh, ask, answer, show_progress="hidden")
                page.load(refresh, ask, answer, show_progress="hidden")

            with gr.Tab("Results"):
                with gr.Row(elem_classes="ask"):
                    split = gr.Radio([("8 development words", "dev"), ("3 test words", "test")], value="dev", show_label=False,
                                     container=False, elem_id="split")
                    every = gr.Checkbox(False, label="Show every version", container=False, elem_id="every")
                scores = gr.HTML(show_scores("dev", False), elem_id="scores")
                gr.HTML("<p class='dim'>Averages over the runs. The names are those of the report.</p>")
                gr.on([split.change, every.change], show_scores, [split, every], scores, show_progress="hidden")

            with gr.Tab("Traces"):
                with gr.Row(elem_classes="ask"):
                    t_system = gr.Dropdown(list(folders), value=first_run, label="System", scale=3, elem_id="trace-system")
                    t_word = gr.Dropdown(words, value=words[0][1], label="Word", scale=2, elem_id="trace-word")
                    t_run = gr.Dropdown(data.run_numbers(folders[first_run], data.gold()[words[0][1]]["split"]), value=1,
                                        label="Run", scale=1, min_width=80, elem_id="trace-run")
                shown = gr.HTML(show_trace(first_run, words[0][1], 1), elem_id="trace")
                picked = [t_system, t_word, t_run]
                t_system.input(choose_system, [t_system, t_word], [t_word, t_run]).then(show_trace, picked, shown)
                t_word.input(choose_word, [t_system, t_word], t_run).then(show_trace, picked, shown)
                t_run.input(show_trace, picked, shown)
        page.load(js="() => document.body.classList.remove('dark')")  # the page is designed for a light background
    return page


if __name__ == "__main__":
    build().launch(theme=THEME, css=css())
