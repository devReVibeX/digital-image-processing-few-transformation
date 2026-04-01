import streamlit as st
import numpy as np
from PIL import Image
import io
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")

# ════════════════════════════════════════════════════════
#  HOW TO RUN:
#  py -m streamlit run grayscale_transformations.py
# ════════════════════════════════════════════════════════

st.set_page_config(
    page_title="Pixel Lab",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Inter:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* ═══ CORE THEME ═══ */
.stApp { background: #0d0d14; color: #e8e6f0; }
#MainMenu, footer, header { visibility: hidden; }

/* ─── Hide deprecation / info warnings from Streamlit ─── */
[data-testid="stAlertContainer"],
div[class*="stAlert"],
div.stWarning,
div[data-baseweb="notification"] { display: none !important; }

.block-container {
    padding: 2rem 2.5rem 4rem !important;
    max-width: 1440px !important;
    margin: 0 auto !important;
}

/* ═══ TOP NAV ═══ */
.topnav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 1.25rem;
    margin-bottom: 2rem;
    border-bottom: 1px solid #252535;
}
.topnav-logo {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.7rem;
    font-weight: 700;
    color: #f0eeff;
    letter-spacing: -0.03em;
    line-height: 1;
}
.topnav-logo span { color: #a78bfa; }
.topnav-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #7070a0;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}

/* ═══ FILE UPLOAD — clean single label, no duplicates ═══ */
.stFileUploader > div {
    background: #13131f !important;
    border: 1.5px dashed #2e2e55 !important;
    border-radius: 12px !important;
    padding: 0.6rem 1rem !important;
}
/* Hide "Drag and drop" text + "200MB per file..." small text completely */
[data-testid="stFileUploaderDropzoneInstructions"] {
    display: none !important;
}
[data-testid="stFileUploaderDropzone"] > div > span,
[data-testid="stFileUploaderDropzone"] > div > small {
    display: none !important;
}
/* Style Browse button */
[data-testid="stFileUploaderDropzone"] button {
    background: #1e1040 !important;
    color: #c4b5fd !important;
    border: 1px solid #3d2a70 !important;
    border-radius: 8px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.72rem !important;
    font-weight: 500 !important;
    padding: 7px 18px !important;
    margin: 0 !important;
    position: relative !important;
}
/* Hide the native "upload" span text inside button */
[data-testid="stFileUploaderDropzone"] button span,
[data-testid="stFileUploaderDropzone"] button p,
[data-testid="stFileUploaderDropzone"] button div {
    display: none !important;
}
/* Inject clean label via CSS pseudo-element */
[data-testid="stFileUploaderDropzone"] button::after {
    content: "Browse Files";
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #c4b5fd;
    font-weight: 500;
    letter-spacing: 0.06em;
}

/* ═══ SECTION HEADING ═══ */
.sec-head {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #6a6a8a;
    padding: 0.85rem 0 0.7rem 0;
    border-top: 1px solid #1e1e2e;
    margin: 0.5rem 0 1.25rem 0;
}

/* ═══ TRANSFORM BLOCK ═══ */
.tx-wrap {
    background: #12121e;
    border: 1px solid #232340;
    border-radius: 16px;
    margin-bottom: 16px;
    overflow: hidden;
}
.tx-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 14px 20px;
    border-bottom: 1px solid #232340;
    background: #141428;
}
.tx-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.05rem;
    font-weight: 600;
    color: #e0dbff;
    line-height: 1;
}
.tx-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #c4b5fd;
    background: #1e1040;
    border: 1px solid #3d2a70;
    border-radius: 6px;
    padding: 5px 13px;
    line-height: 1;
    white-space: nowrap;
    font-weight: 500;
}
.tx-hint {
    padding: 10px 20px 12px;
    font-size: 0.85rem;
    color: #9090b8;
    line-height: 1.65;
    border-bottom: 1px solid #1e1e2e;
    font-family: 'Inter', sans-serif;
    font-weight: 400;
}

