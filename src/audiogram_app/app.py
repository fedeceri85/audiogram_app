"""Audiogram simulator for outreach and student tutorials."""

import sys

import numpy as np
import sounddevice as sd
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QKeySequence, QShortcut
from PyQt6.QtWidgets import QApplication, QMainWindow

from audiogram_app.ui import Ui_MainWindow

# ============================================================================
# SETTINGS
# ============================================================================

# --- Audio ------------------------------------------------------------------
SAMPLE_RATE = 48000  # Hz
FREQUENCIES = [125, 250, 500, 1000, 2000, 4000, 8000]  # Hz

# --- Tone -------------------------------------------------------------------
TONE_DURATION_S = 1.0  # length of each tone
RAMP_DURATION_S = 0.010  # on/off cosine ramp to avoid clicks

# --- Trial timing -----------------------------------------------------------
ISI_MIN_S = 1.5  # min random gap between trials
ISI_MAX_S = 5.0  # max random gap between trials
RESPONSE_WINDOW_S = 1.5  # time after tone OFFSET in which a press counts
CATCH_TRIAL_PROBABILITY = 0.1  # fraction of trials with no tone

# --- Staircase (modified Hughson-Westlake) -----------------------------------
START_LEVEL_DB_SPL = 40.0  # first level presented at each frequency
STEP_DOWN_DB = 10.0  # after "heard"
STEP_UP_DB = 5.0  # after "missed"
MIN_LEVEL_DB_SPL = -10.0
MAX_LEVEL_DB_SPL = 90.0  # safety cap (also limited by calibration)
ASCENDING_HITS_FOR_THRESHOLD = 2  # threshold = level heard this many times...
ASCENDING_RUNS_MAX = 3  # ...out of this many ascending runs

# --- Noise ------------------------------------------------------------------
NOISE_LEVEL_DEFAULT_DB_SPL = 40.0  # white noise level
NOISE_LEVEL_MIN_DB_SPL = 0.0
NOISE_LEVEL_MAX_DB_SPL = 80.0  # safety cap for broadband noise

# --- Ears -------------------------------------------------------------------
EARS = ["Left", "Right", "Both"]  # tone AND noise go to the selected ear(s)

# --- Headphone calibration ---------------------------------------------------
# Tones: dB SPL produced by a sine of amplitude 1.0 at each frequency.
# "noise": dB SPL produced by white noise of RMS 1.0 (0 dBFS).
# Tone values from the old app; need to be remeasured.
HEADPHONE_CALIBRATIONS = {
    "Sony WH-1000XM3": {
        125: 87,
        250: 86,
        500: 96,
        1000: 109,
        2000: 107,
        4000: 104,
        8000: 113,
        "noise": 100,
    },
    "Sennheiser": {
        125: 93,
        250: 100,
        500: 105,
        1000: 109,
        2000: 109,
        4000: 113,
        8000: 106,
        "noise": 100,
    },
    # PLACEHOLDER: copy of the Sennheiser values, NOT calibrated for the Bose.
    "Bose QC3 (uncalibrated)": {
        125: 93,
        250: 100,
        500: 105,
        1000: 109,
        2000: 109,
        4000: 113,
        8000: 106,
        "noise": 100,  # PLACEHOLDER
    },
}

# --- Reference curves for the plot (dB SPL of average normal threshold) ------
# Measured in the lab on young adults (old app), headphones unknown, not a standard.
# We could use the ISO 389-8 curves as an approximation.
LAB_REFERENCE_DB_SPL = {
    125: 38.5,
    250: 24.5,
    500: 13,
    1000: 7,
    2000: 8,
    4000: 10.5,
    8000: 16.5,
}


# ============================================================================
# dB <-> amplitude (from the old app)
# ============================================================================


def db_to_amp(db, max_db):
    """Amplitude (re. full scale) that produces `db` when full scale = `max_db`."""
    return 10 ** ((db - max_db) / 20.0)


def amp_to_db(amp, max_db):
    return 20 * np.log10(amp) + max_db


# ============================================================================
# AUDIO
# ============================================================================


