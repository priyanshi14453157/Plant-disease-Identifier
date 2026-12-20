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
├── app.py            ← Home page
├── train.py          ← Train the MobileNetV2 model (optional)
├── ui.py             ← Shared theme, navbar, footer
├── pages/            ← Detect, How It Works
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

## 🧠 Use a real trained model (recommended for real photos)

Without a model the app runs in **demo mode** (hand-tuned colour heuristic — fine for the built-in demo leaves, unreliable on real photos).
To switch to a trained **MobileNetV2** classifier:

```bash
pip install -r requirements-train.txt

# 1. Download PlantVillage (https://www.kaggle.com/datasets/emmarex/plantdisease)
#    and extract so the class folders are in ./dataset/PlantVillage/PlantVillage/

# 2. Train
python train.py --fast      # quick (~5-10 min on CPU, good accuracy)
python train.py             # full: fine-tuning, best accuracy (~20-40 min on CPU)
#    Options: --img-size N  --data PATH  --epochs N  --finetune-epochs N  --max-per-class N

# 3. Run the app — it automatically detects model/plant_disease_model.keras
streamlit run app.py
```

`train.py` writes `model/plant_disease_model.keras` and `model/class_labels.json`.
The Detect page shows a badge telling you which engine is active. Delete the `model/` folder to go back to demo mode.
