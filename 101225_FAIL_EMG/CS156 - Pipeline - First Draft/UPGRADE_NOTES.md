# Data Collection Protocol Upgrade - Version 2.0

## Overview
This document describes the upgrade from a 2-class to a 3-class data collection system for the EMG Gesture Classification project.

## Key Changes

### 1. Increased Sample Size
- **Previous**: 25 samples per class (50 total)
- **Updated**: 40 samples per class (120 total)
- **Rationale**: More samples improve model generalization and robustness, especially for capturing the variability in the "Noise" class

### 2. Added "Noise" Class
- **New directory**: `label_2_noise`
- **Purpose**: Capture confounding gestures that are not intentional signals
- **Duration**: 3.0 seconds per sample (shorter than Rest/Signal)
- **Benefits**:
  - Reduces false positives in real-world usage
  - Makes the model more robust for on-bike deployment
  - Teaches the model to be more selective about what constitutes a valid signal

### 3. Color-Coded Terminal Output
Enhanced user experience with ANSI color codes:
- **BLUE**: Rest gestures (relaxed grip)
- **RED**: Signal gestures (wrist extension)
- **YELLOW**: Noise gestures (confounding movements)
- **GREEN**: Success messages and confirmations

### 4. Comprehensive Noise Gesture Library
Added 14 cyclist-specific noise gestures including:

**Obvious, Large Movements:**
- Shrug shoulders
- Turn head to check traffic (left/right)
- Cough
- Tense bicep
- Lift arm off table

**Subtle, Grip-Related Movements:**
- Grip handlebar tightly
- Simulate gear shifting
- False start signal (partial wrist extension)
- Adjust hand position
- Wiggle fingers
- Rotate wrist (throttle motion)
- Press down (braking motion)
- Clench fist

The script randomly selects from this list to ensure variety in the training data.

## Time Commitment
- **Previous**: ~30-45 minutes
- **Updated**: ~60-75 minutes
- The increased time is justified by the significantly more robust model

## Using the Upgraded Script

### Running the Script
```bash
cd "CS156 - Pipeline - First Draft"
python3 data_collector.py
```

### What to Expect
1. **Phase 1**: MVC calibration (5 seconds)
2. **Phase 2**: Randomized data collection
   - 120 trials total
   - Random order to prevent anticipation bias
   - Color-coded prompts for each gesture type
   - Specific instructions for each noise gesture

### Output Structure
```
emg_data/
├── label_0_rest/       # 40 Rest samples
├── label_1_signal/     # 40 Signal samples
├── label_2_noise/      # 40 Noise samples
└── mvc_value.txt       # MVC reference value
```

## Machine Learning Pipeline Updates

### Required Changes to Jupyter Notebook
When updating your analysis notebook, you'll need to:

1. **Data Loading**: Load from 3 directories instead of 2
2. **Labels**: Update to include label 2 (Noise)
3. **Feature Engineering**: No changes needed - same features work for all 3 classes
4. **Model Training**: SVM will automatically handle 3-class classification
5. **Evaluation**: Confusion matrix will be 3x3 instead of 2x2

### Expected Benefits
- Improved specificity: Model learns to reject ambiguous inputs
- Better real-world performance: Handles cyclist movements without false triggers
- More robust: Captures natural variability in all gesture types

## Next Steps for Real-World Deployment

### Recommended Enhancements
1. **Gesture Debouncing**: Implement state machine on ESP32 to smooth predictions
2. **Confidence Thresholding**: Only activate signal for high-confidence predictions
3. **Real-World Testing**: Collect data while actually cycling to capture motion artifacts

### Example Debouncing Logic (C++)
```cpp
const int DEBOUNCE_WINDOW = 20;
const int SIGNAL_THRESHOLD = 15;  // Need 15/20 "Signal" predictions

// Only change LED state when confidence threshold is met
if (signal_votes >= SIGNAL_THRESHOLD) {
    turn_signal_on();
}
```

## Version History
- **v1.0**: Initial 2-class system (Rest vs Signal, 25 samples each)
- **v2.0**: Upgraded 3-class system (Rest vs Signal vs Noise, 40 samples each)

## References
- Original protocol: `Kho2025_High-Fidelity-sEMG-Gesture-Classification.md`
- Assignment requirements: `README_ASSIGNMENT.md`
- Quick reference: `QUICK_REFERENCE.md`