/* ═══ SLIDERS ═══ */
div[data-testid="stSlider"] {
    padding-top: 4px !important;
    padding-bottom: 8px !important;
}
div[data-testid="stSlider"] > label {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.72rem !important;
    color: #8888b8 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    margin-bottom: 6px !important;
    font-weight: 500 !important;
}
/* Fix the pink/red unreadable thumb tooltip */
div[data-testid="stSlider"] [data-testid="stThumbValue"],
[data-baseweb="slider"] [data-testid="stThumbValue"] {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.74rem !important;
    color: #ffffff !important;
    background: #3d2a70 !important;
    border: 1px solid #6040a0 !important;
    border-radius: 5px !important;
    padding: 3px 9px !important;
    font-weight: 500 !important;
}
[data-baseweb="slider"] [role="slider"] {
    background-color: #a78bfa !important;
    border-color: #a78bfa !important;
    width: 18px !important;
    height: 18px !important;
}
[data-baseweb="slider"] [data-testid="stTickBarMin"],
[data-baseweb="slider"] [data-testid="stTickBarMax"] {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.62rem !important;
    color: #4a4a70 !important;
}
[data-baseweb="slider"] div:first-child > div:first-child {
    background: #a78bfa !important;
}
[data-baseweb="slider"] > div > div:first-child {
    height: 4px !important;
    border-radius: 2px !important;
}

/* ═══ CHECKBOX ═══ */
div[data-testid="stCheckbox"] label {
    align-items: center !important;
    gap: 10px !important;
}
div[data-testid="stCheckbox"] label p {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.84rem !important;
    color: #9090b8 !important;
    margin: 0 !important;
}

/* ═══ CTRL PANEL LABEL ═══ */
.ctrl-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #5a5a80;
    margin-bottom: 14px;
    padding-bottom: 8px;
    border-bottom: 1px solid #1e1e2e;
    font-weight: 500;
}

/* ═══ IMAGE LABEL ═══ */
.img-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #5a5a80;
    margin-bottom: 8px;
    font-weight: 500;
}

/* ═══ HISTOGRAM PANEL — taller and more visible ═══ */
.hist-panel {
    background: #0c0c1a;
    border: 1px solid #202038;
    border-radius: 12px;
    padding: 14px 16px 12px;
}
.hist-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #6060a0;
    margin-bottom: 8px;
    font-weight: 500;
}

/* ═══ STAT CHIPS — bigger and clearer ═══ */
.chips {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-top: 12px;
}
.chip {
    background: #14142a;
    border: 1px solid #2a2a48;
    border-radius: 7px;
    padding: 5px 11px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #8888bb;
    white-space: nowrap;
    line-height: 1.3;
}
.chip b {
    color: #c4b5fd;
    font-weight: 600;
}
.chip-lbl {
    font-size: 0.60rem;
    color: #5050a0;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

/* ═══ DOWNLOAD BUTTON ═══ */
.stDownloadButton > button {
    background: #15153a !important;
    color: #c4b5fd !important;
    border: 1px solid #3d2a70 !important;
    border-radius: 9px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.74rem !important;
    font-weight: 500 !important;
    padding: 9px 18px !important;
    width: 100% !important;
    margin-top: 12px !important;
    letter-spacing: 0.06em !important;
    transition: all 0.15s !important;
}
.stDownloadButton > button:hover {
    background: #1e1050 !important;
    border-color: #a78bfa !important;
    color: #e0d4ff !important;
}

/* ═══ SOURCE PANEL ═══ */
.src-panel {
    background: #0c0c1a;
    border: 1px solid #1e1e2e;
    border-radius: 16px;
    padding: 18px 20px;
    height: 100%;
}
.src-panel-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #6060a0;
    margin-bottom: 14px;
    padding-bottom: 10px;
    border-bottom: 1px solid #1e1e2e;
    font-weight: 500;
}
.src-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #091a10;
    border: 1px solid #163324;
    border-radius: 20px;
    padding: 5px 14px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: #4ade80;
    margin-bottom: 12px;
    font-weight: 500;
}
.src-filename {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #8888b0;
    word-break: break-all;
    margin-bottom: 14px;
    line-height: 1.6;
}
.meta-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
}
.meta-cell {
    background: #14142e;
    border: 1px solid #28284a;
    border-radius: 10px;
    padding: 11px 13px;
}
.meta-k {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #5050a0;
    margin-bottom: 6px;
    font-weight: 500;
}
.meta-v {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #b8a4ff;
    line-height: 1;
}
.meta-v small {
    font-family: 'Inter', sans-serif;
    font-size: 0.68rem;
    font-weight: 400;
    color: #5050a0;
}

