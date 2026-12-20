"""
LeafAI — Landing / Home page
"""
import streamlit as st

st.set_page_config(
    page_title="LeafAI — Plant Disease Detection",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════════════════════════════
#  SHARED CSS
# ══════════════════════════════════════════════════════════════════════════════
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
::-webkit-scrollbar       { width:6px; }
::-webkit-scrollbar-track { background:#0a0f0a; }
::-webkit-scrollbar-thumb { background:#2a6b2a; border-radius:99px; }

/* ── fix main content padding to match navbar ── */
[data-testid="stMainBlockContainer"] { padding-left: 2.4rem !important; padding-right: 2.4rem !important; }

/* ── navbar — single flex row (brand left, buttons right) ── */
.navbar-wrap {
    display: flex; align-items: center; justify-content: space-between;
    height: 58px; padding: 0;
    background: rgba(10,15,10,0.97); border-bottom: 1px solid #1a3d1a;
}
.navbar-brand {
    font-size: 1.08rem; font-weight: 800; white-space: nowrap;
    color: #39ff6e !important; text-shadow: 0 0 14px #39ff6e55; letter-spacing: -.3px;
}
.navbar-brand .slash { color: #2a6b2a; margin: 0 .3rem; font-weight: 300; }
.navbar-brand .sub   { color: #6dbf6d; font-weight: 400; font-size: .82rem; }

/* ── all nav st.button calls ── */
[data-testid="stHorizontalBlock"] .stButton > button {
    background: transparent !important; border: none !important;
    color: #9edc9e !important; font-size: .84rem !important; font-weight: 500 !important;
    padding: .45rem .9rem !important; border-radius: 7px !important;
    height: 36px !important; line-height: 1 !important;
    transition: color .2s, background .2s !important; box-shadow: none !important;
}
[data-testid="stHorizontalBlock"] .stButton > button:hover {
    color: #39ff6e !important; background: #39ff6e09 !important;
}
.nav-btn-active button {
    color: #39ff6e !important;
    border-bottom: 2px solid #39ff6e !important; border-radius: 0 !important;
}
/* GitHub link button */
.nav-cta-btn a, .nav-cta-btn button {
    background: transparent !important; border: 1.5px solid #2a6b2a !important;
    border-radius: 8px !important; color: #39ff6e !important; font-weight: 600 !important;
    font-size: .84rem !important; padding: .38rem 1rem !important;
    height: 36px !important; line-height: 1 !important;
    transition: background .2s, border-color .2s, box-shadow .2s !important;
}
.nav-cta-btn a:hover, .nav-cta-btn button:hover {
    background: #39ff6e14 !important; border-color: #39ff6e !important;
    box-shadow: 0 0 16px #39ff6e44 !important; color: #39ff6e !important;
}
/* strip extra padding Streamlit adds inside columns */
[data-testid="stHorizontalBlock"] [data-testid="stVerticalBlockBorderWrapper"] {
    padding: 0 !important;
}
[data-testid="stHorizontalBlock"] { align-items: center !important; gap: .15rem !important; }

/* ── hero ── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(32px); }
    to   { opacity: 1; transform: translateY(0); }
}
.hero {
    min-height: 84vh; display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    text-align: center; padding: 4rem 2rem 1.5rem;
    position: relative; overflow: hidden;
}
.hero::before {
    content: ""; position: absolute; top: 0; left: 50%;
    transform: translateX(-50%);
    width: 700px; height: 350px;
    background: radial-gradient(ellipse, #39ff6e0b 0%, transparent 70%);
    pointer-events: none;
}
.hero-badge {
    display: inline-block; padding: .3rem 1rem;
    background: #0d1a0d; border: 1px solid #2a6b2a; border-radius: 99px;
    font-size: .72rem; color: #39ff6e !important;
    letter-spacing: 1.5px; text-transform: uppercase; margin-bottom: 1.6rem;
    animation: fadeUp .6s ease both;
}
.hero-title {
    font-size: clamp(2.6rem, 5.5vw, 4.2rem); font-weight: 900; line-height: 1.08;
    color: #f0fff0 !important; letter-spacing: -2px; margin-bottom: .6rem;
    animation: fadeUp .65s .1s ease both;
}
.hero-title .neon { color: #39ff6e !important; text-shadow: 0 0 28px #39ff6ecc, 0 0 70px #39ff6e55; }
.hero-sub {
    font-size: 1.05rem; color: #6dbf6d !important;
    max-width: 540px; line-height: 1.7; margin: 0 auto 2rem;
    animation: fadeUp .65s .2s ease both;
}

/* ── hero CTA row — centered using flex on a wrapper ── */
.hero-cta-wrap {
    display: flex; gap: 1rem; justify-content: center; align-items: center;
    flex-wrap: wrap; margin-bottom: .5rem;
    animation: fadeUp .65s .3s ease both;
}
.hero-cta-wrap .stButton > button {
    padding: .72rem 1.8rem !important; font-weight: 700 !important; font-size: .9rem !important;
    border-radius: 10px !important; min-width: 160px !important;
    transition: box-shadow .22s, transform .18s, background .2s !important;
}
.hero-btn-primary .stButton > button {
    background: #39ff6e !important; color: #0a0f0a !important; border: none !important;
    box-shadow: 0 0 22px #39ff6e55 !important;
}
.hero-btn-primary .stButton > button:hover {
    box-shadow: 0 0 40px #39ff6ecc, 0 0 80px #39ff6e44 !important; transform: translateY(-2px);
}
.hero-btn-secondary .stButton > button {
    background: transparent !important; color: #9edc9e !important;
    border: 1.5px solid #2a6b2a !important;
}
.hero-btn-secondary .stButton > button:hover {
    border-color: #39ff6e !important; color: #39ff6e !important; background: #39ff6e0d !important;
}

/* ── stats ── */
.stats-row {
    display: flex; gap: 1.2rem; justify-content: center; flex-wrap: wrap;
    margin: 2.4rem auto 2.8rem;
    animation: fadeUp .65s .4s ease both;
}
.stat-box {
    text-align: center; padding: 1rem 1.8rem;
    background: #0d1a0d; border: 1px solid #1e4d1e;
    border-radius: 12px; min-width: 115px; cursor: default;
    transition: border-color .25s, box-shadow .25s, transform .22s;
}
.stat-box:hover { border-color: #39ff6e; box-shadow: 0 0 22px #39ff6e22; transform: translateY(-4px); }
.stat-num   { font-size: 1.9rem; font-weight: 800; color: #39ff6e !important; line-height: 1; }
.stat-label { font-size: .7rem; color: #4d8f4d !important; margin-top: .35rem; letter-spacing: .6px; text-transform: uppercase; }

/* ── feature cards ── */
.cards-row {
    display: flex; gap: 1.1rem; justify-content: center; flex-wrap: wrap;
    max-width: 960px; margin: 0 auto;
    animation: fadeUp .65s .5s ease both;
}
.feat-card {
    flex: 1; min-width: 195px; max-width: 235px;
    background: #0d1a0d; border: 1px solid #1a3d1a; border-radius: 14px;
    padding: 1.4rem 1.2rem 1.2rem; text-align: left; cursor: default;
    transition: border-color .25s, box-shadow .25s, transform .22s;
}
.feat-card:hover { border-color: #39ff6e; box-shadow: 0 0 26px #39ff6e22, inset 0 0 22px #39ff6e09; transform: translateY(-5px); }
.feat-card-icon  { font-size: 1.6rem; margin-bottom: .65rem; display: block; }
.feat-card-title { font-size: .86rem; font-weight: 700; color: #c8ecc8 !important; margin-bottom: .35rem; }
.feat-card-desc  { font-size: .74rem; color: #4d8f4d !important; line-height: 1.55; }

/* ── footer ── */
.page-footer { text-align:center; color:#2d6b2d !important; font-size:11px; padding:1.4rem 2rem; border-top:1px solid #1a3d1a; margin-top:2rem; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  NAVBAR — brand + nav buttons in one st.columns row, no negative margins
# ══════════════════════════════════════════════════════════════════════════════
nav_brand, _, nav_b1, nav_b2, nav_b3, nav_b4 = st.columns([4, 2, 1, 1.4, 1, 1.2])
with nav_brand:
    st.markdown('<div class="navbar-wrap"><span class="navbar-brand">🌿 LeafAI <span class="slash">/</span> <span class="sub">plant disease detection</span></span></div>', unsafe_allow_html=True)
with nav_b1:
    st.markdown('<div class="nav-btn-active">', unsafe_allow_html=True)
    if st.button("Home", key="nav_home"): st.switch_page("app.py")
    st.markdown("</div>", unsafe_allow_html=True)
with nav_b2:
    if st.button("How It Works", key="nav_how"): st.switch_page("pages/2_How_It_Works.py")
with nav_b3:
    if st.button("Detect", key="nav_detect"): st.switch_page("pages/1_Detect.py")
with nav_b4:
    st.markdown('<div class="nav-cta-btn">', unsafe_allow_html=True)
    st.link_button("GitHub ↗", "https://github.com/")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<hr style="margin:0;border-color:#1a3d1a;">', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  HERO — badge + title + sub all in one centred HTML block
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="hero">
  <span class="hero-badge">🧬 AI · Plant Pathology · Portfolio Project</span>
  <h1 class="hero-title">
    Diagnose Plant Diseases<br><span class="neon">Instantly.</span>
  </h1>
  <p class="hero-sub">
    Upload a leaf photo — the system extracts colour &amp; texture features
    and identifies the most likely disease with actionable treatment recommendations.
    No model file. No GPU. Runs in milliseconds.
  </p>
</div>
""", unsafe_allow_html=True)

# Hero CTA buttons — centred with a spacer column trick
st.markdown('<div class="hero-cta-wrap">', unsafe_allow_html=True)
_, cta1, cta2, _ = st.columns([2, 2, 2, 2])
with cta1:
    st.markdown('<div class="hero-btn-primary">', unsafe_allow_html=True)
    if st.button("🔬 Try It Now", key="hero_detect", use_container_width=True):
        st.switch_page("pages/1_Detect.py")
    st.markdown("</div>", unsafe_allow_html=True)
with cta2:
    st.markdown('<div class="hero-btn-secondary">', unsafe_allow_html=True)
    if st.button("How It Works ↓", key="hero_how", use_container_width=True):
        st.switch_page("pages/2_How_It_Works.py")
    st.markdown("</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# Stats row
st.markdown("""
<div class="stats-row">
  <div class="stat-box"><div class="stat-num">7</div><div class="stat-label">Conditions</div></div>
  <div class="stat-box"><div class="stat-num">6</div><div class="stat-label">Features</div></div>
  <div class="stat-box"><div class="stat-num">&lt;50ms</div><div class="stat-label">Inference</div></div>
  <div class="stat-box"><div class="stat-num">0</div><div class="stat-label">Model Files</div></div>
  <div class="stat-box"><div class="stat-num">3</div><div class="stat-label">Dependencies</div></div>
</div>
""", unsafe_allow_html=True)

# Feature cards
st.markdown("""
<div class="cards-row">
  <div class="feat-card">
    <span class="feat-card-icon">🎨</span>
    <div class="feat-card-title">Colour Analysis</div>
    <div class="feat-card-desc">Extracts HSV hue, saturation &amp; brightness to identify yellowing, browning and discolouration.</div>
  </div>
  <div class="feat-card">
    <span class="feat-card-icon">🔬</span>
    <div class="feat-card-title">Texture Ratios</div>
    <div class="feat-card-desc">Computes brown, bright and dark pixel ratios as proxies for necrosis, mildew and blight.</div>
  </div>
  <div class="feat-card">
    <span class="feat-card-icon">📐</span>
    <div class="feat-card-title">Nearest Centroid</div>
    <div class="feat-card-desc">Classifies via Euclidean distance to 7 hand-calibrated disease centroids — zero training required.</div>
  </div>
  <div class="feat-card">
    <span class="feat-card-icon">💊</span>
    <div class="feat-card-title">Treatment Advice</div>
    <div class="feat-card-desc">Every diagnosis ships with a clinically-sourced treatment recommendation.</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<p class='page-footer'>🌿 LeafAI &nbsp;·&nbsp; Plant Disease Detection &nbsp;·&nbsp; Built with Python &amp; Streamlit</p>", unsafe_allow_html=True)
