# Implementation Evidence Assistant

A local Streamlit app for collecting and reviewing evidence from implementation work.

> **Project status:** Early development. The current app is a starter interface; evidence workflows are still being built.

## Contents

- [Implementation Evidence Assistant](#implementation-evidence-assistant)
  - [Contents](#contents)
  - [Run the app](#run-the-app)
    - [You’ll need](#youll-need)
    - [Start](#start)
  - [Project structure](#project-structure)
  - [For contributors](#for-contributors)
  - [Quality checks](#quality-checks)
  - [Continuous integration](#continuous-integration)

## Run the app

### You’ll need

- [Python 3.14](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

### Start

Copy `.env.example` to `.env` and set `OPENAI_API_KEY` to your API key. The app reads `.env` at startup; variables already set in the shell take precedence. `OPENAI_MODEL`, `OPENAI_BASE_URL`, and `OPENAI_MAX_OUTPUT_TOKENS` are optional. Input, cached-input, and output prices are configured in USD per million tokens for the selected model; update them if you change models or use a provider with different rates. Then, from the project directory, run:

```bash
uv sync
uv run streamlit run app.py
```

Streamlit prints a local URL in the terminal. Open it in your browser to use the app. Stop the server with `Ctrl+C`.

While the server is running, Streamlit watches for saved file changes and reruns the app automatically. For more detailed diagnostic logs, start it with:

```bash
uv run streamlit run app.py --logger.level=debug
```

Chat messages render Markdown through Streamlit, with raw HTML disabled. Each successful Responses API call is appended to `logs/responses-YYYY-MM-DD.jsonl` as one JSON object per line, using the machine's local date. Each record includes a local cost estimate using the response's token usage and configured rates. It includes cached input when the provider reports it, but excludes other fees or pricing adjustments. The `logs/` folder is created automatically, and its generated log files are ignored by Git; see [logs/README.md](logs/README.md) for details.

## Project structure

`app.py` stays at the repository root as Streamlit's entry point. The Streamlit chat flow lives in `implementation_evidence_assistant/ui/chat.py`, with reusable message rendering in `ui/components.py`. OpenAI Responses API request handling lives in `implementation_evidence_assistant/llm/`; tools and evaluations will be implemented in their own modules as those workflows are added.

```text
app.py
implementation_evidence_assistant/
├── ui/        # Streamlit page flow and reusable components
├── llm/       # Responses API client and request handling
├── tools/     # Tool definitions, validation, and dispatch
├── evals/     # Evaluation cases and runners
└── logging/   # Application and model interaction logs
logs/          # Local JSON Lines log of API responses
```

The UI, model client, settings, and response logging are implemented as separate modules. Corpus ingestion, retrieval, tools, and evaluations are planned package areas that will be added as those workflows are built.

## For contributors

1. Install dependencies with `uv sync`.
2. Install the repository’s commit checks:

   ```bash
   uv run pre-commit install
   ```

3. Make your changes and run the [quality checks](#quality-checks) before opening a pull request.

The pre-commit hooks catch common file issues, run Ruff to lint and format Python, and run strict mypy type checking before each commit. Ruff may automatically fix lint and formatting issues; review its changes before committing.

## Quality checks

Run all checks manually at any time:

```bash
uv run pre-commit run --all-files
```

Or run the Python checks individually:

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy .
```

Ruff flags style problems and common mistakes, the format check keeps code consistent, and mypy catches type errors. These checks make changes easier to review and help prevent avoidable regressions.

## Continuous integration

GitHub Actions runs the same core Python checks on every push and pull request. It installs Python 3.14 and dependencies from the committed `uv.lock`, then runs Ruff linting, a non-modifying format check, and mypy.

This gives every proposed change a consistent review signal even when a contributor has not installed the local pre-commit hooks. The workflow validates code only: it does not publish a package or deploy the app. The app is launched locally by each user.