/* ═══ EMPTY STATE ═══ */
.empty {
    background: #0c0c1a;
    border: 1.5px dashed #1e1e30;
    border-radius: 18px;
    padding: 5rem 2rem;
    text-align: center;
    margin-top: 1rem;
}
.empty-icon {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.5rem;
    font-weight: 700;
    color: #1e1e30;
    margin-bottom: 1.2rem;
    display: block;
}
.empty p {
    font-family: 'Inter', sans-serif;
    font-size: 0.92rem;
    color: #5050a0;
    line-height: 2.5;
    margin: 0;
    font-weight: 400;
}

/* fix streamlit column gap */
[data-testid="column"] { padding: 0 8px !important; }
</style>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  TRANSFORM FUNCTIONS
# ════════════════════════════════════════════════════════

def to_gray(img):
    return np.array(img.convert("L"), dtype=np.float64)

def power_transform(g, gamma):
    return np.clip(np.power(g / 255.0, gamma) * 255, 0, 255).astype(np.uint8)

def negative_transform(g):
    return (255 - g).astype(np.uint8)

def log_transform(g, c=None):
    c = c or (255 / np.log(1 + np.max(g)))
    return np.clip(c * np.log1p(g), 0, 255).astype(np.uint8)

def threshold_transform(g, t):
    return np.where(g >= t, 255, 0).astype(np.uint8)

def piecewise_transform(g, r1, s1, r2, s2):
    out = np.zeros_like(g, dtype=np.float64)
    out = np.where(g <= r1, (s1 / (r1 + 1e-6)) * g, out)
    out = np.where((g > r1) & (g <= r2),
                   s1 + ((s2 - s1) / (r2 - r1 + 1e-6)) * (g - r1), out)
    out = np.where(g > r2,
                   s2 + ((255 - s2) / (255 - r2 + 1e-6)) * (g - r2), out)
    return np.clip(out, 0, 255).astype(np.uint8)

def nth_root_transform(g, n):
    return np.clip(np.power(g / 255.0, 1.0 / n) * 255, 0, 255).astype(np.uint8)

def inverse_log_transform(g, c=None):
    c = c or (255 / np.log(1 + np.max(g)))
    out = np.expm1(g / (c + 1e-6))
    return np.clip(out / (np.max(out) + 1e-6) * 255, 0, 255).astype(np.uint8)


# ════════════════════════════════════════════════════════
#  HISTOGRAM — taller, brighter, more readable
# ════════════════════════════════════════════════════════

def draw_hist(arr, height=1.8):
    fig, ax = plt.subplots(figsize=(4, height))
    fig.patch.set_facecolor("#0c0c1a")
    ax.set_facecolor("#0c0c1a")
    counts, edges = np.histogram(arr.ravel(), bins=64, range=(0, 255))
    centers = (edges[:-1] + edges[1:]) / 2
    norm = counts / (counts.max() + 1e-6)
    # Clear purple → bright white gradient
    colors = [(0.40 + 0.60 * n, 0.28 + 0.72 * n, 1.0) for n in norm]
    ax.bar(centers, norm, width=4.2, color=colors, linewidth=0, alpha=0.95)
    ax.set_xlim(0, 255)
    ax.set_ylim(0, 1.2)
    for xv in [0, 64, 128, 192, 255]:
        ax.axvline(xv, color="#252540", linewidth=0.6, zorder=0)
    ax.axis("off")
    plt.tight_layout(pad=0.2)
    return fig


