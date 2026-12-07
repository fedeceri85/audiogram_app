"""Launch the app without installing the package: `python main.py`.

Needs a Python with the dependencies installed
(PyQt6, pyqtgraph, numpy, sounddevice).
"""

import sys
from pathlib import Path

# Make src/audiogram_app importable (what the uv/pip install does via a .pth file).
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from audiogram_app import main  # noqa: E402

if __name__ == "__main__":
    main()
