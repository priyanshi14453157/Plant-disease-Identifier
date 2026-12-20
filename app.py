"""
Plant Disease Detection System — Lightweight Portfolio Edition
================================================================
Runs with zero pre-trained model files.
Upload any leaf image → instant colour/texture analysis → disease diagnosis.
"""

import io
import numpy as np
import streamlit as st
from PIL import Image, ImageDraw

from classifier import predict, get_feature_labels, DISEASES

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Plant Disease Detection",
    page_icon="🌿",
    layout="wide",
)

# ── Custom CSS — dark neon-green theme ───────────────────────────────────────
st.markdown("""
<style>
    /* ── Global background ── */
    .stApp, .main, [data-testid="stAppViewContainer"] {
        background: #0a0f0a !important;
        color: #d4f5d4 !important;
    }
    [data-testid="stHeader"] { background: transparent !important; }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: #0d150d !important;
        border-right: 1px solid #1a3d1a !important;
    }
    [data-testid="stSidebar"] * { color: #9edc9e !important; }
    [data-testid="stSidebar"] h3 { color: #39ff6e !important; }
    [data-testid="stSidebar"] table td,
    [data-testid="stSidebar"] table th { color: #9edc9e !important; border-color: #1a3d1a !important; }

    /* ── Typography ── */
    h1, h2, h3, h4, h5, h6,
    .hero-title { color: #39ff6e !important; }
    p, li, span, label { color: #c8ecc8 !important; }
    strong { color: #39ff6e !important; }

    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        text-shadow: 0 0 18px #39ff6e88, 0 0 40px #39ff6e44;
        margin-bottom: 0;
    }
    .hero-sub {
        font-size: 1.0rem;
        color: #6dbf6d !important;
        margin-top: 0.3rem;
        margin-bottom: 1.8rem;
    }

    /* ── Divider ── */
    hr { border-color: #1a3d1a !important; }

    /* ── Metric widgets ── */
    [data-testid="stMetric"] {
        background: #0d1a0d;
        border: 1px solid #1e4d1e;
        border-radius: 10px;
        padding: 0.8rem 1rem;
    }
    [data-testid="stMetricLabel"] { color: #6dbf6d !important; font-size: 0.78rem !important; }
    [data-testid="stMetricValue"] { color: #39ff6e !important; font-size: 1.5rem !important; }

    /* ── File uploader ── */
    [data-testid="stFileUploader"] {
        background: #0d1a0d !important;
        border: 1.5px dashed #2a6b2a !important;
        border-radius: 12px !important;
        padding: 1rem !important;
    }
    [data-testid="stFileUploader"] * { color: #6dbf6d !important; }
    [data-testid="stFileUploadDropzone"]:hover { border-color: #39ff6e !important; }

    /* ── Selectbox ── */
    [data-testid="stSelectbox"] > div > div {
        background: #0d1a0d !important;
        border: 1px solid #2a6b2a !important;
        border-radius: 8px !important;
        color: #c8ecc8 !important;
    }

    /* ── Progress bars ── */
    [data-testid="stProgressBar"] > div { background: #0d1a0d !important; border-radius: 99px !important; }
    [data-testid="stProgressBar"] > div > div { background: #39ff6e !important; border-radius: 99px !important; }

    /* ── Alert / info / success / error boxes ── */
    [data-testid="stAlert"] {
        border-radius: 10px !important;
        border-left-width: 3px !important;
    }
    /* success → neon green */
    [data-testid="stAlert"][data-baseweb="notification"][kind="positive"],
    div[data-testid="stAlert"].st-success {
        background: #0a1f0a !important;
        border-left-color: #39ff6e !important;
    }
    /* error → red neon */
    [data-testid="stAlert"][kind="negative"] {
        background: #1a0808 !important;
        border-left-color: #ff4444 !important;
    }
    /* info → teal neon */
    [data-testid="stAlert"][kind="info"] {
        background: #081818 !important;
        border-left-color: #00e5cc !important;
    }

    /* ── Spinner ── */
    [data-testid="stSpinner"] * { color: #39ff6e !important; }

    /* ── Image caption ── */
    [data-testid="stImageCaption"] { color: #4d8f4d !important; font-size: 0.75rem !important; }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: #0a0f0a; }
    ::-webkit-scrollbar-thumb { background: #2a6b2a; border-radius: 99px; }

    /* ── Feature label ── */
    .feature-label { font-size: 0.82rem; color: #6dbf6d !important; }
    .feature-bar-wrap { margin-bottom: 0.5rem; }

    /* ── Section headers (####) ── */
    h4 { color: #39ff6e !important; letter-spacing: 0.3px; border-bottom: 1px solid #1a3d1a; padding-bottom: 0.3rem; }

    /* ── Footer text ── */
    .footer-text { color: #2d6b2d !important; font-size: 11px; text-align: center; }
</style>
""", unsafe_allow_html=True)

