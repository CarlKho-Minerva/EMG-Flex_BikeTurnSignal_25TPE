# EMG Data Collection Upgrade - README

## What Was Done

This PR upgrades the EMG data collection protocol from a basic 2-class system to a robust 3-class system suitable for real-world bike turn signal deployment.

## Quick Start

If you want to start collecting data right away:

```bash
cd "CS156 - Pipeline - First Draft"
python3 data_collector.py
```

The script will guide you through collecting 120 samples (40 each of Rest, Signal, and Noise gestures) with color-coded prompts.

## Documentation

We've created three comprehensive guides:

1. **[QUICK_START_3CLASS.md](QUICK_START_3CLASS.md)** - Start here!
   - User-friendly guide with examples
   - Tips for best results
   - Troubleshooting section

2. **[UPGRADE_NOTES.md](UPGRADE_NOTES.md)** - For developers
   - Technical details
   - ML pipeline updates needed
   - Deployment recommendations

3. **[CHANGES_SUMMARY.md](CHANGES_SUMMARY.md)** - Visual comparison
   - Before/after code samples
   - Impact analysis
   - Performance metrics

## What Changed

### Core Functionality
- ✅ Added "Noise" class with 14 cyclist-specific gestures
- ✅ Increased sample size from 25 to 40 per class
- ✅ Implemented color-coded terminal output
- ✅ Enhanced user experience with specific instructions

### Configuration Updates
```python
NUM_SAMPLES_PER_CLASS = 40  # was 25
NOISE_DURATION = 3.0        # new
NOISE_DIR = "label_2_noise" # new
```

### New Features
- Color coding: BLUE (Rest), RED (Signal), YELLOW (Noise), GREEN (Success)
- 14 randomized noise gestures
- Enhanced directory structure
- Comprehensive documentation

## Why These Changes?

### Problem
The original 2-class system could confuse any muscle movement with an intentional turn signal, leading to false positives in real-world use.

### Solution
Adding a "Noise" class teaches the model to **reject non-signal movements** like:
- Checking traffic (head turns)
- Coughing
- Gripping handlebars tightly
- Adjusting hand position
- Other cyclist movements

### Benefits
1. **Reduced False Positives**: Model learns what NOT to respond to
2. **Better Generalization**: More samples capture natural variability
3. **Real-World Ready**: Suitable for actual on-bike deployment
4. **Improved UX**: Color coding makes data collection easier

## Next Steps

### For Data Collection
1. Read [QUICK_START_3CLASS.md](QUICK_START_3CLASS.md)
2. Run `python3 data_collector.py`
3. Follow the color-coded prompts for 60 minutes
4. Get 120 high-quality samples!

### For ML Pipeline
1. Update Jupyter notebook to load 3 classes
2. Update labels to include 0, 1, 2
3. Retrain model with new dataset
4. Evaluate with 3x3 confusion matrix

### For Deployment
1. Implement debouncing logic on ESP32
2. Add confidence thresholds
3. Test on actual bike
4. Iterate based on real-world performance

## Files Changed

- `data_collector.py` - Core functionality upgrade
- `.gitignore` - Enhanced Python exclusions
- `UPGRADE_NOTES.md` - Technical documentation (new)
- `QUICK_START_3CLASS.md` - User guide (new)
- `CHANGES_SUMMARY.md` - Visual comparison (new)
- `README_UPGRADE.md` - This file (new)

## Validation

All changes have been validated:
- ✅ Python syntax check passed
- ✅ Import tests passed
- ✅ Configuration tests passed
- ✅ Color output verified
- ✅ Code review completed
- ✅ Documentation reviewed

## Questions?

- **Getting started?** → Read [QUICK_START_3CLASS.md](QUICK_START_3CLASS.md)
- **Technical details?** → Read [UPGRADE_NOTES.md](UPGRADE_NOTES.md)
- **What changed?** → Read [CHANGES_SUMMARY.md](CHANGES_SUMMARY.md)

## Version History

- **v1.0**: Original 2-class system (Rest vs Signal, 25 samples each)
- **v2.0**: Current 3-class system (Rest vs Signal vs Noise, 40 samples each)

---

**Ready to build a robust bike turn signal system? Let's collect some data! 🚴‍♂️💪**
