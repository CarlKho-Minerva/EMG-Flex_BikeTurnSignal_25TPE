# EMG Data Collection - Usage Example

## Quick Start

### 1. Install Dependencies

```bash
cd "CS156 - Pipeline - First Draft"
pip install -r requirements.txt
```

### 2. Upload ESP32 Firmware

Your ESP32 needs to run this simple firmware (already provided in `carlkho-minerva-emg-flex_biketurnsignal_25tpe-8a5edab282632443.txt`):

```cpp
#include <Arduino.h>
const int sensorPin = 34; // AD8232 OUTPUT → GPIO 34

void setup() {
  Serial.begin(115200);
}

void loop() {
  Serial.println(analogRead(sensorPin));
}
```

Upload using PlatformIO (see the high-fidelity protocol document for details).

### 3. Connect Hardware

**Wiring:**
```
AD8232 Module → ESP32
├─ 3.3V  → 3V3
├─ GND   → GND
└─ OUTPUT → GPIO 34 (ADC1_CH6)
```

**Electrodes (on your right forearm):**
- **Green (Reference):** Bony part of elbow (lateral epicondyle)
- **Yellow (LO+):** Center of Extensor Digitorum muscle belly
- **Red (LO-):** 2-3 cm toward wrist from yellow electrode

### 4. Run Data Collection

```bash
python data_collector.py
```

## What to Expect

### Screen Output

```
======================================================================
EMG DATA COLLECTION LAB ASSISTANT
sEMG Gesture Classification for Bicycle Turn Signals
======================================================================

This script will guide you through:
  1. MVC (Maximum Voluntary Contraction) calibration
  2. Randomized collection of 50 gesture samples (25 Rest + 25 Signal)

Estimated time: ~20-30 minutes

──────────────────────────────────────────────────────────────────────
SETUP
──────────────────────────────────────────────────────────────────────
✓ Output directories ready at: ./emg_data
✓ Auto-detected ESP32 on port: /dev/cu.usbserial-110
Connecting to /dev/cu.usbserial-110 at 115200 baud... Connected!
Verifying data stream...     Recording test... Done! (89 samples in 1.00s) OK! (89 samples/sec)

======================================================================
PHASE 1: MAXIMUM VOLUNTARY CONTRACTION (MVC) CALIBRATION
======================================================================

This test establishes your personal maximum signal strength.

Instructions:
  1. Rest your forearm on a flat surface, palm down
  2. When prompted, perform a MAXIMUM wrist and finger extension
  3. Hold the contraction as hard as you can for 5 seconds
  4. Keep breathing normally during the test

Press [ENTER] when ready to begin...
```

### Interactive Prompts

During data collection, you'll see:

```
──────────────────────────────────────────────────────────────────────
Trial 1/50: REST gesture (sample 1/25)
    → Maintain a relaxed, neutral grip
Starting in: 3s...
    Recording Rest... Done! (495 samples in 5.50s)
    ✓ Saved to: sample_001.txt
```

### Expected Duration

- **MVC Calibration:** ~1 minute
- **50 Trials:** ~20-25 minutes (30 seconds per trial including countdown)
- **Total:** ~20-30 minutes

## Output Files

After completion, you'll have:

```
emg_data/
├── mvc_value.txt           # Single number (e.g., "3847")
├── label_0_rest/           # 25 files
│   ├── sample_001.txt      # ~495 lines (5.5 sec × 90 Hz)
│   ├── sample_002.txt
│   └── ...
└── label_1_signal/         # 25 files
    ├── sample_001.txt      # ~405 lines (4.5 sec × 90 Hz)
    ├── sample_002.txt
    └── ...
```

**Each .txt file format:**
```
2048
2051
2049
2053
...
(one ADC value per line, 0-4095 range)
```

## Verification Checklist

After data collection, verify:

```bash
# Check file counts
ls -1 emg_data/label_0_rest/*.txt | wc -l    # Should be 25
ls -1 emg_data/label_1_signal/*.txt | wc -l  # Should be 25

# Check MVC value
cat emg_data/mvc_value.txt                    # Should be a number (e.g., 3847)

# Preview a sample
head -20 emg_data/label_0_rest/sample_001.txt
```

Expected output:
```
25
25
3847
2048
2050
2049
2051
...
```