class Audio:
    """One stereo output stream that runs all the time."""

    def __init__(self):
        self.ear = EARS[0]
        self.noise_on = False
        self.noise_rms = 0.0
        self.tone = None  # numpy array of the tone currently playing
        self.tone_pos = 0  # next sample of self.tone to play
        self.rng = np.random.default_rng()
        self.stream = sd.OutputStream(
            samplerate=SAMPLE_RATE,
            channels=2,
            dtype="float32",
            callback=self._callback,
        )

    def start(self):
        self.stream.start()

    def stop(self):
        self.stream.stop()
        self.stream.close()

    def set_noise_level(self, level_db_spl, headphone):
        level = min(level_db_spl, NOISE_LEVEL_MAX_DB_SPL)
        self.noise_rms = db_to_amp(level, HEADPHONE_CALIBRATIONS[headphone]["noise"])

    def play_tone(self, frequency, level_db_spl, headphone):
        """Start a ramped tone. Returns the level actually played (dB SPL)."""
        max_db = HEADPHONE_CALIBRATIONS[headphone][frequency]
        level = min(level_db_spl, MAX_LEVEL_DB_SPL, max_db)  # amp <= 1.0
        amp = db_to_amp(level, max_db)

        t = np.arange(int(TONE_DURATION_S * SAMPLE_RATE)) / SAMPLE_RATE
        tone = amp * np.sin(2 * np.pi * frequency * t)
        n_ramp = int(RAMP_DURATION_S * SAMPLE_RATE)
        ramp = 0.5 * (1 - np.cos(np.pi * np.arange(n_ramp) / n_ramp))
        tone[:n_ramp] *= ramp
        tone[-n_ramp:] *= ramp[::-1]

        self.tone = None  # stop the callback using the old tone first
        self.tone_pos = 0
        self.tone = tone.astype(np.float32)
        return level

    def _callback(self, outdata, frames, time, status):
        mono = np.zeros(frames, dtype=np.float32)

        tone = self.tone
        if tone is not None:
            chunk = tone[self.tone_pos : self.tone_pos + frames]
            mono[: len(chunk)] += chunk
            self.tone_pos += frames
            if self.tone_pos >= len(tone):
                self.tone = None

        if self.noise_on:
            mono += self.noise_rms * self.rng.standard_normal(frames)

        np.clip(mono, -1.0, 1.0, out=mono)
        outdata[:] = 0
        if self.ear in ("Left", "Both"):
            outdata[:, 0] = mono
        if self.ear in ("Right", "Both"):
            outdata[:, 1] = mono


# ============================================================================
# GUI
# ============================================================================


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.audio = Audio()

        # --- Fill widgets with data ---
        self.headphone_box.addItems(HEADPHONE_CALIBRATIONS.keys())
        self.ear_box.addItems(EARS)
        self.noise_level_box.setRange(NOISE_LEVEL_MIN_DB_SPL, NOISE_LEVEL_MAX_DB_SPL)
        self.noise_level_box.setValue(NOISE_LEVEL_DEFAULT_DB_SPL)
        self.freq_box.addItems([str(f) for f in FREQUENCIES])
        self.level_box.setRange(MIN_LEVEL_DB_SPL, MAX_LEVEL_DB_SPL)
        self.level_box.setValue(START_LEVEL_DB_SPL)

        # --- Connect signals ---
        self.ear_box.currentTextChanged.connect(self.on_ear_changed)
        self.noise_check.toggled.connect(self.on_noise_toggled)
        self.noise_level_box.valueChanged.connect(self.update_noise_level)
        self.headphone_box.currentTextChanged.connect(self.update_noise_level)
        self.play_button.clicked.connect(self.on_play_test_tone)
        self.heard_button.clicked.connect(self.on_heard)
        QShortcut(QKeySequence(Qt.Key.Key_Space), self, activated=self.on_heard)

        self.press_count = 0
        self.update_noise_level()
        self.audio.start()

    def on_ear_changed(self, ear):
        self.audio.ear = ear

    def on_noise_toggled(self, checked):
        self.audio.noise_on = checked

    def update_noise_level(self):
        # Noise SPL depends on the headphones, so recompute when either changes.
        self.audio.set_noise_level(
            self.noise_level_box.value(), self.headphone_box.currentText()
        )

    def on_play_test_tone(self):
        played = self.audio.play_tone(
            int(self.freq_box.currentText()),
            self.level_box.value(),
            self.headphone_box.currentText(),
        )
        self.status_label.setText(f"Played {played:.1f} dB SPL")

    def on_heard(self):
        self.press_count += 1
        self.status_label.setText(f"Pressed {self.press_count} times")

    def closeEvent(self, event):
        self.audio.stop()
        super().closeEvent(event)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