# ── Synthetic demo images ─────────────────────────────────────────────────────
def _make_demo_leaf(base_color: tuple[int,int,int],
                    spot_color: tuple[int,int,int] | None,
                    n_spots: int = 0,
                    label: str = "") -> Image.Image:
    """Generate a simple 256×256 synthetic leaf for demo purposes."""
    rng = np.random.default_rng(hash(label) % (2**32))
    img = Image.new("RGB", (256, 256), (230, 245, 230))
    draw = ImageDraw.Draw(img)
    # leaf body (ellipse)
    draw.ellipse([20, 10, 236, 246], fill=base_color)
    # midrib
    draw.line([(128, 10), (128, 246)], fill=(int(base_color[0]*0.7),
                                              int(base_color[1]*0.7),
                                              int(base_color[2]*0.7)), width=4)
    # spots
    if spot_color and n_spots > 0:
        for _ in range(n_spots):
            x = int(rng.integers(40, 216))
            y = int(rng.integers(30, 226))
            r = int(rng.integers(8, 22))
            draw.ellipse([x-r, y-r, x+r, y+r], fill=spot_color)
    return img

DEMO_IMAGES = {
    "🌿 Healthy Leaf":           _make_demo_leaf((60, 160, 60),   None,              0,  "healthy"),
    "🟤 Early Blight":           _make_demo_leaf((50, 130, 50),   (110, 65, 20),    12,  "early_blight"),
    "⬜ Powdery Mildew":         _make_demo_leaf((80, 170, 80),   (230, 230, 220),  18,  "powdery_mildew"),
    "🔴 Bacterial Spot":         _make_demo_leaf((55, 145, 55),   (160, 40, 40),    15,  "bacterial_spot"),
    "🟡 Citrus Greening (HLB)":  _make_demo_leaf((185, 195, 60),  (230, 220, 50),    8,  "citrus_hlb"),
}

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<p class="hero-title">🌿 Plant Disease Detection</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="hero-sub">Upload a leaf photo — extracts colour &amp; texture features '
    'and identifies the most likely disease with treatment recommendations.</p>',
    unsafe_allow_html=True,
)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ℹ️ How it works")
    st.markdown("""
The classifier extracts a **6-dimensional feature vector** from each image:

| Feature | Meaning |
|---|---|
| Mean Hue | Dominant colour tone |
| Saturation | Colour richness |
| Brightness | Overall lightness |
| Brown Ratio | Fraction of brown pixels |
| Bright Ratio | Fraction of white/pale pixels |
| Dark Ratio | Fraction of very dark pixels |

It then computes **nearest-centroid distance** against 7 pre-calibrated disease profiles and converts distances to confidence scores.

**No model file. No training data. Runs instantly.**
""")
    st.divider()
    st.markdown("### 🌱 Supported Conditions")
    for name, info in DISEASES.items():
        st.markdown(f"{info['emoji']} {name}")

# ── Input section ─────────────────────────────────────────────────────────────
col_upload, col_demo = st.columns([3, 2], gap="large")

with col_upload:
    st.markdown("#### 📂 Upload a Leaf Image")
    uploaded_file = st.file_uploader(
        "JPG, PNG or WEBP — any resolution",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed",
    )

