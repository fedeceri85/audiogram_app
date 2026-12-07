# TODO
- [ ] 3. Trial loop
  - random inter-stimulus interval, response window, catch trials
  - modified Hughson-Westlake staircase per frequency, frequencies interleaved at random
  - record every trial (frequency, level, heard, reaction time, catch/false alarm)
  - Start / Stop buttons; remove the temporary test-tone panel
- [ ] 4. Audiogram plot (pyqtgraph)
  - log frequency axis, inverted level axis, O = right, X = left
  - y-axis toggle: dB SPL / dB HL (ISO 389, approx.) / dB re. lab young adults
- [ ] 5. Noise during the test (already in the audio engine; hook into the test run and save the level)
- [ ] 6. Save and compare results
  - save each run (CSV with metadata: date, name/ID, headphones, ear, noise level)
  - load several previous runs and overlay them with the latest one

## Open questions / to check
- [ ] Listen test on the headphones: ear routing, clicks, noise on/off
- [ ] Mac system volume used for calibration (fix and document it)
- [ ] Re-measure headphone calibrations (Sennheiser, Sony WH-1000XM3, Bose) on the Windows outreach laptop, wired, same volume and ANC setting as testing
- [ ] Measure white-noise SPL per headphone (play noise at a known level, read the meter, note A- or flat weighting) -> replace the "noise" PLACEHOLDER in HEADPHONE_CALIBRATIONS
- [ ] Confirm Bose model (QC3 = on-ear -> ISO 389-1; Sony = over-ear -> ISO 389-8)
- [ ] Look up and verify ISO 389 reference values
- [ ] Start level: fixed 40 dB SPL, or a fixed amount above the reference at each frequency?

## Later
- [ ] Windows: test on the outreach laptop (audio device, latency); maybe bundle with PyInstaller so no Python is needed
