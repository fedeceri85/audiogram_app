"""Layout of the main window (widgets only, no logic).

Same idea as a pyuic6-generated file: app.py fills the widgets with data,
connects the signals and holds all the logic.
"""

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

# ============================================================================
# SETTINGS
# ============================================================================

WINDOW_TITLE = "Audiogram"
WINDOW_SIZE = (600, 400)
HEARD_BUTTON_TEXT = "I heard it!\n(or press SPACE)"
HEARD_BUTTON_FONT_SIZE = 32
HEARD_BUTTON_MIN_HEIGHT = 200


class Ui_MainWindow:
    def setupUi(self, window):
        window.setWindowTitle(WINDOW_TITLE)
        window.resize(*WINDOW_SIZE)

        # --- Settings ---
        self.headphone_box = QComboBox()
        self.ear_box = QComboBox()
        self.noise_check = QCheckBox("White noise on")
        self.noise_level_box = QDoubleSpinBox()
        self.noise_level_box.setSuffix(" dB SPL")

        settings = QGroupBox("Settings")
        settings_layout = QFormLayout(settings)
        settings_layout.addRow("Headphones", self.headphone_box)
        settings_layout.addRow("Ear", self.ear_box)
        settings_layout.addRow(self.noise_check, self.noise_level_box)

        # --- TEMPORARY test panel (step 2), remove once the test loop exists ---
        self.freq_box = QComboBox()
        self.level_box = QDoubleSpinBox()
        self.level_box.setSuffix(" dB SPL")
        self.play_button = QPushButton("Play test tone")
        self.play_button.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        test_panel = QGroupBox("Test tone (temporary)")
        test_layout = QFormLayout(test_panel)
        test_layout.addRow("Frequency (Hz)", self.freq_box)
        test_layout.addRow("Level", self.level_box)
        test_layout.addRow(self.play_button)

        # --- Response ---
        self.status_label = QLabel("Press the button whenever you hear a tone.")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.heard_button = QPushButton(HEARD_BUTTON_TEXT)
        font = QFont()
        font.setPointSize(HEARD_BUTTON_FONT_SIZE)
        self.heard_button.setFont(font)
        self.heard_button.setMinimumHeight(HEARD_BUTTON_MIN_HEIGHT)
        # No focus, so SPACE is handled only by the shortcut (no double press).
        self.heard_button.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        # --- Main layout ---
        layout = QVBoxLayout()
        layout.addWidget(settings)
        layout.addWidget(test_panel)
        layout.addWidget(self.status_label)
        layout.addWidget(self.heard_button)
        container = QWidget()
        container.setLayout(layout)
        window.setCentralWidget(container)
