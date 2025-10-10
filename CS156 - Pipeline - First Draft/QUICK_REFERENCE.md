# EMG Data Collection - Quick Reference Card

## 🚀 Super Quick Start

```bash
# 1. Install
pip install pyserial

# 2. Run
python data_collector.py

# 3. Follow prompts
```

---

## 📱 Hardware Connections

```
ESP32 GPIO 34 ← AD8232 OUTPUT
ESP32 3V3     ← AD8232 3.3V
ESP32 GND     ← AD8232 GND
```

---

## 🎯 Gestures

**REST:** Relaxed grip (like holding handlebar)
**SIGNAL:** Extend wrist & fingers smoothly

---

## 📂 Output Structure

```
emg_data/
├── mvc_value.txt
├── label_0_rest/
│   └── sample_001.txt ... sample_025.txt
└── label_1_signal/
    └── sample_001.txt ... sample_025.txt
```

---

## ⏱️ Timeline

- **MVC Test:** 1 minute
- **50 Trials:** 20-25 minutes
- **Total:** ~30 minutes

---

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| Port not found | Set `SERIAL_PORT` manually in script |
| No data | Check GPIO 34 connection |
| Noisy signal | Clean electrodes, reduce movement |
| Script error | Check firmware is running (115200 baud) |

---

## ✅ Success Checklist

- [ ] 25 files in `label_0_rest/`
- [ ] 25 files in `label_1_signal/`
- [ ] MVC value saved (2500-4000 typical)
- [ ] Each file has 300-600 lines
- [ ] Ready for Jupyter Notebook analysis!

---

## 📊 Next Steps

1. Verify data: `ls -la emg_data/label_*/`
2. Open notebook: `jupyter notebook CS156_Assignment_Kho_FINAL.ipynb`
3. Run all cells → your data is automatically loaded!

---

## 🎓 Key Concepts

**MVC (Maximum Voluntary Contraction)**
- Your personal max signal strength
- Used to normalize all data (%MVC)
- Accounts for day-to-day variation

**Randomization**
- Prevents anticipation bias
- Ensures fair fatigue distribution
- Scientific protocol standard

**Why This Matters**
- Clean data → Better models
- Proper protocol → Publishable results
- 30 minutes now → Hours saved debugging later

---

**Questions?** Check:
- `DATA_COLLECTION_README.md` - Comprehensive guide
- `USAGE_EXAMPLE.md` - Detailed walkthrough
- `Kho2025_High-Fidelity-sEMG-Gesture-Classification.md` - Full protocol

**Ready to collect? Run:** `python data_collector.py` 🚴‍♂️⚡
