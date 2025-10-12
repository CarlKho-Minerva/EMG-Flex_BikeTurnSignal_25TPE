# EMG Data Collection Guide (v2.0 - 3-Class System)

## Quick Start

This guide will help you capture your EMG training data for **3-class gesture classification** (Rest, Signal, Noise).

**New in v2.0:**
- 🆕 Third "Noise" class for robust false-positive rejection
- 🆕 40 samples per class (120 total)
- 🆕 Color-coded prompts (Blue/Red/Yellow)
- 🆕 Pause mechanism between trials
- 🆕 Comprehensive pause logging

### Prerequisites

1. **Hardware Setup Complete:**
   - ESP32 (NodeMCU-32S) connected to AD8232 sensor
   - AD8232 OUTPUT pin → ESP32 GPIO 34
   - Electrodes attached to your forearm
   - ESP32 connected to computer via USB

2. **ESP32 Firmware Uploaded:**
   Your ESP32 should be running the simple data streaming firmware:
   ```cpp
   const int sensorPin = 34;
   void setup() { Serial.begin(115200); }
   void loop() { Serial.println(analogRead(sensorPin)); }
   ```

3. **Python Environment:**
   ```bash
   pip install pyserial
   ```

### Running the Data Collection Script

```bash
cd "CS156 - Pipeline - First Draft"
python data_collector.py
```

### What the Script Does

The script will guide you through two phases:

#### Phase 1: MVC Calibration (5 seconds)
- Measures your maximum muscle contraction
- Used to normalize all subsequent data
- You'll be prompted to extend your wrist as hard as possible

#### Phase 2: Sample Collection (~20-30 minutes)
- Collects 50 randomized samples:
  - 25 "Rest" gestures (relaxed grip)
  - 25 "Signal" gestures (wrist extension)
- Each trial includes:
  - 3-second countdown
  - Recording period (4.5-5.5 seconds)
  - 1-second rest

### Output Structure

```
emg_data/
├── mvc_value.txt           # Your max contraction reference
├── label_0_rest/           # Rest gesture samples
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (25 files)
└── label_1_signal/         # Signal gesture samples
    ├── sample_001.txt
    ├── sample_002.txt
    └── ... (25 files)
```

Each `.txt` file contains one ADC reading per line (0-4095 range).

### Tips for Best Results

1. **Electrode Placement:**
   - Clean skin with isopropyl alcohol
   - Place electrodes on Extensor Digitorum muscle (top of forearm)
   - Reference electrode on bony part of elbow

2. **During Recording:**
   - Stay seated and comfortable
   - Rest your forearm on a flat surface
   - Keep your arm position consistent
   - For "Rest": maintain a relaxed, neutral grip
   - For "Signal": smoothly extend wrist and fingers

3. **Electrical Noise Reduction:**
   - Use battery power (disconnect AC adapter)
   - Avoid power lines and electronic devices
   - Keep cables still during recording

### Troubleshooting

**"No serial ports found"**
- Check USB connection
- Try a different USB cable
- Install CH340 or CP210x drivers if needed

**"Very few data points received"**
- Verify ESP32 firmware is running
- Check Serial Monitor in PlatformIO to see if data is streaming
- Confirm baud rate is 115200

**"Too many invalid readings"**
- Check sensor connections (especially GPIO 34)
- Verify 3.3V and GND connections
- Check electrode attachment to skin

**Noisy or unstable readings**
- Improve electrode-skin contact
- Reduce movement
- Switch to battery power
- Move away from AC power sources

### Next Steps

After data collection:

1. Verify your data structure:
   ```bash
   ls -la emg_data/label_0_rest/  # Should have 25 .txt files
   ls -la emg_data/label_1_signal/  # Should have 25 .txt files
   cat emg_data/mvc_value.txt      # Should show a number (e.g., 3847)
   ```

2. Open your Jupyter Notebook:
   ```bash
   jupyter notebook CS156_Assignment_Kho_FINAL.ipynb
   ```

3. The notebook will automatically load your data from `emg_data/`

### Manual Port Configuration

If auto-detection fails, edit the script and set the port manually:

```python
# At the top of data_collector.py
SERIAL_PORT = '/dev/cu.usbserial-110'  # macOS
# SERIAL_PORT = '/dev/ttyUSB0'         # Linux
# SERIAL_PORT = 'COM3'                 # Windows
```

To find your port:
- **macOS/Linux**: `ls /dev/cu.* /dev/tty*`
- **Windows**: Check Device Manager → Ports (COM & LPT)

---

## Understanding the Protocol

This script implements the data acquisition protocol from:
`Kho2025_High-Fidelity-sEMG-Gesture-Classification.md`

### Why Randomization?

Trials are randomized to prevent:
- **Anticipation bias**: Your brain adapting to a predictable pattern
- **Fatigue patterns**: Ensuring both gestures are equally affected by fatigue
- **Learning effects**: Preventing improvement over time from confounding the data

### Why MVC Normalization?

Maximum Voluntary Contraction (MVC) normalization:
- Accounts for day-to-day variability in signal strength
- Makes data comparable across different sessions
- Standard practice in EMG research (% MVC units)

### Scientific Rigor

This protocol follows clinical EMG standards:
- Skin preparation (alcohol wipe)
- Anatomically-referenced electrode placement
- Electrical isolation (battery power)
- Timed, structured trials
- Proper documentation and labeling

---

## Support

If you encounter issues:

1. Check the PlatformIO code file: `carlkho-minerva-emg-flex_biketurnsignal_25tpe-8a5edab282632443.txt`
2. Review the high-fidelity protocol: `Kho2025_High-Fidelity-sEMG-Gesture-Classification.md`
3. Verify hardware setup in Phase I of the protocol document

Good luck with your data collection! 🚴‍♂️⚡
