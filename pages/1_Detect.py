"""LeafAI — Detect"""
import numpy as np
import streamlit as st
from PIL import Image, ImageDraw

import ui
from classifier import predict, get_feature_labels, get_engine, _extract_features

ui.setup("Detect", "🔬", "Detect")

# progress-bar fix (self-contained, so only this file needs replacing)
st.markdown("""<style>
.bar{height:8px;border-radius:99px;background:#16301a;overflow:hidden;margin:.3rem 0 .2rem}
.bar>i{display:block;height:100%;border-radius:99px;background:#39ff6e;box-shadow:0 0 10px #39ff6e66}
</style>""", unsafe_allow_html=True)


def _bar(pct: float) -> str:
    return f'<div class="bar"><i style="width:{max(0, min(100, pct)):.1f}%"></i></div>'


st.markdown("""
<div class="page-header">
  <span class="eyebrow">Detection</span>
  <div class="page-title">🔬 Analyse a Leaf Image</div>
  <div class="page-sub">Upload a photo or pick a demo leaf — results appear instantly below.</div>
</div>
""", unsafe_allow_html=True)


@st.cache_data
def _make_demo_leaf(base, spot, n_spots, seed):
    rng = np.random.default_rng(seed)
    img = Image.new("RGB", (256, 256), (230, 245, 230))
    d = ImageDraw.Draw(img)
    d.ellipse([20, 10, 236, 246], fill=base)
    d.line([(128, 10), (128, 246)], fill=tuple(int(c * .7) for c in base), width=4)
    for _ in range(n_spots if spot else 0):
        x, y, r = int(rng.integers(40, 216)), int(rng.integers(30, 226)), int(rng.integers(8, 22))
        d.ellipse([x - r, y - r, x + r, y + r], fill=spot)
    return img


DEMOS = {
    "🌿 Healthy":        ((60, 160, 60), None, 0, 1),
    "🟤 Early Blight":   ((50, 130, 50), (110, 65, 20), 12, 2),
    "⬜ Powdery Mildew": ((80, 170, 80), (230, 230, 220), 18, 3),
    "🔴 Bacterial Spot": ((55, 145, 55), (160, 40, 40), 15, 4),
    "🟡 Citrus HLB":     ((185, 195, 60), (230, 220, 50), 8, 5),
}

if "demo" not in st.session_state:
    st.session_state.demo = None

ENGINE = get_engine()
if ENGINE == "model":
    st.markdown('<div style="text-align:center;margin-bottom:.8rem"><span class="badge">🧠 Trained MobileNetV2 model active</span></div>', unsafe_allow_html=True)
else:
    st.markdown('<div style="text-align:center;margin-bottom:.8rem"><span class="badge">🎨 Demo mode · colour heuristic (no trained model found — see README)</span></div>', unsafe_allow_html=True)

tab_up, tab_demo = st.tabs(["📂 Upload image", "🧪 Try a demo leaf"])
uploaded = None
with tab_up:
    uploaded = st.file_uploader("Upload leaf image", type=["jpg", "jpeg", "png", "webp"],
                                label_visibility="collapsed")
    st.caption("JPG · PNG · WEBP — a clear, well-lit close-up of a single leaf works best.")
    if ENGINE == "model":
        st.caption("Demo leaves are synthetic drawings, so a photo-trained model may not recognise them — use a real leaf photo.")
with tab_demo:
    with st.container(key="demos"):
        cols = st.columns(len(DEMOS))
        for col, (name, args) in zip(cols, DEMOS.items()):
            with col:
                st.image(_make_demo_leaf(*args), use_container_width=True)
                if st.button(name, key=f"demo_{name}", use_container_width=True,
                             type="primary" if st.session_state.demo == name else "secondary"):
                    st.session_state.demo = name
                    st.rerun()

image, source = None, ""
if uploaded is not None:
    try:
        image, source = Image.open(uploaded).convert("RGB"), uploaded.name
    except Exception:
        st.error("Couldn't read that file as an image. Please try another.")
elif st.session_state.demo:
    image, source = _make_demo_leaf(*DEMOS[st.session_state.demo]).convert("RGB"), st.session_state.demo

if image is None:
    st.markdown('<div class="callout" style="margin:1.5rem auto;max-width:520px;text-align:center">'
                '⬆️ Upload a photo or choose a demo leaf to run the classifier.</div>', unsafe_allow_html=True)
    st.page_link("pages/2_How_It_Works.py", label="Curious how it works?", icon="📐")
    ui.footer()
    st.stop()

# ── Results ──
st.divider()
if st.session_state.demo and uploaded is None:
    if st.button("✕ Clear demo selection"):
        st.session_state.demo = None
        st.rerun()

with st.spinner("Analysing leaf..."):
    results = predict(image, top_k=3)
top_name, top_conf, top_info = results[0]
healthy = top_info["severity"] == "None"

img_col, res_col = st.columns([1, 2], gap="large")
with img_col:
    st.image(image, caption=source, use_container_width=True)
with res_col:
    st.markdown(
        f'<div class="verdict {"ok" if healthy else "bad"}"><span class="e">{top_info["emoji"]}</span>'
        f'<div><div class="n">{top_name}</div><div class="s">Most likely condition</div></div></div>',
        unsafe_allow_html=True)
    m1, m2 = st.columns(2)
    m1.metric("Confidence", f"{top_conf:.1f}%")
    m2.metric("Severity", top_info["severity"])
    st.markdown(f"**Description:** {top_info['description']}")
    label = "💚 Status" if healthy else "💊 Recommended treatment"
    st.markdown(f'<div class="callout"><b>{label}</b><br>{top_info["treatment"]}</div>', unsafe_allow_html=True)
    if top_conf < 55:
        st.warning("⚠️ Low confidence — the image may be unclear or not a supported leaf. Try a clearer, well-lit photo.")

st.divider()
fc, ac = st.columns(2, gap="large")
with fc:
    st.markdown("#### 📊 Colour Features" if ENGINE == "model" else "#### 📊 Feature Analysis")
    for name, val in zip(get_feature_labels(), _extract_features(image)):
        st.markdown(f'<div class="feat-row"><span>{name}</span><span>{val:.3f}</span></div>' + _bar(val * 100), unsafe_allow_html=True)
with ac:
    st.markdown("#### 🔢 Top 3 Predictions")
    for medal, (name, conf, info) in zip(["🥇", "🥈", "🥉"], results):
        st.markdown(f'<div class="rank"><span>{medal} {info["emoji"]} {name}</span><span>{conf:.1f}%</span></div>' + _bar(conf),
                    unsafe_allow_html=True)
        st.caption(f"Severity: {info['severity']}")

st.markdown('<div class="cta"><p>Want to know what these numbers mean?</p></div>', unsafe_allow_html=True)
_, mid, _ = st.columns([1.5, 2, 1.5])
with mid.container(key="cta2"):
    st.page_link("pages/2_How_It_Works.py", label="See how it works", icon="📐", use_container_width=True)
ui.footer()
