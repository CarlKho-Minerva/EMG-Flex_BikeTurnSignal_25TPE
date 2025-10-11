# Data Collection System Upgrade - Summary

## Overview

The EMG data collection system has been successfully upgraded from a binary (2-class) to a multi-class (3-class) system with enhanced user experience features.

## What Changed?

### 1. **Sample Size Increase**
- **Before:** 25 samples per class (50 total)
- **After:** 40 samples per class (120 total)
- **Improvement:** 60% increase per class, 140% increase overall

### 2. **Three-Class System**
The system now collects data for three distinct gesture classes:

| Class | Label | Color Code | Description |
|-------|-------|------------|-------------|
| Rest | `label_0_rest` | 🔵 Blue | Relaxed, neutral grip (like holding a bicycle handlebar) |
| Signal | `label_1_signal` | 🔴 Red | Smooth wrist and finger extension (intentional turn signal) |
| Noise | `label_2_noise` | 🟡 Yellow | Various non-signal movements (grip adjustments, finger wiggles, etc.) |

### 3. **Color-Coded Prompts**
Enhanced visual feedback using terminal colors:
- **Blue prompts** for Rest gestures
- **Red prompts** for Signal gestures
- **Yellow prompts** for Noise gestures

### 4. **Noise Gesture Variety**
10 cyclist-specific noise gestures to improve model robustness:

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

## Technical Changes

### Files Modified

1. **`data_collector.py`**
   - Added colorama import for terminal colors
   - Updated `NUM_SAMPLES_PER_CLASS`: 25 → 40
   - Added `NOISE_DURATION = 4.0` seconds
   - Added `NOISE_DIR` output directory
   - Added `NOISE_GESTURES` list with 10 cyclist-specific movements
   - Updated `setup_directories()` to create noise directory
   - Added `print_colored_gesture()` function for color-coded output
   - Updated `run_data_collection()` to handle three classes
   - Modified trial generation to include noise samples
   - Enhanced final summary with all three classes

2. **`requirements.txt`**
   - Added `colorama>=0.4.4` for terminal color support

3. **`.gitignore`**
   - Added Python cache patterns (`__pycache__/`, `*.pyc`, etc.)

### New Configuration Parameters

```python
NUM_SAMPLES_PER_CLASS = 40  # Increased from 25
NOISE_DURATION = 4.0  # New parameter for noise gestures
NOISE_DIR = OUTPUT_DIR / "label_2_noise"  # New output directory
NOISE_GESTURES = [...]  # 10 cyclist-specific gestures
```

## Benefits

### 1. **Improved Classification Accuracy**
- The addition of a "Noise" class helps the model distinguish between:
  - Intentional turn signals (Signal class)
  - Natural hand movements while cycling (Noise class)
  - Relaxed grip state (Rest class)

### 2. **Better Generalization**
- 60% more samples per class provides:
  - More training data for machine learning models
  - Better statistical significance
  - Reduced overfitting risk
  - More robust real-world performance

### 3. **Enhanced User Experience**
- Color-coded prompts reduce cognitive load
- Clear visual distinction between gesture types
- Easier to follow during long data collection sessions

### 4. **Real-World Readiness**
- Noise gestures train the model to handle:
  - Accidental movements
  - Grip adjustments while riding
  - Partial or incomplete signal attempts
  - Natural hand fidgeting

## Usage

### Running the Upgraded System

```bash
cd "CS156 - Pipeline - First Draft"
python data_collector.py
```

### Expected Workflow

1. **Setup Phase** (~1 minute)
   - Auto-detect serial port
   - Create output directories
   - Verify data stream

2. **MVC Calibration** (~2 minutes)
   - Maximum voluntary contraction test
   - Establishes baseline for normalization

3. **Data Collection** (~45-60 minutes)
   - 120 randomized trials (40 × 3 classes)
   - Color-coded prompts for each gesture
   - Random noise gesture selection
   - Brief rest between trials

4. **Output**
   ```
   emg_data/
   ├── mvc_value.txt
   ├── label_0_rest/        (40 samples)
   ├── label_1_signal/      (40 samples)
   └── label_2_noise/       (40 samples)
   ```

## Next Steps

### For Machine Learning Pipeline

The Jupyter notebook will need updates to handle three classes:

1. **Data Loading**
   - Add loader for `label_2_noise` directory
   - Update label mapping (0=Rest, 1=Signal, 2=Noise)

2. **Visualization**
   - Add yellow color for Noise class plots
   - Update statistics to include all three classes

3. **Model Training**
   - SVM naturally handles multi-class classification
   - Update confusion matrix to show 3×3 grid
   - Add noise class to performance metrics

4. **Evaluation**
   - Monitor Rest vs Signal distinction (primary goal)
   - Monitor Noise rejection capabilities
   - Analyze misclassifications between classes

### For ESP32 Firmware

Optional enhancements for real-time gesture recognition:

1. **State Machine with Debouncing**
   - Implement minimum hold time for signals
   - Add hysteresis to prevent flickering
   - Filter out brief noise gestures

2. **Confidence Thresholds**
   - Set minimum confidence for signal activation
   - Reject low-confidence predictions
   - Provide visual feedback on confidence

## Backward Compatibility

⚠️ **Important:** This upgrade changes the data format and structure.

- Old datasets (2-class, 25 samples) are still valid
- New datasets (3-class, 40 samples) are NOT compatible with old code
- Update your Jupyter notebook to handle the new structure

## Testing Results

All verification tests passed:

- ✅ Syntax validation
- ✅ Module imports
- ✅ Function signatures
- ✅ Trial randomization logic
- ✅ Color-coded output
- ✅ Directory creation
- ✅ Configuration parameters
- ✅ Noise gesture definitions

## Time Estimates

| Task | Before | After |
|------|--------|-------|
| MVC Calibration | ~2 min | ~2 min |
| Data Collection | 20-30 min | 45-60 min |
| **Total** | **~25-35 min** | **~50-65 min** |

## Questions?

If you encounter any issues:

1. Verify colorama is installed: `pip install colorama`
2. Check serial port connection
3. Ensure ESP32 firmware is running
4. Review the console output for error messages

---

**Upgrade completed:** October 2025  
**Author:** Carl Vincent Kho  
**Course:** CS156 - Machine Learning