# ════════════════════════════════════════════════════════
#  RIGHT PANEL: histogram + readable stats + export
# ════════════════════════════════════════════════════════

def right_panel(result, dl_key, filename):
    st.markdown('<div class="hist-label">Histogram</div>', unsafe_allow_html=True)
    fig = draw_hist(result, height=1.8)
    st.pyplot(fig, width="stretch")
    plt.close(fig)

    mean_v = result.mean()
    std_v  = result.std()
    max_v  = int(result.max())
    min_v  = int(result.min())

    st.markdown(
        f'<div class="chips">'
        f'<div class="chip"><span class="chip-lbl">mean </span><b>{mean_v:.1f}</b></div>'
        f'<div class="chip"><span class="chip-lbl">std </span><b>{std_v:.1f}</b></div>'
        f'<div class="chip"><span class="chip-lbl">max </span><b>{max_v}</b></div>'
        f'<div class="chip"><span class="chip-lbl">min </span><b>{min_v}</b></div>'
        f'</div>',
        unsafe_allow_html=True
    )
    buf = io.BytesIO()
    Image.fromarray(result).save(buf, format="PNG")
    st.download_button("↓  Export PNG", buf.getvalue(), filename, "image/png", key=dl_key)


# ════════════════════════════════════════════════════════
#  TOP NAV
# ════════════════════════════════════════════════════════

