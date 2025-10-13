# CS156 Assignment - v2.0 (3-Class System)

## 📓 Main File

**`CS156_Assignment_Kho_FINAL.ipynb`** - Complete Jupyter Notebook for CS156 Pipeline Assignment (Updated for 3-Class Classification)

### Quick Start

```bash
# 1. Navigate to assignment folder
cd "CS156 - Pipeline - First Draft"

# 2. Open in Jupyter
jupyter notebook CS156_Assignment_Kho_FINAL.ipynb

# 3. Run all cells (Cell > Run All)
# 4. Export as PDF (File > Download as > PDF)
```

## 🆕 Version 2.0 Features

- **3-Class Classification:** Rest, Signal, and Noise gestures
- **120 Samples:** 40 per class for better generalization
- **3x3 Confusion Matrix:** Comprehensive evaluation
- **Next Steps Section:** Deployment guidance included

## 📋 Notebook Structure

### All 10 Required Sections ✅

1. **Data Explanation** - Personal sEMG signal archive with hardware details
2. **Data Loading** - Python code to load 120 EMG samples from 3 directories
3. **Preprocessing & Feature Engineering** - Normalization + 5 time-domain features with LaTeX
4. **Analysis Plan & Data Splits** - Stratified 80/20 train/test split
5. **Model Selection** - SVM with RBF kernel + mathematical foundations
6. **Training & Hyperparameter Tuning** - Grid search with 5-fold CV
7. **Predictions & Performance** - Test set evaluation with metrics for 3 classes
8. **Results Visualization** - 3x3 confusion matrix + feature space plots
9. **Executive Summary** - Pipeline diagram + key results
10. **References** - Complete academic & technical citations

### 28 Cells Total

- **15 Markdown cells** with LaTeX equations and explanations (including Next Steps)
- **13 Code cells** with executable Python code

## 🎯 Watson's Grading Criteria

✅ **ML Explanation**: Step-by-step justification throughout  
✅ **Code Quality**: Runnable, well-commented, includes visualizations  
✅ **Mathematical Rigor**: LaTeX equations for all features and model  
✅ **Flexibility**: References Kho2025 High-Fidelity Protocol (beyond class)

## 📐 Mathematical Formulas Included

All formulas properly typeset with LaTeX:

- **Normalization**: $x_{normalized} = \frac{x_{raw}}{MVC} \times 100\%$
- **MAV**: $\frac{1}{N} \sum_{n=1}^{N} |x[n]|$
- **RMS**: $\sqrt{\frac{1}{N} \sum_{n=1}^{N} x[n]^2}$
- **SD**: $\sqrt{\frac{1}{N} \sum_{n=1}^{N} (x[n] - \bar{x})^2}$
- **WL**: $\sum_{n=1}^{N-1} |x[n+1] - x[n]|$
- **ZC**: Mean-centered zero crossings
- **SVM optimization** and RBF kernel equations

## 📁 Data Folder Structure Required (v2.0)

```
emg_data/
├── label_0_rest/
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (40 files total)
├── label_1_signal/
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (40 files total)
├── label_2_noise/        ← NEW in v2.0
│   ├── sample_001.txt
│   ├── sample_002.txt
│   └── ... (40 files total)
├── mvc_value.txt
└── pause_log.txt          ← NEW in v2.0
```

Each `.txt` file contains one ADC value per line (~270-495 lines per file depending on gesture duration).

## 🔬 References Included

### Academic Sources
- Phinyomark et al. (2012) - Feature engineering
- Oskoei & Hu (2007) - EMG control systems
- Hermens et al. (2000) - SENIAM electrode placement

### Technical Documentation
- ESP32 Technical Reference
- AD8232 Datasheet
- PlatformIO Documentation

### Personal Protocol
- **Kho2025_High-Fidelity-sEMG-Gesture-Classification.md** (576-line SOP)
- Watson office hours transcript
- CS156 assignment requirements

## 🚀 Updated Workflow (v2.0)

1. ✅ Open notebook in Jupyter
2. ✅ Ensure `emg_data/` folder is ready
3. 🔄 Collect 120 EMG samples (40 Rest + 40 Signal + 40 Noise) - ~60 minutes
   - Use pause feature ('p' + ENTER) to take breaks
   - Follow color-coded prompts
4. 🔄 Run all notebook cells
5. 🔄 Verify model performance (expect 85-95% accuracy with 3 classes)
6. 🔄 Review 3x3 confusion matrix
7. 🔄 Export as PDF
8. 🔄 Submit assignment

## 📝 Notes

- Notebook follows Watson's evaluation criteria from `evaluation_example_assignment.md`
- Code is executable and ready to run
- All LaTeX formulas render properly in Jupyter
- Citations link to actual files in repository
- Hardware context (PlatformIO) acknowledged in methodology

---

**Status**: Ready for data collection and execution! 🎯