with col_demo:
    st.markdown("#### 🧪 Try a Demo Image")
    demo_choice = st.selectbox(
        "Demo images",
        options=["— select —"] + list(DEMO_IMAGES.keys()),
        label_visibility="collapsed",
    )

# Determine active image
active_image: Image.Image | None = None
image_source = ""

if uploaded_file is not None:
    active_image = Image.open(uploaded_file).convert("RGB")
    image_source = uploaded_file.name
elif demo_choice != "— select —":
    active_image = DEMO_IMAGES[demo_choice].convert("RGB")
    image_source = demo_choice

# ── Results ───────────────────────────────────────────────────────────────────
if active_image is None:
    st.markdown(
        "<div style='margin-top:2rem;padding:1.4rem 1.6rem;"
        "background:#0d1a0d;border:1px dashed #2a6b2a;border-radius:12px;"
        "color:#6dbf6d;font-size:0.95rem;text-align:center;'>"
        "⬆️ &nbsp; Upload a leaf image or pick a demo image above to get started."
        "</div>",
        unsafe_allow_html=True,
    )
    st.stop()

st.divider()

left, right = st.columns([1, 2], gap="large")

# Left — image preview
with left:
    st.image(active_image, caption=image_source, use_container_width=True)

# Right — predictions
with right:
    with st.spinner("Analysing leaf..."):
        results = predict(active_image, top_k=3)

    top_name, top_conf, top_info = results[0]

    # ── Primary result card ────────────────────────────────────────────────
    severity_lower = top_info["severity"].lower().replace("–", "-").replace(" ", "_")
    sev_class = "severity-none" if "none" in severity_lower else \
                "severity-mild" if "mild" in severity_lower else \
                "severity-severe" if "severe" in severity_lower else \
                "severity-moderate"

    is_healthy = top_info["severity"] == "None"
    if is_healthy:
        st.success(f"### {top_info['emoji']} {top_name}")
    else:
        st.error(f"### {top_info['emoji']} {top_name}")

    col_conf, col_sev = st.columns(2)
    with col_conf:
        st.metric("Confidence", f"{top_conf:.1f}%")
    with col_sev:
        st.metric("Severity", top_info["severity"])

    st.markdown(f"**Description:** {top_info['description']}")

    if is_healthy:
        st.success(f"💚 **Status:** {top_info['treatment']}")
    else:
        st.markdown("---")
        st.markdown(f"💊 **Recommended Treatment**")
        st.info(top_info["treatment"])

# ── Feature vector breakdown ──────────────────────────────────────────────────
st.divider()
feat_col, alt_col = st.columns([1, 1], gap="large")

with feat_col:
    st.markdown("#### 📊 Feature Analysis")
    from classifier import _extract_features
    feats = _extract_features(active_image)
    labels = get_feature_labels()
    for name, val in zip(labels, feats):
        pct = int(min(val, 1.0) * 100)
        st.markdown(f"<div class='feature-bar-wrap'>"
                    f"<span class='feature-label'>{name}</span></div>",
                    unsafe_allow_html=True)
        st.progress(pct, text=f"{val:.3f}")

with alt_col:
    st.markdown("#### 🔢 Top 3 Predictions")
    for rank, (name, conf, info) in enumerate(results):
        rank_label = ["🥇", "🥈", "🥉"][rank]
        bar_color = "🟩" if info["severity"] == "None" else ("🟥" if rank == 0 else "🟨")
        with st.container():
            st.markdown(
                f"**{rank_label} {info['emoji']} {name}**  \n"
                f"Confidence: **{conf:.1f}%** &nbsp;|&nbsp; Severity: *{info['severity']}*"
            )
            st.progress(int(conf))

    if top_conf < 55:
        st.warning(
            "⚠️ Low confidence — the image may be unclear, non-leaf content, "
            "or a condition not in the current catalogue. Try a clearer, well-lit photo."
        )

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.markdown(
    "<p class='footer-text'>"
    "🌿 Plant Disease Detection &nbsp;·&nbsp; Colour &amp; Texture Analysis &nbsp;·&nbsp; "
    "Built with Python &amp; Streamlit"
    "</p>",
    unsafe_allow_html=True,
)
