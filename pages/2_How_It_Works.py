"""
LeafAI — How It Works page
"""
import streamlit as st
from classifier import DISEASES

st.set_page_config(
    page_title="LeafAI — How It Works",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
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
/* ── cta strip button ── */
.cta-strip-btn button {
    padding: .76rem 2rem !important; background: #39ff6e !important;
    color: #0a0f0a !important; font-weight: 700 !important; font-size: .92rem !important;
    border-radius: 10px !important; border: none !important;
    box-shadow: 0 0 22px #39ff6e55 !important; transition: box-shadow .22s, transform .18s !important;
}
.cta-strip-btn button:hover { box-shadow: 0 0 40px #39ff6ecc !important; transform: translateY(-2px); }

/* ── page-level animation ── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(28px); }
    to   { opacity: 1; transform: translateY(0); }
}
.page-header {
    text-align: center; padding: 3rem 2rem 2rem;
    border-bottom: 1px solid #1a3d1a; background: #060c06;
    animation: fadeUp .55s ease both;
}
.page-label  { font-size: .72rem; color: #39ff6e !important; letter-spacing: 2px; text-transform: uppercase; margin-bottom: .5rem; display: block; }
.page-title  { font-size: clamp(1.6rem, 3vw, 2.3rem); font-weight: 900; color: #f0fff0 !important; letter-spacing: -1px; margin-bottom: .4rem; }
.page-sub    { font-size: .92rem; color: #4d8f4d !important; }

/* ── step cards ── */
.steps-wrap  { max-width: 920px; margin: 2.4rem auto 0; padding: 0 2rem; }
.steps-grid  { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1.2rem; }

.step-card {
    background: #0d1a0d; border: 1px solid #1a3d1a; border-radius: 14px;
    padding: 1.5rem 1.3rem; position: relative; overflow: hidden; cursor: default;
    transition: border-color .25s, box-shadow .25s, transform .22s;
    animation: fadeUp .6s ease both;
}
.step-card:nth-child(1) { animation-delay: .05s; }
.step-card:nth-child(2) { animation-delay: .12s; }
.step-card:nth-child(3) { animation-delay: .19s; }
.step-card:nth-child(4) { animation-delay: .26s; }
.step-card:nth-child(5) { animation-delay: .33s; }
.step-card:nth-child(6) { animation-delay: .40s; }
.step-card:hover { border-color: #39ff6e; box-shadow: 0 0 24px #39ff6e1a; transform: translateY(-4px); }
.step-num  { position: absolute; top: 1rem; right: 1.1rem; font-size: 2.6rem; font-weight: 900; color: #39ff6e18; line-height: 1; user-select: none; }
.step-icon { font-size: 1.5rem; margin-bottom: .65rem; display: block; }
.step-title{ font-size: .9rem; font-weight: 700; color: #c8ecc8 !important; margin-bottom: .35rem; }
.step-desc { font-size: .76rem; color: #4d8f4d !important; line-height: 1.6; }

/* ── feature table ── */
.feat-section { max-width: 760px; margin: 3.5rem auto 0; padding: 0 2rem; animation: fadeUp .6s .15s ease both; }
.sec-label    { font-size: .72rem; color: #39ff6e !important; letter-spacing: 2px; text-transform: uppercase; margin-bottom: .5rem; display: block; }
.sec-title    { font-size: clamp(1.3rem, 2.5vw, 1.8rem); font-weight: 800; color: #f0fff0 !important; letter-spacing: -.8px; margin-bottom: 1.4rem; }
.feat-table   { width: 100%; border-collapse: collapse; }
.feat-table th{ font-size: .75rem; color: #39ff6e !important; text-transform: uppercase; letter-spacing: .8px; padding: .6rem .8rem; border-bottom: 1px solid #1a3d1a; text-align: left; }
.feat-table td{ font-size: .82rem; color: #c8ecc8 !important; padding: .7rem .8rem; border-bottom: 1px solid #0d1a0d; vertical-align: top; }
.feat-table tr:hover td { background: #0d1a0d; }
.tag { display: inline-block; padding: .18rem .6rem; background: #0d1a0d; border: 1px solid #1a3d1a; border-radius: 99px; font-size: .72rem; color: #6dbf6d !important; }

/* ── disease grid ── */
.disease-section { max-width: 920px; margin: 3.5rem auto 0; padding: 0 2rem 3rem; animation: fadeUp .6s .2s ease both; }
.disease-grid    { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 1rem; margin-top: 1.4rem; }
.disease-card {
    background: #0d1a0d; border: 1px solid #1a3d1a; border-radius: 12px;
    padding: 1.1rem 1.1rem; cursor: default;
    transition: border-color .25s, box-shadow .25s, transform .2s;
}
.disease-card:hover { border-color: #39ff6e; box-shadow: 0 0 18px #39ff6e18; transform: translateY(-3px); }
.disease-emoji { font-size: 1.3rem; }
.disease-name  { font-size: .84rem; font-weight: 700; color: #c8ecc8 !important; margin: .3rem 0 .2rem; }
.disease-sev   { font-size: .72rem; display: inline-block; padding: .15rem .55rem; border-radius: 99px; border: 1px solid; }
.sev-none      { color: #39ff6e !important; border-color: #1e4d1e; }
.sev-moderate  { color: #f4a261 !important; border-color: #4d2a0d; }
.sev-severe    { color: #ff6b6b !important; border-color: #4d0d0d; }

/* ── cta strip ── */
.cta-strip { max-width: 920px; margin: 2rem auto 3rem; padding: 2rem; text-align: center; background: #060c06; border: 1px solid #1a3d1a; border-radius: 16px; animation: fadeUp .6s .25s ease both; }
.cta-strip p { color: #6dbf6d !important; font-size: .95rem; margin-bottom: 1.2rem; }
.btn-primary { padding: .76rem 2rem; background: #39ff6e; color: #0a0f0a !important; font-weight: 700; font-size: .92rem; border-radius: 10px; text-decoration: none !important; box-shadow: 0 0 22px #39ff6e55; transition: box-shadow .22s, transform .18s; }
.btn-primary:hover { box-shadow: 0 0 40px #39ff6ecc, 0 0 80px #39ff6e44; transform: translateY(-2px); }

/* ── footer ── */
.page-footer { text-align: center; color: #2d6b2d !important; font-size: 11px; padding: 1.4rem 2rem; border-top: 1px solid #1a3d1a; }
</style>
""", unsafe_allow_html=True)

# ── Navbar ────────────────────────────────────────────────────────────────────
nav_brand, _, nav_b1, nav_b2, nav_b3, nav_b4 = st.columns([4, 2, 1, 1.4, 1, 1.2])
with nav_brand:
    st.markdown('<div class="navbar-wrap"><span class="navbar-brand">🌿 LeafAI <span class="slash">/</span> <span class="sub">plant disease detection</span></span></div>', unsafe_allow_html=True)
with nav_b1:
    if st.button("Home", key="nav_home"): st.switch_page("app.py")
with nav_b2:
    st.markdown('<div class="nav-btn-active">', unsafe_allow_html=True)
    if st.button("How It Works", key="nav_how"): st.switch_page("pages/2_How_It_Works.py")
    st.markdown("</div>", unsafe_allow_html=True)
with nav_b3:
    if st.button("Detect", key="nav_detect"): st.switch_page("pages/1_Detect.py")
with nav_b4:
    st.markdown('<div class="nav-cta-btn">', unsafe_allow_html=True)
    st.link_button("GitHub ↗", "https://github.com/")
    st.markdown("</div>", unsafe_allow_html=True)
st.markdown('<hr style="margin:0;border-color:#1a3d1a;">', unsafe_allow_html=True)

# ── Page header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
  <span class="page-label">Process</span>
  <div class="page-title">How the Classifier Works</div>
  <div class="page-sub">From raw pixel data to a disease diagnosis in under 50ms — no model file, no training required.</div>
</div>
""", unsafe_allow_html=True)

# ── 6-step pipeline ───────────────────────────────────────────────────────────
st.markdown("""
<div class="steps-wrap">
  <div class="steps-grid">

    <div class="step-card">
      <span class="step-num">01</span>
      <span class="step-icon">🖼️</span>
      <div class="step-title">Image Ingestion</div>
      <div class="step-desc">The uploaded image is converted to RGB mode and downsampled to 128×128 pixels for fast, consistent processing across any input size.</div>
    </div>

    <div class="step-card">
      <span class="step-num">02</span>
      <span class="step-icon">🎨</span>
      <div class="step-title">Pixel-wise Colour Extraction</div>
      <div class="step-desc">Each pixel's hue, saturation and brightness (HSV) are computed directly from the RGB channels using NumPy — no external library required.</div>
    </div>

    <div class="step-card">
      <span class="step-num">03</span>
      <span class="step-icon">📊</span>
      <div class="step-title">Feature Vector Assembly</div>
      <div class="step-desc">Six scalar features are aggregated: mean hue, mean saturation, mean brightness, brown pixel ratio, bright pixel ratio, and dark pixel ratio.</div>
    </div>

    <div class="step-card">
      <span class="step-num">04</span>
      <span class="step-icon">📐</span>
      <div class="step-title">Centroid Distance Scoring</div>
      <div class="step-desc">Euclidean distance is computed between the 6-D feature vector and each of 7 hand-calibrated disease centroids. Smaller distance = closer match.</div>
    </div>

    <div class="step-card">
      <span class="step-num">05</span>
      <span class="step-icon">🎯</span>
      <div class="step-title">Confidence Normalisation</div>
      <div class="step-desc">Distances are inverted (1/d) and normalised to sum to 100% — producing an interpretable confidence score for each disease class.</div>
    </div>

    <div class="step-card">
      <span class="step-num">06</span>
      <span class="step-icon">💊</span>
      <div class="step-title">Treatment Lookup</div>
      <div class="step-desc">The top prediction is mapped to a curated disease profile containing a severity rating and clinically-sourced treatment recommendation.</div>
    </div>

  </div>
</div>
""", unsafe_allow_html=True)

# ── Feature table ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="feat-section">
  <span class="sec-label">Feature Space</span>
  <div class="sec-title">The 6-Dimensional Feature Vector</div>
  <table class="feat-table">
    <tr>
      <th>#</th><th>Feature</th><th>What it captures</th><th>Key disease signal</th>
    </tr>
    <tr>
      <td>1</td><td><strong>Mean Hue</strong></td>
      <td>Dominant colour tone of the leaf (green → yellow → brown)</td>
      <td><span class="tag">HLB yellowing</span> <span class="tag">browning</span></td>
    </tr>
    <tr>
      <td>2</td><td><strong>Saturation</strong></td>
      <td>How vivid/rich the colour is — bleached vs vibrant</td>
      <td><span class="tag">mildew bleaching</span></td>
    </tr>
    <tr>
      <td>3</td><td><strong>Brightness</strong></td>
      <td>Overall lightness of the image</td>
      <td><span class="tag">dark blight lesions</span></td>
    </tr>
    <tr>
      <td>4</td><td><strong>Brown Ratio</strong></td>
      <td>Fraction of pixels that are brown/necrotic (high R, mid G, low B)</td>
      <td><span class="tag">early blight</span> <span class="tag">leaf rust</span></td>
    </tr>
    <tr>
      <td>5</td><td><strong>Bright Ratio</strong></td>
      <td>Fraction of white/pale pixels (all channels > 0.75)</td>
      <td><span class="tag">powdery mildew</span></td>
    </tr>
    <tr>
      <td>6</td><td><strong>Dark Ratio</strong></td>
      <td>Fraction of very dark pixels (all channels < 0.25)</td>
      <td><span class="tag">late blight</span></td>
    </tr>
  </table>
</div>
""", unsafe_allow_html=True)

# ── Disease grid ──────────────────────────────────────────────────────────────
def _sev_class(sev: str) -> str:
    s = sev.lower()
    if "none" in s:    return "sev-none"
    if "severe" in s:  return "sev-severe"
    return "sev-moderate"

cards_html = "".join(
    f'<div class="disease-card">'
    f'<div class="disease-emoji">{info["emoji"]}</div>'
    f'<div class="disease-name">{name}</div>'
    f'<span class="disease-sev {_sev_class(info["severity"])}">{info["severity"]}</span>'
    f'</div>'
    for name, info in DISEASES.items()
)

st.markdown(f"""
<div class="disease-section">
  <span class="sec-label">Coverage</span>
  <div class="sec-title">Supported Conditions</div>
  <div class="disease-grid">{cards_html}</div>
</div>
""", unsafe_allow_html=True)

# ── CTA ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="cta-strip">
  <p>Ready to try it on a real leaf image?</p>
</div>
""", unsafe_allow_html=True)
_, cta_mid, _ = st.columns([3, 2, 3])
with cta_mid:
    st.markdown('<div class="cta-strip-btn">', unsafe_allow_html=True)
    if st.button("🔬 Go to Detection →", key="cta_detect", use_container_width=True):
        st.switch_page("pages/1_Detect.py")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<p class='page-footer'>🌿 LeafAI &nbsp;·&nbsp; Plant Disease Detection &nbsp;·&nbsp; Built with Python &amp; Streamlit</p>", unsafe_allow_html=True)
