"""LeafAI — How It Works"""
import streamlit as st
import ui
from classifier import DISEASES

ui.setup("How It Works", "📐", "How It Works")

st.markdown("""
<div class="page-header">
  <span class="eyebrow">Process</span>
  <div class="page-title">How the Classifier Works</div>
  <div class="page-sub">From raw pixels to a diagnosis in under 50ms — no model file, no training required.</div>
</div>
""", unsafe_allow_html=True)

STEPS = [
    ("🖼️", "Image Ingestion", "The image is converted to RGB and downsampled to 128×128 for fast, consistent processing."),
    ("🎨", "Colour Extraction", "Each pixel's hue, saturation and brightness are computed directly from RGB with NumPy."),
    ("📊", "Feature Vector", "Six scalars are aggregated: mean hue, saturation, brightness, and brown / bright / dark pixel ratios."),
    ("📐", "Centroid Distance", "Euclidean distance from the 6-D vector to each of 7 hand-calibrated disease centroids."),
    ("🎯", "Confidence Scores", "Distances are inverted (1/d) and normalised to sum to 100% per class."),
    ("💊", "Treatment Lookup", "The top prediction maps to a disease profile with severity and treatment advice."),
]
st.markdown('<div class="grid">' + "".join(
    f'<div class="card"><span class="step-num">{i:02d}</span><span class="ico">{ic}</span>'
    f'<div class="t">{t}</div><div class="d">{d}</div></div>'
    for i, (ic, t, d) in enumerate(STEPS, 1)) + "</div>", unsafe_allow_html=True)

st.markdown('<div class="sec-title">The 6-Dimensional Feature Vector</div>', unsafe_allow_html=True)
st.markdown("""
<table class="feat-table">
<tr><th>#</th><th>Feature</th><th>What it captures</th><th>Disease signal</th></tr>
<tr><td>1</td><td><strong>Mean Hue</strong></td><td>Dominant colour tone (green → yellow → brown)</td><td><span class="tag">HLB yellowing</span><span class="tag">browning</span></td></tr>
<tr><td>2</td><td><strong>Saturation</strong></td><td>How vivid the colour is — bleached vs vibrant</td><td><span class="tag">mildew bleaching</span></td></tr>
<tr><td>3</td><td><strong>Brightness</strong></td><td>Overall lightness of the image</td><td><span class="tag">dark blight lesions</span></td></tr>
<tr><td>4</td><td><strong>Brown Ratio</strong></td><td>Fraction of brown/necrotic pixels</td><td><span class="tag">early blight</span><span class="tag">leaf rust</span></td></tr>
<tr><td>5</td><td><strong>Bright Ratio</strong></td><td>Fraction of white/pale pixels (all channels &gt; 0.75)</td><td><span class="tag">powdery mildew</span></td></tr>
<tr><td>6</td><td><strong>Dark Ratio</strong></td><td>Fraction of very dark pixels (all channels &lt; 0.25)</td><td><span class="tag">late blight</span></td></tr>
</table>
""", unsafe_allow_html=True)

st.markdown('<div class="sec-title">Supported Conditions</div>', unsafe_allow_html=True)
st.markdown('<div class="grid">' + "".join(
    f'<div class="card"><span class="ico">{i["emoji"]}</span><div class="t">{n}</div>'
    f'<div class="d">{i["description"]}</div>'
    f'<span class="sev {ui.sev_class(i["severity"])}">{i["severity"]}</span></div>'
    for n, i in DISEASES.items()) + "</div>", unsafe_allow_html=True)

st.markdown('<div class="cta"><p>Ready to try it on a leaf image?</p></div>', unsafe_allow_html=True)
_, mid, _ = st.columns([1.5, 2, 1.5])
with mid.container(key="cta1"):
    st.page_link("pages/1_Detect.py", label="Go to Detection →", icon="🔬", use_container_width=True)
ui.footer()
