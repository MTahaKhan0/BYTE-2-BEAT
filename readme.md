Here is the updated `README.md`. It incorporates your **Robust Training** (Noise Injection), **Fine-Tuning strategy**, **improved AUC scores** (0.92+), and the **calibrated risk thresholds**.

---

# Cardio-AI: Interpretable Early Detection of Myocardial Infarction via 1D-ResNet

> *A "First Principles" approach to Computational Cardiology.*

**Cardio-AI** is a deep learning system that detects 5 major cardiovascular pathologies (including Myocardial Infarction) from 12-lead ECG signals. Unlike "black box" predictors, it prioritizes **Clinical Interpretability** (via Grad-CAM) and **Robustness** (via Online Noise Injection), achieving a **Macro-AUC of 0.920** on the PTB-XL benchmark.

## 🏥 Project Overview

Cardiovascular disease remains the leading cause of death globally. While 12-lead ECGs are the standard diagnostic tool, interpretation is highly dependent on operator skill. This project aims to democratize expert-level diagnosis by building a model that:

* **Detects:** Identifies pathologies like Heart Attacks (MI) and Ischemia (STTC) with **>91% AUC**.
* **Explains:** Uses **Grad-CAM** to visualize *exactly* where in the heartbeat the anomaly occurred (e.g., highlighting the ST-segment vs. noise artifacts).
* **Prioritizes:** Uses a custom "Clinical Dashboard" with calibrated thresholds to stratify patients, preventing alarm fatigue while catching subtle high-risk cases.

## 🚀 Key Features & Methodologies

### 1. Geometric Deep Learning Architecture

We implemented a custom **1D-ResNet enhanced with Squeeze-and-Excitation (SE) Blocks**.

* **Why ResNet?** To allow deep feature extraction without vanishing gradients.
* **Why SE-Blocks?** To model channel dependencies. Clinically, Lead II is often more relevant than Lead aVR; the SE-Block allows the network to "attend" to specific diagnostic leads dynamically.

### 2. Robust Two-Stage Training Pipeline

We engineered a training process designed to handle real-world clinical noise:

* **Stage 1: Robust Warmup:** We implemented **Online Noise Injection** (Random Gaussian Noise + Amplitude Scaling) during training. This forces the model to ignore sensor artifacts (e.g., loose electrodes) and focus on true morphological features like ST-elevation.
* **Stage 2: Low-LR Fine-Tuning:** A secondary training phase with a slashed learning rate (`1e-4`) allowed the model to converge into a sharper local minimum, boosting test accuracy by ~1%.
* **Focal Loss:** Replaced standard CrossEntropy to handle class imbalance, boosting sensitivity for rare classes like Conduction Disturbance (CD).

### 3. Explainable AI (XAI)

We engineered a custom **1D Grad-CAM hook** that projects the specific gradients of the "Myocardial Infarction" class back onto the time domain.

* **Result:** The model correctly highlights the **Repolarization Phase (ST-Segment)** as the region of interest for infarction, aligning with standard cardiological guidelines.

## 📊 Performance Metrics (Test Set - Fold 10)

| Pathology | Description | ROC-AUC Score |
| --- | --- | --- |
| **MI** | Myocardial Infarction (Heart Attack) | **0.9120** |
| **HYP** | Hypertrophy (Structural thickening) | 0.8986 |
| **CD** | Conduction Disturbance | 0.9140 |
| **STTC** | ST/T-Wave Changes (Ischemia) | **0.9336** |
| **NORM** | Normal / Healthy | **0.9434** |
| **MACRO** | **Overall System Performance** | **0.9203** |

> **Note:** Achieved via a robust ResNet1d backbone with Squeeze-and-Excitation attention mechanisms.

## 💻 Installation & Usage

### 1. Environment Setup

```bash
# Clone the repository
git clone https://github.com/MTahaKhan0/BYTE-2-BEAT.git
cd BYTE-2-BEAT

# Install dependencies
# Conda Environment Setup

conda env create -f environment.yml
```


### 2. Data Acquisition

We use the **PTB-XL (v1.0.3)** dataset from PhysioNet. Run the included script to download and extract the required files automatically.

```bash
python download_data.py

```

### 3. Training

Run the training notebook. This will execute the **Robust Training** loop followed by **Fine-Tuning** and save the weights to `best_resnet1d_finetuned.pth`.

```bash
# Opens the main Jupyter Notebook
jupyter notebook CardioAI_Training.ipynb

```

### 4. Generate Clinical Report

To run the dashboard generator on a specific patient:

```python
generate_clinical_report(63, model, cam, save_path="Patient_63_Report.png")

```

## 🖼️ The Clinical Dashboard (Calibrated)

Our system uses calibrated risk thresholds (>40% High, >20% Moderate) to distinguish between True Pathology and Signal Noise.

**Case 1: The True Positive (Patient 63)**

* **Diagnosis:** Confirmed MI.
* **AI Score:** **48.78% (HIGH RISK)**.
* **Visual:** The Heatmap glows **Red/Yellow** over the T-waves, correctly identifying the ischemic repolarization abnormality.

**Case 2: The "Noisy" Negative (Patient 2400)**

* **Diagnosis:** Healthy (but with signal artifacts/PVCs).
* **AI Score:** **27.07% (MODERATE RISK)**.
* **Outcome:** The robust model successfully distinguishes this artifact from a true heart attack, assigning it a significantly lower risk score than the true patient (27% vs 49%).

## 📜 Citations & Acknowledgements

* **Dataset:** Wagner, P., et al. (2020). PTB-XL, a large publicly available electrocardiography dataset. *Scientific Data*. DOI: 10.1038/s41597-020-0495-6
* **Methodology:** He, K., et al. (2016). Deep Residual Learning for Image Recognition. *CVPR*.
* **Loss Function:** Lin, T., et al. (2017). Focal Loss for Dense Object Detection. *ICCV*.