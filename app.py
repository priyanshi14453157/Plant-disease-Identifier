"""LeafAI — Home"""
import streamlit as st
import ui
from classifier import get_engine

ui.setup("Plant Disease Detection", "🌿", "Home")

st.markdown("""
<div class="hero">
  <span class="badge">🧬 AI · Plant Pathology · Portfolio Project</span>
  <h1>Diagnose Plant Diseases<br><span class="neon">Instantly.</span></h1>
  <p>Upload a leaf photo — the system extracts colour &amp; texture features and identifies the
  most likely disease with actionable treatment advice. No model file. No GPU.</p>
</div>
""", unsafe_allow_html=True)

_, a, b, _ = st.columns([1.5, 2, 2, 1.5])
with a.container(key="cta1"):
    st.page_link("pages/1_Detect.py", label="Try It Now", icon="🔬", use_container_width=True)
with b.container(key="cta2"):
    st.page_link("pages/2_How_It_Works.py", label="How It Works", icon="📐", use_container_width=True)

st.markdown(f"""
<div class="stats">
  <div class="stat"><b>7</b><span>Conditions</span></div>
  <div class="stat"><b>6</b><span>Features</span></div>
  <div class="stat"><b>&lt;50ms</b><span>Inference</span></div>
  <div class="stat"><b>{"MobileNetV2" if get_engine()=="model" else "0"}</b><span>{"Trained model" if get_engine()=="model" else "Model files"}</span></div>
  <div class="stat"><b>3</b><span>Dependencies</span></div>
</div>
<div class="grid">
  <div class="card"><span class="ico">🎨</span><div class="t">Colour Analysis</div>
    <div class="d">Extracts HSV hue, saturation &amp; brightness to spot yellowing, browning and discolouration.</div></div>
  <div class="card"><span class="ico">🔬</span><div class="t">Texture Ratios</div>
    <div class="d">Brown, bright and dark pixel ratios act as proxies for necrosis, mildew and blight.</div></div>
  <div class="card"><span class="ico">📐</span><div class="t">Nearest Centroid</div>
    <div class="d">Euclidean distance to 7 hand-calibrated disease centroids — zero training required.</div></div>
  <div class="card"><span class="ico">💊</span><div class="t">Treatment Advice</div>
    <div class="d">Every diagnosis ships with a recommended treatment.</div></div>
</div>
""", unsafe_allow_html=True)

ui.footer()
