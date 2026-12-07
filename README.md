# AUDIOGRAM APP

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

