"""
LeafAI — Detect page
"""
import numpy as np
import streamlit as st
from PIL import Image, ImageDraw

from classifier import predict, get_feature_labels, DISEASES, _extract_features

st.set_page_config(
    page_title="LeafAI — Detect",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS (shared base + detect-specific) ──────────────────────────────────────
st.markdown("""
<style>
html { scroll-behavior: smooth; }
.stApp, .main, [data-testid="stAppViewContainer"] {
    background: #0a0f0a !important; color: #d4f5d4 !important;
}
[data-testid="stHeader"],
[data-testid="stDecoration"]         { display: none !important; }
[data-testid="stMainBlockContainer"] { padding-top: 0 !important; }
[data-testid="stSidebar"]            { background: #0d150d !important; border-right: 1px solid #1a3d1a !important; }
[data-testid="stSidebar"] *          { color: #9edc9e !important; }
[data-testid="stSidebar"] h3         { color: #39ff6e !important; }

h1,h2,h3,h4,h5,h6 { color: #39ff6e !important; }
p, li, span, label { color: #c8ecc8 !important; }
strong             { color: #39ff6e !important; }
hr                 { border-color: #1a3d1a !important; }
::-webkit-scrollbar       { width: 6px; }
::-webkit-scrollbar-track { background: #0a0f0a; }
::-webkit-scrollbar-thumb { background: #2a6b2a; border-radius: 99px; }

h4 { color: #39ff6e !important; letter-spacing: .3px; border-bottom: 1px solid #1a3d1a; padding-bottom: .3rem; }
.feature-label    { font-size: .82rem; color: #6dbf6d !important; }
.feature-bar-wrap { margin-bottom: .5rem; }

[data-testid="stMetric"]      { background: #0d1a0d; border: 1px solid #1e4d1e; border-radius: 10px; padding: .8rem 1rem; }
[data-testid="stMetricLabel"] { color: #6dbf6d !important; font-size: .78rem !important; }
[data-testid="stMetricValue"] { color: #39ff6e !important; font-size: 1.5rem !important; }

[data-testid="stFileUploader"]              { background: #0d1a0d !important; border: 1.5px dashed #2a6b2a !important; border-radius: 12px !important; padding: 1rem !important; }
[data-testid="stFileUploader"] *            { color: #6dbf6d !important; }
[data-testid="stFileUploadDropzone"]:hover  { border-color: #39ff6e !important; }

[data-testid="stSelectbox"] > div > div     { background: #0d1a0d !important; border: 1px solid #2a6b2a !important; border-radius: 8px !important; color: #c8ecc8 !important; }

[data-testid="stProgressBar"] > div         { background: #0d1a0d !important; border-radius: 99px !important; }
[data-testid="stProgressBar"] > div > div   { background: #39ff6e !important; border-radius: 99px !important; }

[data-testid="stAlert"]                     { border-radius: 10px !important; border-left-width: 3px !important; }
[data-testid="stAlert"][kind="positive"]    { background: #0a1f0a !important; border-left-color: #39ff6e !important; }
[data-testid="stAlert"][kind="negative"]    { background: #1a0808 !important; border-left-color: #ff4444 !important; }
[data-testid="stAlert"][kind="info"]        { background: #081818 !important; border-left-color: #00e5cc !important; }

[data-testid="stSpinner"] *   { color: #39ff6e !important; }
[data-testid="stImageCaption"]{ color: #4d8f4d !important; font-size: .75rem !important; }

/* ── layout padding matches navbar ── */
[data-testid="stMainBlockContainer"] { padding-left: 2.4rem !important; padding-right: 2.4rem !important; }

/* ── navbar ── */
.navbar-wrap { display: flex; align-items: center; height: 58px; padding: 0; }
.navbar-brand { font-size: 1.08rem; font-weight: 800; white-space: nowrap; color: #39ff6e !important; text-shadow: 0 0 14px #39ff6e55; letter-spacing: -.3px; }
.navbar-brand .slash { color: #2a6b2a; margin: 0 .3rem; font-weight: 300; }
.navbar-brand .sub   { color: #6dbf6d; font-weight: 400; font-size: .82rem; }
[data-testid="stHorizontalBlock"] .stButton > button {
    background: transparent !important; border: none !important;
    color: #9edc9e !important; font-size: .84rem !important; font-weight: 500 !important;
    padding: .45rem .9rem !important; border-radius: 7px !important;
    height: 36px !important; transition: color .2s, background .2s !important; box-shadow: none !important;
}
[data-testid="stHorizontalBlock"] .stButton > button:hover { color: #39ff6e !important; background: #39ff6e09 !important; }
.nav-btn-active button { color: #39ff6e !important; border-bottom: 2px solid #39ff6e !important; border-radius: 0 !important; }
.nav-cta-btn a, .nav-cta-btn button {
    background: transparent !important; border: 1.5px solid #2a6b2a !important;
    border-radius: 8px !important; color: #39ff6e !important; font-weight: 600 !important;
    font-size: .84rem !important; padding: .38rem 1rem !important; height: 36px !important;
    transition: background .2s, border-color .2s, box-shadow .2s !important;
}
.nav-cta-btn a:hover, .nav-cta-btn button:hover { background: #39ff6e14 !important; border-color: #39ff6e !important; box-shadow: 0 0 16px #39ff6e44 !important; }
[data-testid="stHorizontalBlock"] [data-testid="stVerticalBlockBorderWrapper"] { padding: 0 !important; }
[data-testid="stHorizontalBlock"] { align-items: center !important; gap: .15rem !important; }

/* ── detect page header ── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(24px); }
    to   { opacity: 1; transform: translateY(0); }
}
.detect-header {
    text-align: center; padding: 2.8rem 2rem 1.6rem;
    border-bottom: 1px solid #1a3d1a; margin-bottom: 1.6rem;
    background: #060c06;
    animation: fadeUp .55s ease both;
}
.detect-label {
    font-size: .72rem; color: #39ff6e !important;
    letter-spacing: 2px; text-transform: uppercase; margin-bottom: .5rem; display: block;
}
.detect-title {
    font-size: clamp(1.6rem, 3vw, 2.2rem); font-weight: 900;
    color: #f0fff0 !important; letter-spacing: -1px; margin-bottom: .4rem;
}
.detect-sub { font-size: .9rem; color: #4d8f4d !important; }

/* ── input zone decorative cards ── */
.input-cards {
    display: grid; grid-template-columns: 1fr 1fr;
    gap: 1.2rem; max-width: 680px; margin: 0 auto 1.4rem;
    animation: fadeUp .55s .1s ease both;
}
.input-card {
    background: #0d1a0d; border: 2px dashed #2a6b2a; border-radius: 14px;
    padding: 1.4rem 1.2rem; text-align: center;
    transition: border-color .25s, box-shadow .25s;
}
.input-card:hover  { border-color: #39ff6e; box-shadow: 0 0 24px #39ff6e18; }
.input-card-icon   { font-size: 1.9rem; margin-bottom: .5rem; }
.input-card-title  { font-size: .86rem; font-weight: 700; color: #c8ecc8 !important; margin-bottom: .25rem; }
.input-card-hint   { font-size: .73rem; color: #4d8f4d !important; }

/* ── result cards ── */
.result-wrap { animation: fadeUp .5s .05s ease both; }

/* ── page footer ── */
.page-footer { text-align: center; color: #2d6b2d !important; font-size: 11px; padding: 1.4rem 2rem; border-top: 1px solid #1a3d1a; margin-top: 2rem; }
</style>
""", unsafe_allow_html=True)

# ── Navbar ────────────────────────────────────────────────────────────────────
nav_brand, _, nav_b1, nav_b2, nav_b3, nav_b4 = st.columns([4, 2, 1, 1.4, 1, 1.2])
with nav_brand:
    st.markdown('<div class="navbar-wrap"><span class="navbar-brand">🌿 LeafAI <span class="slash">/</span> <span class="sub">plant disease detection</span></span></div>', unsafe_allow_html=True)
with nav_b1:
    if st.button("Home", key="nav_home"): st.switch_page("app.py")
with nav_b2:
    if st.button("How It Works", key="nav_how"): st.switch_page("pages/2_How_It_Works.py")
with nav_b3:
    st.markdown('<div class="nav-btn-active">', unsafe_allow_html=True)
    if st.button("Detect", key="nav_detect"): st.switch_page("pages/1_Detect.py")
    st.markdown("</div>", unsafe_allow_html=True)
with nav_b4:
    st.markdown('<div class="nav-cta-btn">', unsafe_allow_html=True)
    st.link_button("GitHub ↗", "https://github.com/")
    st.markdown("</div>", unsafe_allow_html=True)
st.markdown('<hr style="margin:0;border-color:#1a3d1a;">', unsafe_allow_html=True)

# ── Page header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="detect-header">
  <span class="detect-label">Detection</span>
  <div class="detect-title">🔬 Analyse a Leaf Image</div>
  <div class="detect-sub">Upload a photo or pick a demo leaf — results appear instantly below</div>
</div>
""", unsafe_allow_html=True)

# ── Decorative input guide cards ─────────────────────────────────────────────
st.markdown("""
<div class="input-cards">
  <div class="input-card">
    <div class="input-card-icon">📂</div>
    <div class="input-card-title">Upload a Leaf Image</div>
    <div class="input-card-hint">JPG · PNG · WEBP · any resolution</div>
  </div>
  <div class="input-card">
    <div class="input-card-icon">🧪</div>
    <div class="input-card-title">Try a Demo Image</div>
    <div class="input-card-hint">5 built-in synthetic leaves</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Demo leaf generator ───────────────────────────────────────────────────────
def _make_demo_leaf(base_color, spot_color=None, n_spots=0, label=""):
    rng = np.random.default_rng(hash(label) % (2**32))
    img = Image.new("RGB", (256, 256), (230, 245, 230))
    draw = ImageDraw.Draw(img)
    draw.ellipse([20, 10, 236, 246], fill=base_color)
    draw.line([(128, 10), (128, 246)],
              fill=(int(base_color[0]*.7), int(base_color[1]*.7), int(base_color[2]*.7)), width=4)
    if spot_color and n_spots > 0:
        for _ in range(n_spots):
            x, y, r = int(rng.integers(40,216)), int(rng.integers(30,226)), int(rng.integers(8,22))
            draw.ellipse([x-r, y-r, x+r, y+r], fill=spot_color)
    return img

DEMO_IMAGES = {
    "🌿 Healthy Leaf":           _make_demo_leaf((60,160,60),   None,            0, "healthy"),
    "🟤 Early Blight":           _make_demo_leaf((50,130,50),   (110,65,20),    12, "early_blight"),
    "⬜ Powdery Mildew":         _make_demo_leaf((80,170,80),   (230,230,220),  18, "powdery_mildew"),
    "🔴 Bacterial Spot":         _make_demo_leaf((55,145,55),   (160,40,40),    15, "bacterial_spot"),
    "🟡 Citrus Greening (HLB)":  _make_demo_leaf((185,195,60),  (230,220,50),    8, "citrus_hlb"),
}

# ── Input widgets — centred pair matching the decorative cards above ──────────
_, inp_col, demo_col, _ = st.columns([0.5, 3, 3, 0.5], gap="small")
with inp_col:
    uploaded_file = st.file_uploader(
        "Upload leaf image", type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed",
    )
with demo_col:
    demo_choice = st.selectbox(
        "Demo images",
        options=["— select —"] + list(DEMO_IMAGES.keys()),
        label_visibility="collapsed",
    )

# ── Resolve image ─────────────────────────────────────────────────────────────
active_image = None
image_source = ""
if uploaded_file is not None:
    active_image = Image.open(uploaded_file).convert("RGB")
    image_source = uploaded_file.name
elif demo_choice != "— select —":
    active_image = DEMO_IMAGES[demo_choice].convert("RGB")
    image_source = demo_choice

# ── Empty state ───────────────────────────────────────────────────────────────
if active_image is None:
    st.markdown(
        "<div style='margin:1.8rem auto;max-width:520px;padding:1.5rem 1.6rem;"
        "background:#0d1a0d;border:1.5px dashed #2a6b2a;border-radius:14px;"
        "color:#6dbf6d;font-size:.9rem;text-align:center;'>"
        "⬆️ &nbsp; Upload a photo or choose a demo image to run the classifier."
        "</div>",
        unsafe_allow_html=True,
    )
    st.markdown("<p class='page-footer'>🌿 LeafAI &nbsp;·&nbsp; Plant Disease Detection &nbsp;·&nbsp; Built with Python &amp; Streamlit</p>", unsafe_allow_html=True)
    st.stop()

# ── Results ───────────────────────────────────────────────────────────────────
st.divider()

img_col, res_col = st.columns([1, 2], gap="large")

with img_col:
    st.image(active_image, caption=image_source, use_container_width=True)

with res_col:
    with st.spinner("Analysing leaf..."):
        results = predict(active_image, top_k=3)

    top_name, top_conf, top_info = results[0]
    is_healthy = top_info["severity"] == "None"

    if is_healthy:
        st.success(f"### {top_info['emoji']} {top_name}")
    else:
        st.error(f"### {top_info['emoji']} {top_name}")

    c1, c2 = st.columns(2)
    with c1: st.metric("Confidence", f"{top_conf:.1f}%")
    with c2: st.metric("Severity",   top_info["severity"])

    st.markdown(f"**Description:** {top_info['description']}")

    if is_healthy:
        st.success(f"💚 **Status:** {top_info['treatment']}")
    else:
        st.markdown("---")
        st.markdown("💊 **Recommended Treatment**")
        st.info(top_info["treatment"])

# ── Feature breakdown + Top-3 ─────────────────────────────────────────────────
st.divider()
fc, ac = st.columns(2, gap="large")

with fc:
    st.markdown("#### 📊 Feature Analysis")
    feats   = _extract_features(active_image)
    flabels = get_feature_labels()
    for name, val in zip(flabels, feats):
        pct = int(min(val, 1.0) * 100)
        st.markdown(
            f"<div class='feature-bar-wrap'><span class='feature-label'>{name}</span></div>",
            unsafe_allow_html=True,
        )
        st.progress(pct, text=f"{val:.3f}")

with ac:
    st.markdown("#### 🔢 Top 3 Predictions")
    for rank, (name, conf, info) in enumerate(results):
        medal = ["🥇", "🥈", "🥉"][rank]
        st.markdown(
            f"**{medal} {info['emoji']} {name}**  \n"
            f"Confidence: **{conf:.1f}%** &nbsp;|&nbsp; Severity: *{info['severity']}*"
        )
        st.progress(int(conf))

    if top_conf < 55:
        st.warning(
            "⚠️ Low confidence — image may be unclear or not a supported leaf. "
            "Try a clearer, well-lit photo."
        )

st.markdown("<p class='page-footer'>🌿 LeafAI &nbsp;·&nbsp; Plant Disease Detection &nbsp;·&nbsp; Built with Python &amp; Streamlit</p>", unsafe_allow_html=True)