st.markdown("""
<div class="topnav">
  <span class="topnav-logo">Pixel<span>Lab</span></span>
  <span class="topnav-tag">Grayscale Transformation Studio &nbsp;·&nbsp; 7 Live Transforms</span>
</div>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  UPLOAD  —  single clear label, no duplication
# ════════════════════════════════════════════════════════

st.markdown(
    '<p style="font-family:\'JetBrains Mono\',monospace;font-size:0.72rem;'
    'letter-spacing:0.08em;color:#8080b8;margin-bottom:6px;font-weight:500;">'
    'DROP IMAGE HERE OR CLICK BROWSE &nbsp;·&nbsp; JPG &nbsp;PNG &nbsp;BMP &nbsp;TIFF &nbsp;WEBP'
    '</p>',
    unsafe_allow_html=True
)
uploaded = st.file_uploader(
    "upload_image",                 # internal key only — never shown
    type=["jpg", "jpeg", "png", "bmp", "tiff", "webp"],
    label_visibility="collapsed"    # hides the label entirely — no double text
)

if not uploaded:
    st.markdown("""
<div class="empty">
  <span class="empty-icon">◈</span>
  <p>
    Upload an image above to get started<br>
    Supports &nbsp;JPG · PNG · BMP · TIFF · WEBP<br>
    Auto-converted to grayscale &nbsp;·&nbsp; All 7 transforms render live
  </p>
</div>
""", unsafe_allow_html=True)
    st.stop()


# ════════════════════════════════════════════════════════
#  LOAD
# ════════════════════════════════════════════════════════

img  = Image.open(uploaded)
gray = to_gray(img)

st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

# ── SOURCE ROW ────────────────────────────────────────────
col_src, col_info, col_shist = st.columns([2, 1.1, 1.1], gap="large")

with col_src:
    st.markdown('<p class="img-label">Source · Grayscale</p>', unsafe_allow_html=True)
    st.image(gray, clamp=True, width="stretch")

with col_info:
    st.markdown(f"""
<div class="src-panel">
  <div class="src-panel-title">Image Info</div>
  <div class="src-pill">● &nbsp;Loaded</div>
  <div class="src-filename">{uploaded.name}</div>
  <div class="meta-grid">
    <div class="meta-cell">
      <div class="meta-k">Width</div>
      <div class="meta-v">{img.size[0]}<small> px</small></div>
    </div>
    <div class="meta-cell">
      <div class="meta-k">Height</div>
      <div class="meta-v">{img.size[1]}<small> px</small></div>
    </div>
    <div class="meta-cell">
      <div class="meta-k">Min</div>
      <div class="meta-v">{int(gray.min())}</div>
    </div>
    <div class="meta-cell">
      <div class="meta-k">Max</div>
      <div class="meta-v">{int(gray.max())}</div>
    </div>
    <div class="meta-cell">
      <div class="meta-k">Mean μ</div>
      <div class="meta-v">{gray.mean():.1f}</div>
    </div>
    <div class="meta-cell">
      <div class="meta-k">Std σ</div>
      <div class="meta-v">{gray.std():.1f}</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

with col_shist:
    st.markdown('<div class="hist-panel">', unsafe_allow_html=True)
    st.markdown('<div class="hist-label">Source Histogram</div>', unsafe_allow_html=True)
    fig0 = draw_hist(gray, height=2.2)
    st.pyplot(fig0, width="stretch")
    plt.close(fig0)
    st.markdown(
        f'<div class="chips" style="margin-top:10px;">'
        f'<div class="chip"><span class="chip-lbl">mean </span><b>{gray.mean():.1f}</b></div>'
        f'<div class="chip"><span class="chip-lbl">std </span><b>{gray.std():.1f}</b></div>'
        f'</div>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  TRANSFORMS SECTION
# ════════════════════════════════════════════════════════

st.markdown('<div class="sec-head">◈ &nbsp; Transforms — sliders update results instantly</div>',
            unsafe_allow_html=True)

CTRL = 1
IMG  = 1.8
HIST = 1.0  # wider so histogram is not squished


# ── 01 · POWER / GAMMA ───────────────────────────────────
st.markdown("""
<div class="tx-wrap">
  <div class="tx-top">
    <span class="tx-name">01 · Power / Gamma</span>
    <span class="tx-badge">s = r<sup>γ</sup></span>
  </div>
  <div class="tx-hint">
    Power-law intensity mapping. &nbsp;
    <b style="color:#c4b5fd">γ &lt; 1</b> lifts shadows and brightens the image. &nbsp;
    <b style="color:#c4b5fd">γ &gt; 1</b> crushes highlights and adds contrast.
  </div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([CTRL, IMG, HIST], gap="medium")
with c1:
    st.markdown('<div class="ctrl-label">Parameters</div>', unsafe_allow_html=True)
    gamma = st.slider("Gamma  (γ)", 0.10, 5.0, 1.0, 0.05, key="gamma",
                      help="Below 1 = brighter · Above 1 = darker")
    r_pow = power_transform(gray, gamma)
    st.markdown(f'<div class="chips"><div class="chip"><b>γ = {gamma:.2f}</b></div></div>',
                unsafe_allow_html=True)
with c2:
    st.markdown('<p class="img-label">Live Output</p>', unsafe_allow_html=True)
    st.image(r_pow, clamp=True, width="stretch")
with c3:
    st.markdown('<div class="hist-panel">', unsafe_allow_html=True)
    right_panel(r_pow, "dl1", f"power_gamma_{gamma:.2f}.png")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)


# ── 02 · NEGATIVE ────────────────────────────────────────
st.markdown("""
<div class="tx-wrap">
  <div class="tx-top">
    <span class="tx-name">02 · Negative</span>
    <span class="tx-badge">s = 255 − r</span>
  </div>
  <div class="tx-hint">
    Inverts every pixel value. Bright areas become dark, dark areas become bright.
    No parameters needed — result is always computed live.
  </div>
</div>
""", unsafe_allow_html=True)

r_neg = negative_transform(gray)
c1, c2, c3 = st.columns([CTRL, IMG, HIST], gap="medium")
with c1:
    st.markdown('<div class="ctrl-label">No Parameters</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="chips" style="margin-top:8px;">'
        '<div class="chip">Auto · always live</div>'
        '</div>',
        unsafe_allow_html=True
    )
with c2:
    st.markdown('<p class="img-label">Live Output</p>', unsafe_allow_html=True)
    st.image(r_neg, clamp=True, width="stretch")
with c3:
    st.markdown('<div class="hist-panel">', unsafe_allow_html=True)
    right_panel(r_neg, "dl2", "negative.png")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)


# ── 03 · LOGARITHMIC ─────────────────────────────────────
st.markdown("""
<div class="tx-wrap">
  <div class="tx-top">
    <span class="tx-name">03 · Logarithmic</span>
    <span class="tx-badge">s = C · log(1 + r)</span>
  </div>
  <div class="tx-hint">
    Stretches the dark end of the tonal range, revealing hidden detail in shadows.
    Ideal for underexposed or low-light images. Auto C scales to the image's max value.
  </div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([CTRL, IMG, HIST], gap="medium")
with c1:
    st.markdown('<div class="ctrl-label">Parameters</div>', unsafe_allow_html=True)
    auto_log = st.checkbox("Auto-compute C", value=True, key="auto_log")
    c_log    = st.slider("C  (scale constant)", 10.0, 100.0, 40.0, 1.0,
                         key="c_log", disabled=auto_log,
                         help="Only active when Auto-compute is turned off")
    r_log    = log_transform(gray, None if auto_log else c_log)
with c2:
    st.markdown('<p class="img-label">Live Output</p>', unsafe_allow_html=True)
    st.image(r_log, clamp=True, width="stretch")
with c3:
    st.markdown('<div class="hist-panel">', unsafe_allow_html=True)
    right_panel(r_log, "dl3", "log_transform.png")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)


# ── 04 · THRESHOLD ───────────────────────────────────────
st.markdown("""
<div class="tx-wrap">
  <div class="tx-top">
    <span class="tx-name">04 · Threshold</span>
    <span class="tx-badge">s = 255 if r ≥ t, else 0</span>
  </div>
  <div class="tx-hint">
    Pure black-and-white binarisation. Every pixel at or above the cut-off becomes white;
    below it becomes black. Drag the slider to see the image change live.
  </div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([CTRL, IMG, HIST], gap="medium")
with c1:
    st.markdown('<div class="ctrl-label">Parameters</div>', unsafe_allow_html=True)
    thresh = st.slider("Cut-off threshold  (t)", 0, 255, 128, 1, key="thresh",
                       help="Pixels ≥ t → white  |  Pixels < t → black")
    r_thr  = threshold_transform(gray, thresh)
    st.markdown(
        f'<div class="chips">'
        f'<div class="chip"><b>≥ {thresh}</b> &rarr; white</div>'
        f'<div class="chip"><b>&lt; {thresh}</b> &rarr; black</div>'
        f'</div>',
        unsafe_allow_html=True
    )
with c2:
    st.markdown('<p class="img-label">Live Output</p>', unsafe_allow_html=True)
    st.image(r_thr, clamp=True, width="stretch")
with c3:
    st.markdown('<div class="hist-panel">', unsafe_allow_html=True)
    right_panel(r_thr, "dl4", f"threshold_{thresh}.png")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)


# ── 05 · PIECEWISE LINEAR ────────────────────────────────
st.markdown("""
<div class="tx-wrap">
  <div class="tx-top">
    <span class="tx-name">05 · Piecewise Linear</span>
    <span class="tx-badge">contrast stretch</span>
  </div>
  <div class="tx-hint">
    Re-maps pixel intensities across three zones using two control points (r₁, s₁) and (r₂, s₂).
    Use this for fine-grained contrast and tonal sculpting.
  </div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([CTRL, IMG, HIST], gap="medium")
with c1:
    st.markdown('<div class="ctrl-label">Control Points</div>', unsafe_allow_html=True)
    pa, pb = st.columns(2, gap="small")
    with pa:
        r1 = st.slider("r₁  Input Low",   0, 253, 70,  1, key="r1")
        r2 = st.slider("r₂  Input High",  r1 + 1, 255, max(180, r1 + 2), 1, key="r2")
    with pb:
        s1 = st.slider("s₁  Output Low",  0, 255, 30,  1, key="s1")
        s2 = st.slider("s₂  Output High", 0, 255, 220, 1, key="s2")
    r_pw = piecewise_transform(gray, r1, s1, r2, s2)
    st.markdown(
        f'<div class="chips">'
        f'<div class="chip">({r1}, {s1}) &rarr; ({r2}, {s2})</div>'
        f'</div>',
        unsafe_allow_html=True
    )
with c2:
    st.markdown('<p class="img-label">Live Output</p>', unsafe_allow_html=True)
    st.image(r_pw, clamp=True, width="stretch")
with c3:
    st.markdown('<div class="hist-panel">', unsafe_allow_html=True)
    right_panel(r_pw, "dl5", "piecewise_linear.png")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)


# ── 06 · NTH ROOT ────────────────────────────────────────
st.markdown("""
<div class="tx-wrap">
  <div class="tx-top">
    <span class="tx-name">06 · Nth Root</span>
    <span class="tx-badge">s = r<sup>1/n</sup></span>
  </div>
  <div class="tx-hint">
    A generalised brightening transform — equivalent to gamma with γ = 1/N.
    Higher values of N give a stronger mid-tone lift and a softer image look.
  </div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([CTRL, IMG, HIST], gap="medium")
with c1:
    st.markdown('<div class="ctrl-label">Parameters</div>', unsafe_allow_html=True)
    nth  = st.slider("Root  (N)", 1.1, 10.0, 2.0, 0.1, key="nth",
                     help="Higher N = stronger brightening effect")
    r_nr = nth_root_transform(gray, nth)
    st.markdown(f'<div class="chips"><div class="chip"><b>N = {nth:.1f}</b></div></div>',
                unsafe_allow_html=True)
with c2:
    st.markdown('<p class="img-label">Live Output</p>', unsafe_allow_html=True)
    st.image(r_nr, clamp=True, width="stretch")
with c3:
    st.markdown('<div class="hist-panel">', unsafe_allow_html=True)
    right_panel(r_nr, "dl6", f"nth_root_{nth:.1f}.png")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)


# ── 07 · INVERSE LOG ─────────────────────────────────────
st.markdown("""
<div class="tx-wrap">
  <div class="tx-top">
    <span class="tx-name">07 · Inverse Log</span>
    <span class="tx-badge">s = exp(r) − 1</span>
  </div>
  <div class="tx-hint">
    Opposite of the log transform — amplifies bright pixel regions and compresses shadows.
    Best suited for high-key or overexposed images.
  </div>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns([CTRL, IMG, HIST], gap="medium")
with c1:
    st.markdown('<div class="ctrl-label">Parameters</div>', unsafe_allow_html=True)
    auto_il = st.checkbox("Auto-compute C", value=True, key="auto_il")
    c_il    = st.slider("C  (scale constant)", 10.0, 100.0, 40.0, 1.0,
                        key="c_il", disabled=auto_il,
                        help="Only active when Auto-compute is turned off")
    r_il    = inverse_log_transform(gray, None if auto_il else c_il)
with c2:
    st.markdown('<p class="img-label">Live Output</p>', unsafe_allow_html=True)
    st.image(r_il, clamp=True, width="stretch")
with c3:
    st.markdown('<div class="hist-panel">', unsafe_allow_html=True)
    right_panel(r_il, "dl7", "inverse_log.png")
    st.markdown('</div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  FOOTER
# ════════════════════════════════════════════════════════

st.markdown("""
<div style="margin-top:3.5rem; padding-top:1.25rem; border-top:1px solid #1e1e2e;
            display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
  <span style="font-family:'JetBrains Mono',monospace;font-size:0.65rem;
               color:#3a3a60;letter-spacing:0.1em;">
    PIXEL LAB · GRAYSCALE TRANSFORMATION STUDIO
  </span>
  <span style="font-family:'JetBrains Mono',monospace;font-size:0.65rem;color:#3a3a60;">
    Python 3 · Streamlit · NumPy · PIL · Matplotlib
  </span>
</div>
""", unsafe_allow_html=True)