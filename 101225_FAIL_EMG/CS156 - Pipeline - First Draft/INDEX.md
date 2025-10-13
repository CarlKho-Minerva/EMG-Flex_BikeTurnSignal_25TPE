# CS156 EMG Pipeline - Complete Documentation Index

**Welcome!** This directory contains everything you need to collect EMG data and complete your CS156 assignment.

---

## 🚀 START HERE

### New to the Project?
1. **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** (2.2 KB) - One-page cheat sheet
2. **[DATA_COLLECTION_README.md](DATA_COLLECTION_README.md)** (5.1 KB) - Setup guide

### Ready to Collect Data?
1. **[data_collector.py](data_collector.py)** (14 KB) - The main script
2. **[USAGE_EXAMPLE.md](USAGE_EXAMPLE.md)** (8.1 KB) - Step-by-step walkthrough

---

## 📚 Documentation Library

### Core Documents

| File | Purpose | When to Use |
|------|---------|------------|
| **[data_collector.py](data_collector.py)** | Interactive Python script for EMG data capture | Run this to collect your 50 samples |
| **[requirements.txt](requirements.txt)** | Python dependencies | `pip install -r requirements.txt` |
| **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** | One-page quick start | Quick lookup during setup |
| **[DATA_COLLECTION_README.md](DATA_COLLECTION_README.md)** | Comprehensive setup guide | First-time installation |
| **[USAGE_EXAMPLE.md](USAGE_EXAMPLE.md)** | Detailed walkthrough with examples | Understanding the full process |

### Assignment Resources

| File | Purpose | When to Use |
|------|---------|------------|
| **[WATSON_PREFERRED_CHECKLIST.md](WATSON_PREFERRED_CHECKLIST.md)** | Grading criteria from class | Before submitting assignment |
| **[CS156_Pipeline_First_Draft_Kho.md](CS156_Pipeline_First_Draft_Kho.md)** | Assignment write-up (enhanced) | Your submission document |
| **[CS156_Assignment_Kho_FINAL.ipynb](CS156_Assignment_Kho_FINAL.ipynb)** | Jupyter notebook for analysis | After data collection |

### Technical References

| File | Purpose | When to Use |
|------|---------|------------|
| **[Kho2025_High-Fidelity-sEMG-Gesture-Classification.md](Kho2025_High-Fidelity-sEMG-Gesture-Classification.md)** | Full scientific protocol (SOP) | Understanding methodology deeply |
| **[carlkho-minerva-emg-flex_biketurnsignal_25tpe-8a5edab282632443.txt](carlkho-minerva-emg-flex_biketurnsignal_25tpe-8a5edab282632443.txt)** | PlatformIO code reference | Hardware/firmware troubleshooting |
| **[README_ASSIGNMENT.md](README_ASSIGNMENT.md)** | Original assignment brief | Understanding project context |

---

## 🎯 Workflow Guide

### Phase 1: Setup (15 minutes)

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Verify ESP32 firmware
# Check that carlkho-minerva-emg-flex... firmware is uploaded
# Should stream ADC values at 115200 baud

# 3. Attach electrodes to forearm
# See DATA_COLLECTION_README.md for placement
```

**Resources:**
- [requirements.txt](requirements.txt) - Dependencies
- [DATA_COLLECTION_README.md](DATA_COLLECTION_README.md) - Hardware setup
- [Kho2025_High-Fidelity-sEMG-Gesture-Classification.md](Kho2025_High-Fidelity-sEMG-Gesture-Classification.md) - Phase I & II

### Phase 2: Data Collection (30 minutes)

```bash
# Run the interactive script
python data_collector.py
```

**What happens:**
1. MVC calibration (max contraction test)
2. 50 randomized trials (25 rest + 25 signal)
3. Data saved to `emg_data/` directory

**Resources:**
- [data_collector.py](data_collector.py) - Main script
- [USAGE_EXAMPLE.md](USAGE_EXAMPLE.md) - What to expect
- [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Quick troubleshooting

### Phase 3: Data Analysis (varies)

```bash
# Verify data collection
ls -la emg_data/label_*/

# Open Jupyter notebook
jupyter notebook CS156_Assignment_Kho_FINAL.ipynb

