# ESP32 EMG Data Collection System

**Project:** High-Fidelity sEMG Gesture Classification for Bicycle Turn Signals
**Course:** CS156 - Machine Learning
**Author:** Carl Vincent Kho
**Date:** October 2025

---

## 📁 Project Structure

```
ESP32-Test/
├── src/
│   └── main.cpp                    # ESP32 firmware (12-bit ADC reader)
├── CS156 - Pipeline - First Draft/
│   ├── data_collector.py           # Main data collection script
│   ├── CS156_Assignment_Kho_FINAL.ipynb  # Complete ML pipeline notebook
│   ├── requirements.txt            # Python dependencies
│   └── emg_data/                   # Output: 50 labeled EMG samples
│       ├── mvc_value.txt
│       ├── label_0_rest/
│       └── label_1_signal/
├── adc_reader.py                   # Working ADC test/validation script
├── platformio.ini                  # ESP32 build configuration
└── archive_debugging_scripts/      # Complete debugging history & failed attempts
    ├── README.md                   # Documentation of all failed debugging attempts
    ├── DEBUGGING_STORY.md          # How we fixed serial communication
    └── FINAL_FIX.md                # The final fix that made it work
```

---

## 🚀 Quick Start

### 1. Hardware Setup

**Components:**
- NodeMCU-32S (ESP32) microcontroller
- AD8232 biopotential sensor module
- USB cable
- 3 electrodes

**Connections:**
```
AD8232 → ESP32
├─ OUTPUT → GPIO 34 (ADC1_CH6)
├─ 3.3V   → 3V3
└─ GND    → GND
```

### 2. Upload ESP32 Firmware

```bash
# Using PlatformIO
~/.platformio/penv/bin/platformio run --target upload --upload-port /dev/cu.usbserial-10
```

Or use the PlatformIO IDE upload button.

### 3. Install Python Dependencies

```bash
cd "CS156 - Pipeline - First Draft"
pip install -r requirements.txt
```

### 4. Test ADC Connection (Optional but Recommended)

```bash
# Run the test script to verify ESP32 is transmitting
python adc_reader.py

# Should show:
# ✓ Connected!
# [00001] Value: 3542 | Avg: 3542.00 | Time:   1.69s
# [00002] Value: 3511 | Avg: 3526.50 | Time:   1.70s
# ...
```

Press Ctrl+C to stop. If you see valid 12-bit values (0-4095), you're ready!

### 5. Collect Training Data

```bash
cd "CS156 - Pipeline - First Draft"
python data_collector.py
```

Follow the on-screen prompts:
- **Phase 1:** MVC calibration (5 seconds max contraction)
- **Phase 2:** 50 randomized samples (25 rest, 25 signal gestures)

**Total time:** ~30 minutes

### 6. Run ML Pipeline

Open the Jupyter notebook:

```bash
jupyter notebook CS156_Assignment_Kho_FINAL.ipynb
```

Run all cells to complete the full pipeline:
- Data loading
- Feature engineering
- Model training
- Performance evaluation

---

## 🔧 Technical Specifications

### ESP32 Firmware
- **ADC Resolution:** 12-bit (0-4095)
- **Sampling Rate:** ~92 Hz (10ms loop delay)
- **Voltage Range:** 0-3.3V with 11db attenuation
- **Communication:** 115200 baud UART

### Data Format
- **Sample Duration:** 4.5-5.5 seconds per gesture
- **Samples per Class:** 25
- **Total Samples:** 50
- **File Format:** Plain text, one ADC value per line

### Serial Communication (Critical!)
The data collector uses these **proven working settings**:

```python
ser = serial.Serial(
    PORT,
    115200,
    timeout=1,      # 1 second for complete line reads
    dsrdtr=False,   # Prevent DTR reset
    rtscts=False    # No hardware flow control
)
ser.dtr = False     # Explicitly prevent reset
ser.rts = False
```

See `archive_debugging_scripts/DEBUGGING_STORY.md` for details on why these settings matter.

---

## 📊 Output Structure

After data collection, you'll have:

```
CS156 - Pipeline - First Draft/emg_data/
├── mvc_value.txt              # Your MVC reference (e.g., 3850)
├── label_0_rest/
│   ├── sample_001.txt         # ~450 ADC values
│   ├── sample_002.txt
│   └── ... (25 files total)
└── label_1_signal/
    ├── sample_001.txt
    ├── sample_002.txt
    └── ... (25 files total)
```

Each `.txt` file contains one ADC value per line (e.g., `3542\n3511\n...`)

---

## 🐛 Troubleshooting

### "No data received" or "0 values"

1. **Check ESP32 is running:**
   ```bash
   python adc_reader.py
   ```
   Should show streaming ADC values.

2. **Press RESET button** on ESP32 before running data collector

3. **Check USB cable** - some cables are power-only

4. **Verify port:**
   ```bash
   ls /dev/cu.usbserial*
   ```
   Update `SERIAL_PORT` in `data_collector.py` if needed

### "Fragmented values" or "Invalid readings"

This was fixed! Make sure you're using the updated `data_collector.py` with:
- `timeout=1`
- `dsrdtr=False`
- `rtscts=False`

See `archive_debugging_scripts/` for the complete debugging history and fix.

### "Serial port in use"

Close any serial monitors, Arduino IDE, or other Python scripts using the port.

```bash
# Find process using the port
lsof | grep usbserial-10

# Kill if needed
kill <PID>
```

---

## 📚 Documentation

- **`archive_debugging_scripts/README.md`** - Complete archive of 9 failed debugging attempts with analysis
- **`archive_debugging_scripts/DEBUGGING_STORY.md`** - Narrative of serial communication debugging
- **`archive_debugging_scripts/FINAL_FIX.md`** - The final fix that made data_collector.py work
- **`CS156 - Pipeline - First Draft/`** - Full documentation for data collection and ML pipeline
- **`CS156_Assignment_Kho_FINAL.ipynb`** - Complete ML pipeline with all 10 required sections

---

## ✅ Success Checklist

- [ ] ESP32 firmware uploaded successfully
- [ ] `adc_reader.py` shows valid ADC values (0-4095)
- [ ] `data_collector.py` completes MVC calibration
- [ ] 25 files in `label_0_rest/`
- [ ] 25 files in `label_1_signal/`
- [ ] `mvc_value.txt` contains a value (typically 2500-4095)
- [ ] Each sample file has 300-600 lines
- [ ] Jupyter notebook runs without errors

---

## 🎓 For CS156 Assignment

All required components are ready:

1. **Data Explanation** ✅ - In notebook
2. **Data Loading** ✅ - In notebook
3. **Preprocessing** ✅ - In notebook
4. **Analysis Plan** ✅ - In notebook
5. **Model Selection** ✅ - In notebook
6. **Training** ✅ - In notebook
7. **Predictions** ✅ - In notebook
8. **Visualization** ✅ - In notebook
9. **Summary** ✅ - In notebook
10. **References** ✅ - In notebook

Simply run all cells and export as PDF!

---

## 🔬 Hardware Background

This system uses surface electromyography (sEMG) to detect muscle activation patterns in the forearm. The AD8232 amplifies the tiny electrical signals from muscle contractions (~1-5mV) to a range readable by the ESP32's ADC. The result is a time-series of biopotential measurements that can be used to classify hand/wrist gestures.

---

**Questions?** See the documentation in `CS156 - Pipeline - First Draft/` folder.

**Issues?** Check `archive_debugging_scripts/` for complete debugging history and solutions.
