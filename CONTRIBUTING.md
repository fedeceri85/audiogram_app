# Contributing

This guide is for everyone working on the app.

## One-time setup

1. Install [git](https://git-scm.com/downloads), [uv](https://docs.astral.sh/uv/getting-started/installation/) and [VS Code](https://code.visualstudio.com/).
2. In VS Code, install the **Python** and **Ruff** extensions.
3. Get the code and install the dependencies:
   ```
   git clone https://github.com/fedeceri85/audiogram_app.git
   cd audiogram_app
   uv sync
   ```
4. Check that the app starts:
   ```
   uv run audiogram-app
   ```

## Workflow

Never work directly on `main`.

1. **Get the latest version**
   ```
   git switch main
   git pull
   ```
2. **Make a branch** with a short name describing the change
   ```
   git switch -c name_of_the_branch
   ```
3. **Make your change** and try it with `uv run audiogram-app`.
4. **Tidy the code** with ruff (VS Code also does this when you save)
   ```
   uv run ruff format
   uv run ruff check --fix
   ```
5. **Commit**: 
   ```
   git add -A
   git commit -m "Descrive the changes"
   ```
6. **Push** your branch to GitHub
   ```
   git push -u origin name_of_the_branch
   ```
7. **Open a pull request (PR)** on GitHub

## Where things are

| File | What it contains |
|---|---|
| `src/audiogram_app/app.py` | Settings (at the top), audio engine, app logic |
| `src/audiogram_app/ui.py` | Window layout only (widgets, no logic) |
| `main.py` | Starts the app without uv (`python main.py`) |
| `TODO.md` | Next steps and open questions |

## Code rules

- **Keep it simple.** Small, readable steps.
- **All settings are UPPER_CASE constants at the top of the file** (frequencies, levels, timings, calibrations...). Never put numbers like these inside functions.
- **Layout goes in `ui.py`, logic goes in `app.py`.**
- If something is unclear or an assumption is needed, ask in the PR or open an issue.

## Using an AI assistant (Claude or others)

AI tools are welcome, with a few rules:


- Ask for **small changes**, one at a time, and read what it wrote before committing.
- Run the app and check that the change actually works. The AI can be confidently wrong.
- You are responsible for what you commit, not the AI. If you can't explain a change in the PR, don't submit it yet.

## Safety and privacy

- **Keep the volume low** when trying sounds on headphones. The calibration is approximate.
- The repository is **public**: never commit names, results or any data from people who took the test.
