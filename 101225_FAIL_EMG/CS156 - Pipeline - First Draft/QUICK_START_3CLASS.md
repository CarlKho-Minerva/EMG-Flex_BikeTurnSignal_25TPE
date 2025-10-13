# Quick Start Guide: 3-Class Data Collection

## What Changed?
Your data collection protocol has been upgraded from a 2-class to a 3-class system to make your bike turn signal more robust for real-world use.

### Before (v1.0)
- 2 classes: Rest, Signal
- 25 samples per class (50 total)
- ~30 minutes collection time
- Plain text output

### After (v2.0)
- 3 classes: **Rest, Signal, Noise**
- 40 samples per class (120 total)
- ~60 minutes collection time
- **Color-coded output** for easy recognition

## Why Add "Noise"?

The original 2-class system could confuse any muscle movement with a turn signal. The new "Noise" class teaches your model to **reject false positives** like:
- Coughing while riding
- Checking traffic (head turns)
- Gripping handlebars tightly
- Adjusting hand position
- Other natural cyclist movements

This makes your turn signal smart enough to know the difference between an intentional signal and everyday movements.

## Color Coding

The script now uses colors to help you quickly identify what to do:

- 🔵 **BLUE** = REST (relaxed grip)
- 🔴 **RED** = SIGNAL (wrist extension)
- 🟡 **YELLOW** = NOISE (follow specific instruction)
- 🟢 **GREEN** = Success messages

## Running the Script

```bash
cd "CS156 - Pipeline - First Draft"
python3 data_collector.py
```

## What to Expect

### Phase 1: MVC Calibration
- One 5-second maximum effort contraction
- Establishes your personal baseline

### Phase 2: Data Collection
- **120 trials total** (40 Rest + 40 Signal + 40 Noise)
- **Random order** to prevent anticipation
- **3-second countdown** before each trial
- **Specific instructions** for every noise gesture
- **Pause anytime** - Press 'p' + ENTER between trials to take a break!

### Sample Session Flow

```
Trial 1/120: REST gesture (sample 1/40)
    → Maintain a relaxed, neutral grip
    Starting in: 3s... 2s... 1s...
    Recording Rest... Done! (495 samples in 5.51s)

[Press 'p' + ENTER to pause, or just ENTER to continue...]

Trial 2/120: SIGNAL gesture (sample 1/40)
    → Perform controlled wrist extension (1s up, 1.5s hold, 2s down)
    Starting in: 3s... 2s... 1s...
    Recording Signal... Done! (405 samples in 4.50s)

[Press 'p' + ENTER to pause, or just ENTER to continue...]

Trial 3/120: NOISE gesture (sample 1/40)
    → Tense your bicep muscle firmly (make a fist, curl arm)
    Starting in: 3s... 2s... 1s...
    Recording Noise... Done! (270 samples in 3.00s)

# If you press 'p':
⏸  PAUSED at 14:35:22
   Take a break! Press ENTER when ready to resume...
▶  RESUMED at 14:38:45 (paused for 203.0s)
```

## The 14 Noise Gestures

The script will randomly select from these cyclist-specific movements:

### Large Movements
1. Shrug your shoulders firmly, then relax
2. Turn your head to the left as if checking traffic
3. Turn your head to the right as if checking traffic
4. Perform a loud, sharp cough
5. Tense your bicep muscle firmly (make a fist, curl arm)
6. Briefly lift your arm off the table

### Grip-Related Movements
7. Grip the handlebar object VERY tightly for 2 seconds
8. Simulate shifting gears with small finger movements
9. Perform a 'false start' signal (begin to extend wrist, then stop halfway)
10. Slightly adjust your hand position on the grip
11. Wiggle your fingers rapidly while maintaining grip
12. Rotate your wrist left and right (like turning a throttle)
13. Press down with your palm as if braking hard
14. Briefly clench your fist tightly then release

## Tips for Best Results

### Using the Pause Feature ⭐ NEW
- **When to pause:** Anytime you feel tired, distracted, or need to adjust electrodes
- **How to pause:** Type 'p' then press ENTER when prompted between trials
- **Recommendations:**
  - Take a 2-3 minute break every 30-40 trials
  - Stretch your arm and shoulder
  - Stay hydrated
- **Pause log:** All breaks are automatically logged to `pause_log.txt`

### For REST Gestures
- Keep your hand relaxed on a cylindrical object (simulating handlebar)
- Don't tense up
- Breathe normally

### For SIGNAL Gestures
- Smooth 1-second ramp-up
- Hold at peak for 1.5 seconds
- Smooth 2-second ramp-down
- Think: "signal intentionally and clearly"

### For NOISE Gestures
- **Read the instruction carefully** - each trial has a specific action
- Perform the exact movement described
- Don't worry about being "perfect" - natural variation is good!

## Output Files

After completion, you'll have:

```
emg_data/
├── label_0_rest/
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (40 files)
├── label_1_signal/
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (40 files)
├── label_2_noise/
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (40 files)
├── mvc_value.txt
└── pause_log.txt       ← NEW: Log of all breaks taken
```

## Next Steps

### 1. Data Analysis
Update your Jupyter notebook to:
- Load from 3 directories
- Handle 3 labels (0, 1, 2)
- Display a 3x3 confusion matrix

### 2. Model Benefits
With the noise class, your model will:
- Have better specificity
- Reduce false positives
- Work more reliably on the bike

### 3. Real-World Deployment
Consider adding:
- **Debouncing logic** on the ESP32
- **Confidence thresholds** (only activate for high-confidence signals)
- **State management** (smooth transitions on/off)

## Troubleshooting

### Colors not showing?
- Make sure you're using a terminal that supports ANSI colors
- Works on macOS Terminal, Linux terminals, Windows Terminal
- May not work in some older terminals

### Script takes too long?
- You can reduce `NUM_SAMPLES_PER_CLASS` if needed
- But more samples = better model!
- Consider taking a short break during collection

### Noise gestures feel awkward?
- They should! These are movements you DON'T want to trigger the signal
- The variety helps the model learn what NOT to respond to
- Each person's noise patterns will be slightly different

## Questions?

Check the detailed documentation:
- `UPGRADE_NOTES.md` - Technical details
- `DATA_COLLECTION_README.md` - Original protocol
- `Kho2025_High-Fidelity-sEMG-Gesture-Classification.md` - Full methodology

Ready to collect robust data for your bike turn signal! 🚴‍♂️💪
