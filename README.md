# AUDIOGRAM APP

[![checks](https://github.com/fedeceri85/audiogram_app/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/fedeceri85/audiogram_app/actions/workflows/checks.yml)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

A simple audiogram simulator.

## How to run

### With uv (development)

From the project folder:

```
uv run audiogram-app
```

### With plain Python

Copy the project folder, then from inside it:

```
python -m venv venv
venv\Scripts\activate
pip install PyQt6 pyqtgraph numpy sounddevice
python main.py
```

On macOS/Linux, activate with `source venv/bin/activate` instead.

