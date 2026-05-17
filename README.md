# DeepTrace: An AI-Integrated Deep Learning Approach to Multimodal Deepfake Detection in Images, Audio, Video, Livestream, and Live Interviews

### B.Tech Computer Science & Engineering Final Year Thesis Project
**Project Creators:**
* **Ishita Singh**
* **P. Bhavani**

---

## 🌟 Executive Summary

**DeepTrace** is a state-of-the-art cyber-forensics platform developed for real-time deepfake analysis. Modern AI generators (GANs and Diffusion Models) produce highly realistic deepfakes, leaving subtle artifacts that bypass human perception. DeepTrace intercepts these threats by executing three parallel analysis streams:
1. **Spatial RGB Stream ($P_1$):** Captures high-frequency noise discrepancies and face boundary blending artifacts.
2. **Temporal Optical Flow Stream ($P_2$):** Computes Farneback/Lucas-Kanade motion vectors to trace lip-movement lags and frame jitters.
3. **Structural Edge Stream ($P_3$):** Convolves face chips with custom **3x3 Frenchen Masks** to examine edge continuity and catch artificial smoothing overlays.

To synthesize these distinct modalities, DeepTrace executes a **Mamdani Fuzzy Inference System (Decision Fusion)**, converting crisp probability values into linguistic variables (`LOW`, `MEDIUM`, `HIGH`), applying academic fuzzy rules, and defuzzifying to yield a final definitive threat score.

---

## 📂 System Project Structure

```text
deeptrace/
│
├── backend/
│   ├── ai_models/
│   │   ├── __init__.py
│   │   ├── face_extractor.py       # Module 2: OpenCV Haar-Cascade localization, crop, resize
│   │   ├── spatial_analyzer.py     # Module 3: Spatial Feature Stream (RGB Domain Analysis)
│   │   ├── temporal_analyzer.py    # Module 4: Temporal Feature Stream (Optical Flow Analysis)
│   │   ├── structural_analyzer.py  # Module 5: Structural Feature Stream (3x3 Frenchen Mask)
│   │   ├── fuzzy_fusion.py         # Module 6: Fuzzy Inference System (Low, Med, High Rules)
│   │   └── video_aggregator.py     # Module 7: Video Level Aggregation (Frame-level Window)
│   │
│   ├── datasets/
│   │   ├── __init__.py
│   │   └── dataset_registry.py     # Reference panel for FaceForensics++ & Celeb-DF v2
│   │
│   ├── static/                     # Module 8: Single-Page Premium Cyberpunk Dashboard
│   │   ├── index.html              # Futuristic dark-theme glassmorphism interface
│   │   ├── style.css               # Neon indicators, custom sliders, gauges, layout
│   │   └── app.js                  # Webcam loop, WebSocket events, Chart.js managers
│   │
│   ├── uploads/                    # Temporary uploaded media folder (auto-cleaned)
│   └── main.py                     # Consolidated FastAPI Core Server Gateway
│
├── start_deeptrace.py              # Automated VS Code one-click execution script
├── requirements.txt                # Python scientific dependencies list
└── README.md                       # High-quality thesis manual (This document)
```

---

## ⚙️ Core Technical Modules

### MODULE 1 — DATA ACQUISITION MODULE
* **Description:** Collects raw media feeds. Supports REST Multipart Uploads for Images, Videos, and Audios, and handles real-time video streaming from webcams using full-duplex WebSockets.

### MODULE 2 — PREPROCESSING & FACE LOCALIZATION MODULE
* **Description:** Decodes frames and uses an OpenCV Frontal Face Haar Cascade to localize facial coordinates. The primary face is cropped with pad margins and resized to a normalized shape of $224 \times 224 \times 3$ pixels.

### MODULE 3 — SPATIAL FEATURE STREAM (RGB DOMAIN ANALYSIS)
* **Description:** Analyzes facial color channels. Measures localized color covariance channel misalignment (chromatic aberration) and applies a 2D Laplacian operator to compute high-frequency noise variance.
* **Math Formula (Laplacian Variance):**
  $$\sigma^2 = \sum_{(x,y)} (L(x,y) - \mu_L)^2, \quad \text{where } L = \Delta f$$
  *Artificial smoothing reduces variance $\sigma^2$, while GAN texture grids create anomalous local spikes.*

