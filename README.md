# Calculator coding agent

A Boot.dev learning project in Python. The agent can inspect a small calculator app, ask for a file change, run the app or its tests, and send tool results back to an OpenRouter model. It stops after 20 model turns. This project is intended for practice with the included calculator only.

## Setup

Use Ubuntu or WSL 2 with uv, Python 3.13 for the agent, and a system Python 3.10+ and Bubblewrap at /usr/bin for the calculator runner. The runner needs working unprivileged user namespaces. It fails closed if Bubblewrap is unavailable.

1. Run `uv sync --frozen` at the repository root.
2. Create a local `.env` file with `OPENROUTER_API_KEY=your_key_here`. Keep it out of Git.
3. Try the examples below. The configured model uses a free OpenRouter route. Availability and rate limits vary.

## Try it

    uv run main.py "How does the calculator render results to the console?"
    uv run main.py "Run tests.py" --verbose
    uv run calculator/main.py "3 + 7 * 2"
    uv run calculator/tests.py

Separate numbers and operators with spaces. The calculator returns JSON. It supports addition, subtraction, multiplication and division. The last two commands run locally without a key.

## What runs where

- main.py manages the conversation, token counts and turn limit. prompts.py describes the task.
- call_function.py maps four tool names to functions. The caller supplies the calculator directory, never the model.
- functions/ contains the schemas and operations. Reads are capped at 10,000 characters. Writes are limited to three demo paths. Python executes with a 30-second timeout, an isolated network namespace and a read-only mount of the calculator.
- The model sees prompts and tool results, including the contents of files it requests. Keep secrets and personal data out of calculator/. Use a disposable checkout, inspect changes before running edited files yourself, and do not rely on this demo to handle hostile code. Direct calculator commands run outside the isolated runner.
