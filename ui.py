"""Shared theme, navigation and footer for LeafAI."""
import streamlit as st

PAGES = [
    ("app.py", "Home", "🏠"),
    ("pages/1_Detect.py", "Detect", "🔬"),
    ("pages/2_How_It_Works.py", "How It Works", "📐"),
]

CSS = """
<style>
:root{--bg:#0a0f0a;--card:#0d1a0d;--line:#1a3d1a;--line2:#2a6b2a;--neon:#39ff6e;--txt:#c8ecc8;--mute:#6dbf6d;--dim:#4d8f4d;}
html{scroll-behavior:smooth}
.stApp{background:var(--bg)!important;color:var(--txt)}
[data-testid="stHeader"],[data-testid="stDecoration"],[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"]{display:none!important}
[data-testid="stMainBlockContainer"]{max-width:1100px;padding:0 1.6rem 2rem!important}
h1,h2,h3,h4{color:var(--neon)!important}
p,li,label{color:var(--txt)}
strong{color:var(--neon)}
hr{border-color:var(--line)!important}
::-webkit-scrollbar{width:6px}::-webkit-scrollbar-thumb{background:var(--line2);border-radius:99px}
:focus-visible{outline:2px solid var(--neon)!important;outline-offset:2px}

/* ── sticky navbar (first horizontal block on page) ── */
.st-key-navbar{position:sticky;top:0;z-index:999;margin:0 -1.6rem 1.2rem;padding:.35rem 1.6rem}
.st-key-navbar::before{content:"";position:absolute;top:0;bottom:0;left:50%;width:100vw;transform:translateX(-50%);
  background:rgba(10,15,10,.94);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);z-index:-1}
.st-key-navbar [data-testid="stHorizontalBlock"]{align-items:center;gap:.3rem}
.brand{font-weight:800;font-size:1.1rem;color:var(--neon);text-shadow:0 0 14px #39ff6e55;white-space:nowrap;letter-spacing:-.3px}
.brand small{color:var(--mute);font-weight:400;font-size:.78rem;margin-left:.5rem}
.st-key-navbar [data-testid="stPageLink-NavLink"]{border-radius:8px;padding:.4rem .8rem;justify-content:center;border:1px solid transparent;transition:all .2s}
.st-key-navbar [data-testid="stPageLink-NavLink"] p{color:#9edc9e;font-size:.86rem;font-weight:500;white-space:nowrap}
.st-key-navbar [data-testid="stPageLink-NavLink"]:hover{background:#39ff6e12}
.st-key-navbar [data-testid="stPageLink-NavLink"]:hover p{color:var(--neon)}
.st-key-navbar [data-testid="stPageLink-NavLink"][aria-current="page"]{background:#39ff6e18;border-color:var(--line2)}
.st-key-navbar [data-testid="stPageLink-NavLink"][aria-current="page"] p{color:var(--neon);font-weight:700}

/* ── buttons ── */
.stButton>button,.stLinkButton>a,[data-testid="stPageLink-NavLink"]{border-radius:10px}
.stButton>button[kind="primary"],.stLinkButton>a[kind="primary"],button[data-testid="stBaseButton-primary"]{
  background:var(--neon);color:#0a0f0a;border:none;font-weight:700;box-shadow:0 0 20px #39ff6e44;transition:all .2s}
button[data-testid="stBaseButton-primary"] p{color:#0a0f0a!important;font-weight:700}
button[data-testid="stBaseButton-primary"]:hover{box-shadow:0 0 34px #39ff6e99;transform:translateY(-1px);background:var(--neon);color:#0a0f0a}
button[data-testid="stBaseButton-secondary"],.stLinkButton>a{background:transparent;border:1.5px solid var(--line2);color:var(--txt)}
button[data-testid="stBaseButton-secondary"]:hover,.stLinkButton>a:hover{border-color:var(--neon);color:var(--neon);background:#39ff6e0d}

/* ── page-link buttons in content ── */
.st-key-cta [data-testid="stPageLink-NavLink"],.st-key-cta2 [data-testid="stPageLink-NavLink"]{justify-content:center;padding:.7rem 1rem;border:1.5px solid var(--line2);background:transparent;transition:all .2s}
.st-key-cta [data-testid="stPageLink-NavLink"]:hover,.st-key-cta2 [data-testid="stPageLink-NavLink"]:hover{border-color:var(--neon);background:#39ff6e0d}
.st-key-cta [data-testid="stPageLink-NavLink"] p,.st-key-cta2 [data-testid="stPageLink-NavLink"] p{font-weight:600}
.st-key-cta1 [data-testid="stPageLink-NavLink"]{justify-content:center;padding:.7rem 1rem;background:var(--neon);box-shadow:0 0 22px #39ff6e55;transition:all .2s}
.st-key-cta1 [data-testid="stPageLink-NavLink"]:hover{box-shadow:0 0 38px #39ff6ecc;transform:translateY(-2px)}
.st-key-cta1 [data-testid="stPageLink-NavLink"] p{color:#0a0f0a!important;font-weight:800}
.st-key-demos [data-testid="stHorizontalBlock"]{flex-wrap:wrap}
.st-key-demos [data-testid="stColumn"]{min-width:140px}

/* ── page header ── */
@keyframes fadeUp{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:none}}
.page-header{text-align:center;padding:2.2rem 1rem 1.6rem;animation:fadeUp .5s ease both}
.eyebrow{display:block;font-size:.72rem;color:var(--neon);letter-spacing:2px;text-transform:uppercase;margin-bottom:.5rem}
.page-title{font-size:clamp(1.7rem,4vw,2.4rem);font-weight:900;color:#f0fff0;letter-spacing:-1px;line-height:1.15}
.page-sub{font-size:.95rem;color:var(--dim);max-width:560px;margin:.6rem auto 0;line-height:1.6}

/* ── cards ── */
.grid{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:1.3rem 1.2rem;transition:all .25s}
.card:hover{border-color:var(--neon);box-shadow:0 0 24px #39ff6e1f;transform:translateY(-3px)}
.card .ico{font-size:1.6rem;display:block;margin-bottom:.55rem}
.card .t{font-size:.92rem;font-weight:700;color:#e4fbe4;margin-bottom:.3rem}
.card .d{font-size:.8rem;color:var(--dim);line-height:1.55}
.step-num{float:right;font-size:.75rem;font-weight:800;color:var(--line2)}
.sec-title{font-size:1.4rem;font-weight:800;color:#f0fff0;margin:2.4rem 0 1rem;letter-spacing:-.5px}
.sev{display:inline-block;padding:.15rem .6rem;border-radius:99px;font-size:.68rem;font-weight:700;margin-top:.5rem;border:1px solid}
.sev-none{color:#39ff6e;border-color:#39ff6e66;background:#39ff6e12}
.sev-moderate{color:#ffb84d;border-color:#ffb84d66;background:#ffb84d12}
.sev-severe{color:#ff6b6b;border-color:#ff6b6b66;background:#ff6b6b12}

/* ── hero ── */
.hero{text-align:center;padding:3.5rem 1rem 1.5rem;position:relative}
.hero::before{content:"";position:absolute;inset:0 0 auto 50%;transform:translateX(-50%);width:700px;max-width:100%;height:340px;
  background:radial-gradient(ellipse,#39ff6e14,transparent 70%);pointer-events:none}
.badge{display:inline-block;padding:.3rem 1rem;background:var(--card);border:1px solid var(--line2);border-radius:99px;font-size:.72rem;color:var(--neon);letter-spacing:1.4px;text-transform:uppercase;margin-bottom:1.3rem}
.hero h1{font-size:clamp(2.3rem,6vw,4rem);font-weight:900;line-height:1.08;color:#f0fff0!important;letter-spacing:-2px;margin:0 0 .8rem;padding:0}
.neon{color:var(--neon);text-shadow:0 0 28px #39ff6ecc,0 0 70px #39ff6e55}
.hero p{color:var(--mute);max-width:540px;margin:0 auto 1.6rem;line-height:1.7;font-size:1.02rem}
.stats{display:flex;flex-wrap:wrap;gap:.9rem;justify-content:center;margin:2rem 0}
.stat{text-align:center;padding:.9rem 1.5rem;background:var(--card);border:1px solid var(--line);border-radius:12px;min-width:110px}
.stat b{display:block;font-size:1.7rem;color:var(--neon);line-height:1}
.stat span{font-size:.68rem;color:var(--dim);text-transform:uppercase;letter-spacing:.6px}

/* ── detect page ── */
[data-testid="stFileUploaderDropzone"]{background:var(--card)!important;border:1.5px dashed var(--line2)!important;border-radius:14px!important}
[data-testid="stFileUploaderDropzone"]:hover{border-color:var(--neon)!important}
[data-testid="stTabs"] [data-baseweb="tab"]{font-weight:600}
[data-testid="stTabs"] [aria-selected="true"]{color:var(--neon)}
[data-testid="stTabs"] [data-baseweb="tab-highlight"]{background:var(--neon)}
[data-testid="stMetric"]{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:.8rem 1rem}
[data-testid="stMetricLabel"] *{color:var(--mute)!important}
[data-testid="stMetricValue"]{color:var(--neon)}
[data-testid="stProgress"] [role="progressbar"]>div{background:var(--neon)!important}
.verdict{border-radius:14px;padding:1.1rem 1.3rem;margin-bottom:1rem;border:1px solid;display:flex;gap:.9rem;align-items:center}
.verdict.ok{background:#0a1f0a;border-color:#39ff6e77}
.verdict.bad{background:#1c0b0b;border-color:#ff6b6b77}
.verdict .e{font-size:2rem}.verdict .n{font-size:1.35rem;font-weight:800;color:#f0fff0;line-height:1.2}
.verdict .s{font-size:.78rem;color:var(--mute)}
.callout{background:#081818;border-left:3px solid #00e5cc;border-radius:10px;padding:.9rem 1.1rem;font-size:.88rem;line-height:1.55}
.callout b{color:#00e5cc}
.rank{display:flex;justify-content:space-between;font-size:.86rem;margin:.9rem 0 .15rem}
.rank span:last-child{color:var(--neon);font-weight:700}
.feat-row{display:flex;justify-content:space-between;font-size:.8rem;color:var(--mute);margin-top:.6rem}

/* ── next-step footer cta ── */
.cta{text-align:center;margin:2.6rem 0 .8rem;padding:1.8rem 1rem .4rem;border-top:1px solid var(--line)}
.cta p{font-size:1.05rem;color:#e4fbe4;margin-bottom:.8rem}
.feat-table{width:100%;border-collapse:collapse;font-size:.85rem;display:block;overflow-x:auto}
.feat-table th{text-align:left;color:var(--neon);padding:.6rem .8rem;border-bottom:1px solid var(--line2);font-size:.72rem;text-transform:uppercase;letter-spacing:.8px}
.feat-table td{padding:.65rem .8rem;border-bottom:1px solid var(--line);color:var(--txt);vertical-align:top}
.tag{display:inline-block;padding:.1rem .55rem;margin:.1rem .15rem .1rem 0;border-radius:99px;font-size:.68rem;background:#39ff6e12;border:1px solid var(--line2);color:var(--mute)}
.footer{text-align:center;color:#3d8a3d;font-size:.75rem;padding:1.6rem 0 .4rem;border-top:1px solid var(--line);margin-top:2rem}

/* ── mobile ── */
@media(max-width:720px){
  .st-key-demos [data-testid="stColumn"]{flex:1 1 40%!important;min-width:40%!important}
  .st-key-demos [data-testid="stImage"] img{max-height:120px;object-fit:contain}
  [data-testid="stMainBlockContainer"]{padding:0 1rem 2rem!important}
  .st-key-navbar{margin:0 -1rem 1rem;padding:.3rem 1rem}
  .brand small{display:none}
  .st-key-navbar [data-testid="stColumn"]:last-child{display:none}
  .st-key-navbar [data-testid="stColumn"]:first-child{flex:0 0 auto!important}
  .st-key-navbar [data-testid="stPageLink-NavLink"] [data-testid="stIconEmoji"],.st-key-navbar [data-testid="stPageLink-NavLink"] span:first-child:not(:last-child){display:none}
  .st-key-navbar [data-testid="stHorizontalBlock"]{flex-wrap:nowrap!important}
  .st-key-navbar [data-testid="stColumn"]{min-width:0!important;flex:1 1 auto!important;width:auto!important}
  .st-key-navbar [data-testid="stPageLink-NavLink"]{padding:.35rem .45rem}
  .st-key-navbar [data-testid="stPageLink-NavLink"] p{font-size:.78rem}
}
</style>
"""


def setup(title: str, icon: str, active: str):
    """Page config + theme + navbar. `active` is unused visually (Streamlit marks current page)."""
    st.set_page_config(page_title=f"LeafAI — {title}", page_icon=icon, layout="wide",
                       initial_sidebar_state="collapsed")
    st.markdown(CSS, unsafe_allow_html=True)
    with st.container(key="navbar"):
        c = st.columns([3, 1.1, 1.2, 1.6, 1.2], vertical_alignment="center")
        c[0].markdown('<span class="brand">🌿 LeafAI<small>plant disease detection</small></span>',
                      unsafe_allow_html=True)
        for col, (path, label, ico) in zip(c[1:4], PAGES):
            col.page_link(path, label=label, icon=ico)
        c[4].link_button("GitHub ↗", "https://github.com/", use_container_width=True)


def footer():
    st.markdown('<div class="footer">🌿 LeafAI · Plant Disease Detection · Built with Python &amp; Streamlit</div>',
                unsafe_allow_html=True)


def sev_class(sev: str) -> str:
    s = sev.lower()
    return "sev-none" if "none" in s else "sev-severe" if "severe" in s else "sev-moderate"