### MODULE 4 — TEMPORAL FEATURE STREAM (OPTICAL FLOW ANALYSIS)
* **Description:** Performs frame-to-frame motion vector analysis using OpenCV Farneback Dense Optical Flow. Evaluates velocity gradients inside the lower 35% lip bounding box relative to head movements to pinpoint mechanical lip-sync anomalies.

### MODULE 5 — STRUCTURAL FEATURE STREAM (EDGE-BASED ANALYSIS)
* **Description:** Applies a custom **3x3 Frenchen Mask** convolution filter to capture edge map magnitude. Evaluates edge segment continuity and flags small, disjointed broken edges resulting from generative facial boundary overlays.
* **3x3 Frenchen Masks:**
  $$K_H = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix}, \quad K_V = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}, \quad M(x,y) = \sqrt{(I*K_H)^2 + (I*K_V)^2}$$

### MODULE 6 — FUZZY INFERENCE SYSTEM (DECISION FUSION MODULE)
* **Description:** Converts crisp inputs $P_1$, $P_2$, $P_3$ into fuzzy memberships using triangular functions. Rules are evaluated, and the overall probability is defuzzified using the Centroid Weighted-Average method:
  $$P_{Fused} = \frac{\sum_{i=1}^5 \mu_{Rule_i} \cdot C_{Rule_i}}{\sum_{i=1}^5 \mu_{Rule_i}}$$
  *Centroids defined as:* $C_{LOW} = 0.15, \quad C_{MED} = 0.50, \quad C_{HIGH} = 0.88$.

### MODULE 7 — VIDEO LEVEL AGGREGATION MODULE
* **Description:** Evaluates a rolling sliding window of frame probabilities (size $N=30$) to make a final aggregated determination.
* **Math Formula:**
  $$P_{Aggregated} = \alpha \cdot \text{Mean}(P_{Fused}) + (1 - \alpha) \cdot \text{Max}(P_{Fused}) \quad (\alpha = 0.6)$$
  *If $P_{Aggregated} \ge 0.50 \rightarrow$ **DEEPFAKE**, else **REAL**.*

### MODULE 8 — REAL-TIME MONITORING AND DISPLAY MODULE
* **Description:** A stunning, glassmorphic dark-theme cyberpunk dashboard containing circular threat gauges, parallel channel meters, fired fuzzy rule bars, scrolling Chart.js waveforms, and academic dataset panels.

---

## ⚡ Execution Manual & VS Code Commands

### 1. Prerequisite Installations
Ensure you have Python 3.10+ installed on your system. 

Open the terminal in VS Code (`Ctrl + ~`) and navigate to the project directory:
```powershell
# Verify Python is installed and added to PATH
python --version
```

### 2. Dependency Installation
Execute this single command in the VS Code terminal to install all mandatory scientific dependencies:
```powershell
pip install -r requirements.txt
```
*(Optionally: If you want to use the PyTorch deep learning layouts, run `pip install torch torchvision` beforehand).*

### 3. Running the Unified System
Run the launch script. This launches the FastAPI backend gateway and automatically opens your default web browser straight to the interactive dashboard:
```powershell
python start_deeptrace.py
```

### 4. Live Webinar / Webcam Testing
1. In the browser dashboard, click the **"Live Webcam Monitor"** tab.
2. Click **"Initialize Camera Node"** and permit camera access.
3. Your live face stream will render instantly. A green bounding box will overlay your face confirming `REAL` biometric integrity.
4. Try clicking the **"forensic samples"** to view simulated adversarial attacks!

### 5. Media File Uploads
1. In the **"File Upload Scan"** tab, drag and drop any image, video, or audio file, or click to browse files on your laptop.
2. Select your file, click **"Start DeepTrace Scan"**, and view the fully defuzzified outcome metrics in real-time!
3. Alternatively, click any of the **Forensic Samples** (Real Interview, GAN Face Overlay, Voice Clone) to run immediate, fail-safe live demonstrations.