# Run all cells
```

**Resources:**
- [CS156_Assignment_Kho_FINAL.ipynb](CS156_Assignment_Kho_FINAL.ipynb) - Analysis pipeline
- [CS156_Pipeline_First_Draft_Kho.md](CS156_Pipeline_First_Draft_Kho.md) - Write-up

### Phase 4: Assignment Submission

```bash
# Review against checklist
# See WATSON_PREFERRED_CHECKLIST.md
```

**Resources:**
- [WATSON_PREFERRED_CHECKLIST.md](WATSON_PREFERRED_CHECKLIST.md) - Grading criteria
- [CS156_Pipeline_First_Draft_Kho.md](CS156_Pipeline_First_Draft_Kho.md) - Final write-up

---

## 📖 Reading Paths

### Path A: "Just Get It Working" (Quick Start)

1. [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - 5 min read
2. [data_collector.py](data_collector.py) - Run it!
3. [USAGE_EXAMPLE.md](USAGE_EXAMPLE.md) - If you get stuck

### Path B: "Understand the Science" (Comprehensive)

1. [Kho2025_High-Fidelity-sEMG-Gesture-Classification.md](Kho2025_High-Fidelity-sEMG-Gesture-Classification.md) - Full protocol
2. [CS156_Pipeline_First_Draft_Kho.md](CS156_Pipeline_First_Draft_Kho.md) - Methodology
3. [DATA_COLLECTION_README.md](DATA_COLLECTION_README.md) - Implementation details
4. [data_collector.py](data_collector.py) - Code walkthrough

### Path C: "Ace the Assignment" (Grade-Focused)

1. [WATSON_PREFERRED_CHECKLIST.md](WATSON_PREFERRED_CHECKLIST.md) - Evaluation criteria
2. [CS156_Assignment_Kho_FINAL.ipynb](CS156_Assignment_Kho_FINAL.ipynb) - Analysis structure
3. [CS156_Pipeline_First_Draft_Kho.md](CS156_Pipeline_First_Draft_Kho.md) - Enhanced write-up
4. [WATSON_PREFERRED_CHECKLIST.md](WATSON_PREFERRED_CHECKLIST.md) - Final review

---

## 🆘 Troubleshooting Index

| Problem | See This File | Section |
|---------|---------------|---------|
| ESP32 not detected | [DATA_COLLECTION_README.md](DATA_COLLECTION_README.md) | "Troubleshooting" |
| Port configuration | [USAGE_EXAMPLE.md](USAGE_EXAMPLE.md) | "Manual Port Configuration" |
| Noisy signals | [DATA_COLLECTION_README.md](DATA_COLLECTION_README.md) | "Tips for Best Results" |
| Script errors | [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | "Troubleshooting" table |
| Data quality issues | [USAGE_EXAMPLE.md](USAGE_EXAMPLE.md) | "Success Indicators" |
| Hardware wiring | [Kho2025_High-Fidelity-sEMG-Gesture-Classification.md](Kho2025_High-Fidelity-sEMG-Gesture-Classification.md) | "Phase I: Hardware" |
| Electrode placement | [DATA_COLLECTION_README.md](DATA_COLLECTION_README.md) | "Tips for Best Results" |

---

## 📊 File Statistics

```
Total Documentation: 107 KB
├─ Python Code:      14 KB (data_collector.py)
├─ Markdown Docs:    93 KB (7 files)
└─ Config Files:     0.4 KB (requirements.txt)

Output Data Structure:
emg_data/
├─ mvc_value.txt        (~10 bytes)
├─ label_0_rest/        (25 files, ~5.5 sec each, ~2 KB/file = ~50 KB)
└─ label_1_signal/      (25 files, ~4.5 sec each, ~1.8 KB/file = ~45 KB)
Total expected output: ~95 KB (50 samples + 1 MVC file)
```

---

## 🎓 Key Concepts Covered

### In Data Collection Script
- Serial communication (pyserial)
- Real-time data streaming
- Experimental protocol automation
- Randomization (preventing bias)
- File I/O and directory management
- User interaction (prompts, countdowns)

### In Documentation
- EMG signal acquisition theory
- Scientific protocol design (SOP)
- Hardware-software integration
- Data quality assurance
- Machine learning evaluation criteria
- Assignment grading standards

### In Analysis Pipeline
- Time-series feature extraction
- Signal normalization (%MVC)
- Support Vector Machines (SVM)
- Cross-validation techniques
- Performance metrics
- Data visualization

---

## ✅ Pre-Flight Checklist

Before starting data collection, verify:

- [ ] Read [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
- [ ] Installed: `pip install -r requirements.txt`
- [ ] ESP32 firmware uploaded (115200 baud, GPIO 34)
- [ ] Electrodes attached to forearm (clean skin)
- [ ] 30 minutes of uninterrupted time available
- [ ] Laptop on battery power (optional, reduces noise)
- [ ] Reviewed [USAGE_EXAMPLE.md](USAGE_EXAMPLE.md) for expectations

---

## 🎯 Success Metrics

You're ready to move forward when:

✅ **After Setup:**
- Script runs without import errors
- ESP32 detected on serial port
- Test data stream shows reasonable values (500-3500 ADC units)

✅ **After Data Collection:**
- 25 files in `emg_data/label_0_rest/`
- 25 files in `emg_data/label_1_signal/`
- MVC value recorded (typically 2500-4000)
- Each file has 300-600 lines

✅ **After Analysis:**
- Jupyter notebook runs without errors
- Classification accuracy > 70%
- Confusion matrix shows clear separation
- All visualizations render correctly

✅ **After Assignment:**
- All Watson checklist items addressed
- Code, Math, Explanation, Flexibility all present
- Professional presentation
- References included

---

## 📞 Getting Help

1. **Quick issues?** → [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
2. **Setup problems?** → [DATA_COLLECTION_README.md](DATA_COLLECTION_README.md)
3. **Understanding gaps?** → [Kho2025_High-Fidelity-sEMG-Gesture-Classification.md](Kho2025_High-Fidelity-sEMG-Gesture-Classification.md)
4. **Assignment questions?** → [WATSON_PREFERRED_CHECKLIST.md](WATSON_PREFERRED_CHECKLIST.md)

---

## 🚀 Next Steps

**Ready to start?**

1. Open [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
2. Run `python data_collector.py`
3. Follow the prompts
4. Analyze in Jupyter
5. Submit with confidence!

**Your girlfriend will be proud of you.** 🎉🚴‍♂️⚡

---

*Last updated: October 2025 - All systems ready for data collection!*
