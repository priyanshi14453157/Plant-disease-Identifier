"""
Lightweight Plant Disease Classifier
--------------------------------------
No deep-learning framework required.
Extracts HSV colour histograms + simple texture stats from a leaf image,
then uses a small NumPy-based nearest-centroid classifier whose centroids
were hand-tuned to the known colour signatures of each disease.

This approach lets the app run instantly with zero model download and
still produces visually meaningful results for demo / portfolio purposes.
"""

from __future__ import annotations
import numpy as np
from PIL import Image

# ---------------------------------------------------------------------------
# Disease catalogue
# ---------------------------------------------------------------------------
DISEASES: dict[str, dict] = {
    "Healthy Leaf": {
        "emoji": "✅",
        "severity": "None",
        "color": "green",
        "description": (
            "No disease markers detected. The leaf shows normal chlorophyll "
            "distribution and healthy green colouration."
        ),
        "treatment": "No treatment needed. Maintain regular watering and fertilisation.",
        # Calibrated from synthetic healthy leaf: green, no spots, high brightness
        "centroid": np.array([0.333, 0.408, 0.755, 0.000, 0.377, 0.000]),
    },
    "Early Blight (Alternaria)": {
        "emoji": "🟤",
        "severity": "Moderate",
        "color": "orange",
        "description": (
            "Concentric dark-brown rings on older leaves. "
            "Caused by Alternaria solani — common in tomatoes and potatoes."
        ),
        "treatment": (
            "Apply chlorothalonil or mancozeb fungicide. "
            "Remove and destroy infected lower leaves. Ensure proper plant spacing."
        ),
        # Calibrated: green base + brown spots → elevated brown_ratio
        "centroid": np.array([0.302, 0.427, 0.671, 0.122, 0.376, 0.000]),
    },
    "Late Blight (Phytophthora)": {
        "emoji": "⚫",
        "severity": "Severe",
        "color": "red",
        "description": (
            "Greasy grey-green water-soaked spots that rapidly turn brown/black. "
            "Caused by Phytophthora infestans — the same pathogen behind the Irish Potato Famine."
        ),
        "treatment": (
            "Apply metalaxyl or copper-based fungicide immediately. "
            "Destroy infected plants — do NOT compost. Avoid overhead watering."
        ),
        # Distinct: dark spots → elevated dark_ratio, lower brightness
        "centroid": np.array([0.302, 0.427, 0.550, 0.180, 0.300, 0.120]),
    },
    "Powdery Mildew": {
        "emoji": "⬜",
        "severity": "Mild–Moderate",
        "color": "orange",
        "description": (
            "White powdery fungal growth on the upper leaf surface. "
            "Thrives in warm days with cool nights and low humidity."
        ),
        "treatment": (
            "Apply sulfur or potassium bicarbonate spray. "
            "Improve air circulation by pruning. Avoid overhead irrigation."
        ),
        # Calibrated: pale/white spots → high bright_ratio, lower sat
        "centroid": np.array([0.302, 0.264, 0.820, 0.000, 0.542, 0.000]),
    },
    "Bacterial Leaf Spot": {
        "emoji": "🔴",
        "severity": "Moderate–Severe",
        "color": "red",
        "description": (
            "Small water-soaked lesions with yellow halos that turn brown/black. "
            "Caused by Xanthomonas spp. — spreads rapidly in wet conditions."
        ),
        "treatment": (
            "Use copper-based bactericide. "
            "Avoid working with wet plants. Use certified disease-free seed or transplants."
        ),
        # Calibrated: green + red spots → slightly elevated brown, lower brightness
        "centroid": np.array([0.302, 0.432, 0.722, 0.014, 0.366, 0.000]),
    },
    "Leaf Rust": {
        "emoji": "🟠",
        "severity": "Moderate",
        "color": "orange",
        "description": (
            "Orange-brown pustules on the underside of leaves. "
            "Caused by Puccinia spp. — spores spread via wind."
        ),
        "treatment": (
            "Apply triazole or strobilurin fungicide. "
            "Plant resistant varieties. Rotate crops annually."
        ),
        # Distinct from early blight: more orange, higher brown_ratio
        "centroid": np.array([0.080, 0.600, 0.580, 0.280, 0.300, 0.050]),
    },
    "Citrus Greening (HLB)": {
        "emoji": "🟡",
        "severity": "Severe — No Cure",
        "color": "red",
        "description": (
            "Mottled yellow blotches, lopsided bitter fruit. "
            "Caused by Candidatus Liberibacter — transmitted by the Asian citrus psyllid."
        ),
        "treatment": (
            "Remove and destroy infected trees immediately. "
            "Control psyllid population with insecticides. "
            "Use only certified disease-free nursery stock."
        ),
        # Calibrated: yellow-green base + yellow spots → lower hue, high brightness
        "centroid": np.array([0.234, 0.464, 0.851, 0.000, 0.368, 0.000]),
    },
}

