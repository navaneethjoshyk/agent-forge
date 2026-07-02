# app-forge

A CLI that uses Claude to **generate small AI-powered web apps**.

Give it a one-line app idea and `app-forge` calls Claude to design a minimal
FastAPI backend + single-page HTML frontend, where the backend's one endpoint
itself calls Claude to do the actual work. It's AI generating an AI app.

```
$ app-forge new "an app that turns a list of bullet points into a haiku"

Generating app with Claude...
Wrote ./generated_apps/bullet-to-haiku/
  main.py
  static/index.html
  requirements.txt
  README.md

$ cd generated_apps/bullet-to-haiku
$ pip install -r requirements.txt
$ export ANTHROPIC_API_KEY=sk-...
$ uvicorn main:app --reload
# open http://localhost:8000
```

## How it works

1. `app_forge/generator.py` sends your one-line idea to Claude with a
   meta-prompt asking for a structured JSON spec: app name, a short task
   prompt template (with a `{input}` placeholder) describing exactly what the
   backend should ask Claude to do per request, an input field label, and an
   output field label for the UI.
2. `app_forge/render.py` renders that spec into a two-file app: `main.py` (a
   FastAPI app with one `POST /generate` endpoint that fills the task prompt
   template and calls Claude) and `static/index.html` (a single page with an
   input box, a submit button, and a result area, no build step, no
   framework).
3. The result is written to `generated_apps/<slug>/`, ready to run.

## Install

```
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-...
```

## Usage

```
python -m app_forge new "<one-line app idea>" [--output DIR] [--model claude-sonnet-5]
```

## Project layout

```
app_forge/
  cli.py          # argparse entry point
  generator.py    # calls Claude to produce an AppSpec
  render.py       # renders AppSpec -> main.py + static/index.html
  spec.py         # AppSpec dataclass + JSON parsing
tests/
  test_render.py  # renders a hand-built spec with no API calls
```

## Why this exists

Most "one AI feature" web apps share the same skeleton: an input box, a call
to an LLM with a task-specific prompt, and a result area. app-forge drafts
that skeleton and the task prompt itself from a one-line idea, so the only
manual work left is refining the prompt and the UI.
