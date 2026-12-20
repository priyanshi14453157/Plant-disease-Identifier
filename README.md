# 🌿 Plant Disease Detection System

A lightweight, **portfolio-ready** plant disease classifier that runs instantly with **zero model downloads and zero training data**.

## ✨ Highlights

| | Before | After (this version) |
|---|---|---|
| Dependencies | TensorFlow, Keras, pandas, seaborn, scikit-learn | Streamlit + Pillow + NumPy |
| Install size | ~2 GB | ~50 MB |
| Setup time | Download dataset → train for hours → run | `pip install -r requirements.txt` → run |
| Works offline | Only after full setup | Yes, immediately |
| Demo images | None (needs real dataset) | 5 built-in synthetic leaves |

## 📁 Project Structure

```
plant-disease-detection/
├── app.py            ← Streamlit web UI
├── classifier.py     ← Feature extraction + nearest-centroid classifier
├── requirements.txt  ← 3 lightweight dependencies
└── README.md
```

## 🚀 Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

That's it. No dataset, no model file, no GPU.

## 🤖 How the Classifier Works

Each leaf image is converted into a **6-dimensional feature vector**:

| Feature | What it captures |
|---|---|
| Mean Hue | Dominant colour tone (green → yellow → brown) |
| Saturation | Colour richness / vividness |
| Brightness | Overall lightness |
| Brown Ratio | Fraction of brown pixels (necrosis indicator) |
| Bright Ratio | Fraction of white/pale pixels (mildew indicator) |
| Dark Ratio | Fraction of very dark pixels (blight indicator) |

A **nearest-centroid classifier** then computes Euclidean distances to 7 hand-calibrated disease profiles and converts them to confidence scores via softmax-style normalisation.

## 🌱 Supported Conditions (7 classes)

| Condition | Severity | Pathogen |
|---|---|---|
| ✅ Healthy Leaf | None | — |
| 🟤 Early Blight | Moderate | *Alternaria solani* |
| ⚫ Late Blight | Severe | *Phytophthora infestans* |
| ⬜ Powdery Mildew | Mild–Moderate | *Erysiphe* spp. |
| 🔴 Bacterial Leaf Spot | Moderate–Severe | *Xanthomonas* spp. |
| 🟠 Leaf Rust | Moderate | *Puccinia* spp. |
| 🟡 Citrus Greening (HLB) | Severe — No Cure | *Candidatus Liberibacter* |

## 🖥️ App Features

- Upload any leaf image (JPG / PNG / WEBP)
- 5 built-in synthetic demo images — works without any real photos
- Primary diagnosis card with confidence %, severity badge, and treatment advice
- 6-feature breakdown with visual progress bars
- Top-3 ranked predictions
- Low-confidence warning when results are ambiguous
- Clean sidebar with methodology explanation