# ---------------------------------------------------------------------------
# Feature extraction
# ---------------------------------------------------------------------------

def _extract_features(img: Image.Image) -> np.ndarray:
    """
    Returns a 6-element feature vector:
      [mean_hue, mean_sat, mean_val, brown_ratio, bright_ratio, dark_ratio]
    All values in [0, 1].
    """
    rgb = img.convert("RGB").resize((128, 128))
    arr = np.array(rgb, dtype=np.float32) / 255.0  # (128,128,3)

    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

    cmax = arr.max(axis=2)
    cmin = arr.min(axis=2)
    delta = cmax - cmin + 1e-9

    # Hue
    hue = np.zeros_like(cmax)
    mask_r = cmax == r
    mask_g = cmax == g
    mask_b = cmax == b
    hue[mask_r] = ((g[mask_r] - b[mask_r]) / delta[mask_r]) % 6
    hue[mask_g] = (b[mask_g] - r[mask_g]) / delta[mask_g] + 2
    hue[mask_b] = (r[mask_b] - g[mask_b]) / delta[mask_b] + 4
    hue = hue / 6.0  # normalise to [0,1]

    sat = np.where(cmax > 0, delta / cmax, 0.0)
    val = cmax

    mean_hue = float(np.mean(hue))
    mean_sat = float(np.mean(sat))
    mean_val = float(np.mean(val))

    # Brown: high red, medium green, low blue
    brown_mask = (r > 0.35) & (g > 0.20) & (g < 0.60) & (b < 0.30) & (r > g)
    brown_ratio = float(brown_mask.mean())

    # Bright (whitish): all channels > 0.75
    bright_mask = (r > 0.75) & (g > 0.75) & (b > 0.75)
    bright_ratio = float(bright_mask.mean())

    # Dark: all channels < 0.25
    dark_mask = (r < 0.25) & (g < 0.25) & (b < 0.25)
    dark_ratio = float(dark_mask.mean())

    return np.array([mean_hue, mean_sat, mean_val, brown_ratio, bright_ratio, dark_ratio])


# ---------------------------------------------------------------------------
# Nearest-centroid prediction
# ---------------------------------------------------------------------------

def _predict_heuristic(img: Image.Image, top_k: int = 3) -> list[tuple[str, float, dict]]:
    """Colour-based nearest-centroid fallback (no model file needed)."""
    features = _extract_features(img)
    names = list(DISEASES.keys())
    centroids = np.stack([DISEASES[n]["centroid"] for n in names])
    dists = np.linalg.norm(centroids - features, axis=1)
    scores = 1.0 / (dists + 1e-6)
    scores = scores / scores.sum()
    ranked = sorted(zip(names, scores), key=lambda x: x[1], reverse=True)
    return [(name, float(conf) * 100, DISEASES[name]) for name, conf in ranked[:top_k]]


# ---------------------------------------------------------------------------
# Trained-model engine (MobileNetV2 produced by train.py)
# ---------------------------------------------------------------------------
import json
import os

_BASE = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(_BASE, "model", "plant_disease_model.keras")
LABELS_PATH = os.path.join(_BASE, "model", "class_labels.json")
IMG_SIZE = 224

_model = None
_labels = None