## Common Scenarios

### Scenario 1: First Time Setup

```bash
# 1. Install Python dependencies
pip install pyserial

# 2. Upload ESP32 firmware (PlatformIO)
# (see high-fidelity protocol document)

# 3. Attach electrodes to your forearm
# (clean skin with alcohol first)

# 4. Run script
python data_collector.py

# 5. Follow prompts
# - MVC test: extend wrist as hard as possible
# - Rest trials: relaxed neutral grip
# - Signal trials: smooth wrist extension
```

### Scenario 2: Port Not Auto-Detected

If the script can't find your ESP32:

```bash
# Find your port manually
ls /dev/cu.* /dev/tty*      # macOS/Linux
# or check Device Manager   # Windows

# Edit data_collector.py
# Set SERIAL_PORT = '/dev/cu.usbserial-110'  # Your actual port
```

### Scenario 3: Testing Without Hardware

To test the script structure without an ESP32:

```python
# The script will gracefully exit if no port is found
# You can review the code logic and prompts
python data_collector.py
# Press Ctrl+C to exit when prompted for port selection
```

## Tips for Best Results

### Before Starting

1. **Charge your laptop** - Run on battery power (reduce electrical noise)
2. **Prepare skin** - Clean forearm with isopropyl alcohol
3. **Find quiet space** - Minimize interruptions (takes 20-30 min)
4. **Test connection** - Verify ESP32 is streaming data first

### During Recording

1. **Stay consistent** - Keep arm position stable
2. **Follow timing** - Let countdowns guide you
3. **Rest between trials** - The script includes brief pauses
4. **Don't rush** - Smooth, controlled gestures are better than fast ones

### Troubleshooting During Session

**If readings seem noisy:**
- Check electrode attachment (press gently to improve contact)
- Reduce arm movement
- Move away from power cables

**If many trials have errors:**
- Press Ctrl+C to stop
- Check wiring (especially GPIO 34 connection)
- Verify ESP32 firmware is running (check Serial Monitor)
- Restart script after fixing

## Next Steps After Data Collection

### 1. Verify Data Quality

```bash
# Count samples in a file
wc -l emg_data/label_0_rest/sample_001.txt

# Should be ~400-500 lines (4.5-5.5 sec × 90 Hz)
```

### 2. Load in Jupyter Notebook

Your `CS156_Assignment_Kho_FINAL.ipynb` notebook is already configured to load from `./emg_data/`:

```python
# This code is already in your notebook
DATA_DIR = Path("./emg_data")
REST_DIR = DATA_DIR / "label_0_rest"
SIGNAL_DIR = DATA_DIR / "label_1_signal"
MVC_FILE = DATA_DIR / "mvc_value.txt"
```

Just run the cells in order!

### 3. Begin Analysis

Your pipeline will:
1. Load all 50 samples ✓ (you just created these!)
2. Normalize using MVC value ✓
3. Extract features (MAV, RMS, SD, WL, ZC)
4. Train SVM classifier
5. Evaluate with cross-validation
6. Visualize results

## Example Session Timeline

```
00:00 - Start script
00:30 - MVC calibration complete
01:00 - Trial 5/50 complete
05:00 - Trial 15/50 complete (you're getting into a rhythm)
10:00 - Trial 25/50 complete (halfway!)
15:00 - Trial 35/50 complete
20:00 - Trial 45/50 complete
22:00 - Trial 50/50 complete - DONE! 🎉
```

## Success Indicators

You've collected good data if:

✅ All 50 samples collected without major errors
✅ Each file has 300-600 lines (reasonable sample counts)
✅ MVC value is between 2500-4000 (typical range for this setup)
✅ Rest samples have lower average values than Signal samples
✅ No files are empty or corrupted

## Ready to Collect?

Make sure you have:
- [ ] ESP32 firmware uploaded and running
- [ ] Electrodes attached to forearm (clean skin)
- [ ] Python dependencies installed (`pip install -r requirements.txt`)
- [ ] 30 minutes of uninterrupted time
- [ ] Laptop on battery power (optional but recommended)

Then run:
```bash
python data_collector.py
```

**Good luck! Your machine learning pipeline starts with good data! 🚴‍♂️⚡**
