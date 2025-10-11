# Quick Start Guide - 3-Class System

## TL;DR

The data collector now collects **120 samples** (40 each for Rest, Signal, and Noise) instead of 50 samples. This takes about **45-60 minutes** instead of 20-30 minutes.

## Quick Commands

```bash
# Install dependencies (if needed)
pip install -r requirements.txt

# Run data collection
python data_collector.py
```

## What You'll See

### Color-Coded Prompts

During data collection, you'll see prompts in three colors:

- 🔵 **BLUE** = REST gesture (relaxed grip)
- 🔴 **RED** = SIGNAL gesture (wrist extension)
- 🟡 **YELLOW** = NOISE gesture (various movements)

### Example Session Output

```
Trial 1/120: SIGNAL gesture (sample 1/40)
    → Smoothly extend wrist and fingers, hold, then relax
Starting in: 3s... 2s... 1s...
    Recording Signal... Done! (405 samples in 4.50s)
    ✓ Saved to: label_1_signal/sample_001.txt

Trial 2/120: NOISE gesture (sample 1/40)
    → Grip adjustment (squeeze handlebar then release)
Starting in: 3s... 2s... 1s...
    Recording Noise... Done! (360 samples in 4.00s)
    ✓ Saved to: label_2_noise/sample_001.txt
```

## The Three Classes

| Class | Description | Duration |
|-------|-------------|----------|
| 🔵 **REST** | Relaxed, neutral grip (like holding a bicycle handlebar) | 5.5s |
| 🔴 **SIGNAL** | Smooth wrist and finger extension (intentional turn signal) | 4.5s |
| 🟡 **NOISE** | Various non-signal movements (see list below) | 4.0s |

## Noise Gestures

You'll be prompted to perform various noise gestures randomly:

1. Grip adjustment (squeeze handlebar then release)
2. Finger wiggle (keep wrist stable, wiggle fingers)
3. Thumb press (press thumb against grip)
4. Light grip squeeze (gentle pressure increase)
5. Pinky lift (lift pinky finger off handlebar)
6. Index finger extension (point forward, keep wrist neutral)
7. Fist clench (tighten all fingers, no wrist movement)
8. Relaxed wave (slight finger flutter, minimal wrist)
9. Handlebar tap (tap fingers on bar surface)
10. Wrist rotation (rotate wrist side to side, no extension)

## Expected Output

```
emg_data/
├── mvc_value.txt           # MVC calibration value
├── label_0_rest/           # 40 rest samples
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (38 more)
├── label_1_signal/         # 40 signal samples
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (38 more)
└── label_2_noise/          # 40 noise samples
    ├── sample_001.txt
    ├── sample_002.txt
    └── ... (38 more)
```

**Total:** 121 files (120 samples + 1 MVC file)

## Time Estimates

| Phase | Time |
|-------|------|
| Setup & Connection | 1-2 min |
| MVC Calibration | 2 min |
| Data Collection (120 trials) | 45-60 min |
| **Total** | **~50-65 min** |

## Tips for Success

1. **Position Yourself Comfortably**
   - Sit at a table with your forearm resting flat
   - Keep your arm in the same position throughout

2. **During REST Gestures**
   - Maintain a relaxed, natural grip
   - Imagine you're holding a bicycle handlebar comfortably
   - Don't tense up

3. **During SIGNAL Gestures**
   - Smoothly extend your wrist and fingers
   - Hold the extension briefly
   - Return to rest position smoothly

4. **During NOISE Gestures**
   - Follow the specific prompt for each trial
   - These should feel natural and unforced
   - They represent real movements you'd make while cycling

5. **Take Breaks**
   - Brief rest between trials (automatic)
   - If you need a longer break, pause after completing a trial
   - Stay hydrated!

## Troubleshooting

### No colors showing?
- Make sure colorama is installed: `pip install colorama`
- On Windows, colors should work automatically
- On macOS/Linux, most terminals support ANSI colors

### Serial port issues?
- Check ESP32 is connected via USB
- Verify ESP32 firmware is running
- Try setting `SERIAL_PORT` manually in data_collector.py

### Sensor giving weird readings?
- Check electrode placement
- Ensure good skin contact
- Try re-running MVC calibration

## Next Steps

After data collection completes:

1. **Verify Data**
   ```bash
   ls -la emg_data/label_*/
   # Should see 40 files in each directory
   ```

2. **Open Jupyter Notebook**
   ```bash
   jupyter notebook CS156_Assignment_Kho_FINAL.ipynb
   ```

3. **Update Notebook for 3 Classes**
   - Add loader for `label_2_noise`
   - Update label mapping: `{0: 'Rest', 1: 'Signal', 2: 'Noise'}`
   - Adjust visualizations to show all 3 classes

## Need More Info?

- See `UPGRADE_SUMMARY.md` for detailed technical information
- See `DATA_COLLECTION_README.md` for general data collection guide
- See `USAGE_EXAMPLE.md` for expected output examples

---

**Quick Reference:**
- Samples per class: **40** (was 25)
- Total samples: **120** (was 50)
- Classes: **3** (was 2)
- Time: **~50-65 min** (was ~25-35 min)