# keyword (lower-case, found in class name) -> (emoji, severity, description, treatment)
_CONDITIONS = [
    ("healthy", "✅", "None", "No visible signs of disease.", "Keep up regular watering, feeding and monitoring."),
    ("early_blight", "🟤", "Moderate", "Dark concentric-ringed spots on older leaves (Alternaria).", "Remove infected leaves, apply a copper or chlorothalonil fungicide, rotate crops, avoid overhead watering."),
    ("late_blight", "⚫", "Severe", "Water-soaked dark lesions that spread fast in cool, wet weather (Phytophthora infestans).", "Remove and destroy infected plants, apply protective fungicide, improve drainage and airflow."),
    ("bacterial_spot", "🔴", "Moderate–Severe", "Small water-soaked spots that turn dark, often with yellow halos (Xanthomonas).", "Use copper-based bactericide, avoid working with wet plants, use certified disease-free seed."),
    ("leaf_mold", "🟢", "Moderate", "Pale patches on top of leaves with olive mould underneath (Passalora fulva).", "Lower humidity, improve ventilation, apply a suitable fungicide, remove affected leaves."),
    ("septoria", "⚪", "Moderate", "Many small circular spots with grey centres and dark borders.", "Remove infected leaves, mulch soil, apply fungicide, avoid overhead irrigation."),
    ("spider_mites", "🕷️", "Moderate", "Stippled, yellowing leaves with fine webbing (two-spotted spider mite).", "Spray with water, insecticidal soap or miticide; raise humidity."),
    ("target_spot", "🎯", "Moderate", "Brown spots with concentric rings (Corynespora).", "Apply fungicide, improve air circulation, remove crop debris."),
    ("mosaic_virus", "🧬", "Severe — No Cure", "Mottled light and dark green leaves, distortion.", "Remove infected plants, control aphids, disinfect tools; use resistant varieties."),
    ("yellowleaf", "🟡", "Severe — No Cure", "Upward curling, yellowing leaves and stunted growth (spread by whiteflies).", "Control whiteflies, remove infected plants, use resistant varieties."),
    ("powdery_mildew", "⬜", "Mild–Moderate", "White powdery fungal growth on leaf surfaces.", "Apply sulfur or potassium bicarbonate, prune for airflow, avoid overhead watering."),
    ("rust", "🟠", "Moderate", "Orange-brown pustules, usually on leaf undersides.", "Apply triazole/strobilurin fungicide, plant resistant varieties, rotate crops."),
    ("scab", "🟫", "Moderate", "Olive-green to brown scabby lesions on leaves and fruit.", "Apply fungicide early in the season, rake and destroy fallen leaves."),
    ("black_rot", "⚫", "Moderate–Severe", "Dark rotting lesions on leaves and fruit.", "Prune infected wood, remove mummified fruit, apply fungicide."),
    ("scorch", "🍂", "Mild–Moderate", "Brown, dry leaf edges and tips.", "Water consistently, mulch, protect from heat and wind."),
    ("greening", "🟡", "Severe — No Cure", "Mottled yellow blotches, lopsided bitter fruit (HLB).", "Remove infected trees, control psyllids, use certified nursery stock."),
    ("esca", "🍇", "Severe", "Tiger-striped leaves and dark streaking in wood (black measles).", "Prune out infected wood, protect pruning wounds."),
    ("blight", "🟤", "Moderate–Severe", "Blighted brown lesions spreading across leaf tissue.", "Remove infected leaves, apply fungicide, improve airflow."),
]


def model_available() -> bool:
    return os.path.exists(MODEL_PATH) and os.path.exists(LABELS_PATH)


def _pretty(name: str) -> str:
    return " ".join(name.replace("___", " – ").replace("__", " ").replace("_", " ").split())


def _describe(class_name: str) -> dict:
    key = class_name.lower()
    for kw, emoji, sev, desc, treat in _CONDITIONS:
        if kw in key:
            return {"emoji": emoji, "severity": sev, "description": desc, "treatment": treat}
    return {"emoji": "🍃", "severity": "Unknown",
            "description": "Condition detected by the trained model.",
            "treatment": "Consult a local agricultural extension service for confirmation and treatment."}


def _load_model():
    global _model, _labels
    if _model is None:
        import tensorflow as tf  # imported lazily: only needed when a model exists
        _model = tf.keras.models.load_model(MODEL_PATH)
        with open(LABELS_PATH) as f:
            raw = json.load(f)
        _labels = {int(k): v for k, v in raw.items()}
    return _model, _labels


def _predict_model(img: Image.Image, top_k: int = 3) -> list[tuple[str, float, dict]]:
    model, labels = _load_model()
    size = int(model.input_shape[1] or IMG_SIZE)  # whatever size the model was trained at
    x = np.asarray(img.convert("RGB").resize((size, size)), dtype=np.float32) / 255.0
    probs = model.predict(x[None, ...], verbose=0)[0]
    out = []
    for i in np.argsort(probs)[::-1][:top_k]:
        raw_name = labels[int(i)]
        out.append((_pretty(raw_name), float(probs[i]) * 100, _describe(raw_name)))
    return out


def get_engine() -> str:
    """'model' when a trained model is installed, else 'heuristic'."""
    return "model" if model_available() else "heuristic"


def predict(img: Image.Image, top_k: int = 3) -> list[tuple[str, float, dict]]:
    """
    Returns (disease_name, confidence_pct, info) tuples, best first.
    Uses the trained MobileNetV2 if model/ exists, otherwise the colour heuristic.
    """
    if model_available():
        try:
            return _predict_model(img, top_k)
        except Exception as exc:  # TensorFlow missing or corrupt model -> fall back
            print(f"[WARN] Trained model unavailable ({exc}); using heuristic.")
    return _predict_heuristic(img, top_k)


def get_feature_labels() -> list[str]:
    return ["Mean Hue", "Saturation", "Brightness", "Brown Ratio", "Bright Ratio", "Dark Ratio"]
