import streamlit as st

st.set_page_config(
    page_title="سامانه جامع کارنامه | مدرسه هوش مصنوعی",
    page_icon="🎓",
    layout="centered"
)

# جدول تبدیل ارقام انگلیسی به فارسی (بدون حلقه for)
fa = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

# مقادیر پیش‌فرض تنظیمات در حافظه موقت صفحه
if "show_settings" not in st.session_state:
    st.session_state["show_settings"] = False
if "last_celebrated" not in st.session_state:
    st.session_state["last_celebrated"] = ""
if "cfg_theme" not in st.session_state:
    st.session_state["cfg_theme"] = "روشن (آبی تیره و سفید)"
if "cfg_font" not in st.session_state:
    st.session_state["cfg_font"] = "وزیرمتن (مدرن و خوانا)"
if "cfg_title_font" not in st.session_state:
    st.session_state["cfg_title_font"] = "لاله‌زار (رسمی و شاخص)"
if "cfg_size" not in st.session_state:
    st.session_state["cfg_size"] = "استاندارد"
if "cfg_chart_type" not in st.session_state:
    st.session_state["cfg_chart_type"] = "نمودار ستونی مقایسه‌ای"
if "cfg_overview" not in st.session_state:
    st.session_state["cfg_overview"] = True
if "cfg_notice" not in st.session_state:
    st.session_state["cfg_notice"] = True
if "cfg_effects" not in st.session_state:
    st.session_state["cfg_effects"] = True
if "cfg_avg_line" not in st.session_state:
    st.session_state["cfg_avg_line"] = True
if "cfg_teacher" not in st.session_state:
    st.session_state["cfg_teacher"] = True

# خواندن تنظیمات فعال
theme = st.session_state["cfg_theme"]
body_font_choice = st.session_state["cfg_font"]
title_font_choice = st.session_state["cfg_title_font"]
font_size_choice = st.session_state["cfg_size"]
chart_type_choice = st.session_state["cfg_chart_type"]
show_overview = st.session_state["cfg_overview"]
show_notice = st.session_state["cfg_notice"]
enable_effects = st.session_state["cfg_effects"]
show_avg_line = st.session_state["cfg_avg_line"]
show_teacher_note = st.session_state["cfg_teacher"]

# رنگ‌بندی بر اساس تم انتخابی
if theme == "روشن (آبی تیره و سفید)":
    bg_color = "#F4F7FB"
    card_bg = "#FFFFFF"
    soft_bg = "#EDF2F9"
    text_color = "#0D1B2A"
    muted_text = "#475569"
    accent_color = "#0F2A54"
    accent_hover = "#1E427E"
    class_bar_color = "#94A3B8"
    avg_line_color = "#D97706"
    grid_color = "#E2E8F0"
    btn_text = "#FFFFFF"
    border_color = "#CBD5E1"
    input_bg = "#FFFFFF"
    row_hover = "#EFF4FB"
    header_grad = "linear-gradient(135deg, #091A38 0%, #163A70 100%)"
    title_shadow = "0 2px 12px rgba(0, 0, 0, 0.25)"
    glow_color = "rgba(15, 42, 84, 0.14)"
else:
    bg_color = "#0A0A0C"
    card_bg = "#141418"
    soft_bg = "#1C1A14"
    text_color = "#F5E6B8"
    muted_text = "#C7B585"
    accent_color = "#D4AF37"
    accent_hover = "#F2CE5B"
    class_bar_color = "#6E5D32"
    avg_line_color = "#FFFFFF"
    grid_color = "#26231B"
    btn_text = "#0A0A0C"
    border_color = "#3F3418"
    input_bg = "#1C1C22"
    row_hover = "#1E1B12"
    header_grad = "linear-gradient(135deg, #111114 0%, #2C2208 50%, #111114 100%)"
    title_shadow = "0 0 18px rgba(212, 175, 55, 0.45)"
    glow_color = "rgba(212, 175, 55, 0.22)"

# تنظیم فونت انتخابی
if body_font_choice == "ساحل (نرم و دوستانه)":
    body_font = "'Sahel FD', 'Sahel', 'Vazirmatn FD', sans-serif"
    chart_font = "Sahel FD"
elif body_font_choice == "مرکزی (کلاسیک و رسمی)":
    body_font = "'Markazi Text', 'Vazirmatn FD', serif"
    chart_font = "Markazi Text"
else:
    body_font = "'Vazirmatn FD', 'Vazirmatn', sans-serif"
    chart_font = "Vazirmatn FD"

if title_font_choice == "لاله‌زار (رسمی و شاخص)":
    title_font = "'Lalezar', 'Vazirmatn FD', sans-serif"
else:
    title_font = body_font

if font_size_choice == "فشرده":
    base_size = "14px"
elif font_size_choice == "درشت":
    base_size = "17px"
else:
    base_size = "15.5px"

# ---------------------------------------------------------
# ۱. استایل دلباز، راست‌چین، فونت سراسری و حذف نوار مزاحم بالای صفحه
# ---------------------------------------------------------
st.markdown(f"""
<style>
:root {{
    --bg: {bg_color};
    --card-bg: {card_bg};
    --soft-bg: {soft_bg};
    --text: {text_color};
    --muted: {muted_text};
    --accent: {accent_color};
    --accent-hover: {accent_hover};
    --btn-text: {btn_text};
    --border: {border_color};
    --input-bg: {input_bg};
    --row-hover: {row_hover};
    --header-grad: {header_grad};
    --title-shadow: {title_shadow};
    --glow: {glow_color};
    --body-font: {body_font};
    --title-font: {title_font};
    --base-size: {base_size};
}}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Lalezar&family=Markazi+Text:wght@400;500;600;700&family=Vazirmatn:wght@300;400;500;600;700;800;900&display=swap');
@import url('https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/misc/Farsi-Digits/Vazirmatn-FD-font-face.css');
@import url('https://cdn.jsdelivr.net/gh/rastikerdar/sahel-font@v3.4.0/dist/Farsi-Digits/font-face-fd.css');

/* حذف کامل نوار نامرئی استریم‌لیت تا هرگز روی دکمه تنظیمات نیفتد */
header[data-testid="stHeader"],
#MainMenu,
footer {
    display: none !important;
}

/* اعمال فونت فارسی به تمام بخش‌های سایت */
html, body, .stApp,
.stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
.stApp div, .stApp label, .stApp button, .stApp input, .stApp textarea, .stApp select,
.stApp table, .stApp th, .stApp td, .stApp li, .stApp a, .stApp strong, .stApp small,
.stApp span:not([data-testid="stIconMaterial"]):not(.material-symbols-rounded),
div[data-baseweb="popover"] *,
div[data-testid="stToast"] *,
div[data-testid="stTooltipContent"] *,
#vg-tooltip-element, #vg-tooltip-element * {
    font-family: var(--body-font) !important;
}

[data-testid="stIconMaterial"],
.material-symbols-rounded {
    font-family: 'Material Symbols Rounded', 'Material Icons', sans-serif !important;
}

html, body, .stApp {
    direction: rtl;
    text-align: right;
    font-size: var(--base-size);
}

.stApp {
    background-color: var(--bg);
    color: var(--text);
    transition: background-color 0.4s ease, color 0.4s ease;
}

/* چیدمان دلباز، باز و استاندارد (بدون در هم رفتگی) */
.block-container {
    padding-top: 1.4rem !important;
    padding-bottom: 2.2rem !important;
    padding-left: 1.5rem !important;
    padding-right: 1.5rem !important;
    max-width: 1020px !important;
}

div[data-testid="stVerticalBlock"] {
    gap: 1rem !important;
}

div[data-testid="stHorizontalBlock"] {
    gap: 1rem !important;
}

/* انیمیشن‌های متنوع و غیرتکراری */
@keyframes bannerReveal {
    0% { opacity: 0; transform: scale(0.97); filter: blur(3px); }
    100% { opacity: 1; transform: scale(1); filter: blur(0); }
}

@keyframes rtlSlideIn {
    0% { opacity: 0; transform: translateX(24px); }
    100% { opacity: 1; transform: translateX(0); }
}

@keyframes fillBar {
    0% { width: 0%; }
}

@keyframes metricPop {
    0% { opacity: 0; transform: translateY(14px) scale(0.96); }
    100% { opacity: 1; transform: translateY(0) scale(1); }
}

@keyframes panelFade {
    0% { opacity: 0; transform: translateY(12px); }
    100% { opacity: 1; transform: translateY(0); }
}

.stApp h2, .stApp h3 {
    color: var(--text) !important;
    font-family: var(--title-font) !important;
    margin: 0.4rem 0 0.6rem 0 !important;
}

.stApp p, .stApp label,
div[data-testid="stRadio"] label,
div[data-testid="stRadio"] p,
div[data-testid="stSelectbox"] label,
div[data-testid="stSelectbox"] p,
div[data-testid="stCheckbox"] label,
div[data-testid="stCheckbox"] p,
div[data-testid="stSlider"] label,
div[data-testid="stSlider"] p {
    color: var(--text) !important;
}

/* نوار ابزار بالای صفحه */
.top-status-chip {
    background-color: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 9px 14px;
    text-align: center;
    font-size: 0.88rem;
    color: var(--muted) !important;
    box-shadow: 0 3px 10px var(--glow);
}

/* استایل دکمه‌ها (از جمله دکمه تنظیمات گوشه راست و دکمه دانلود) */
div.stButton > button,
div.stDownloadButton > button {
    background-color: var(--accent) !important;
    color: var(--btn-text) !important;
    border: 1px solid var(--accent) !important;
    border-radius: 12px !important;
    padding: 0.6rem 1.1rem !important;
    font-weight: 700 !important;
    font-size: 0.96rem !important;
    box-shadow: 0 4px 14px var(--glow);
    transition: transform 0.2s ease, box-shadow 0.2s ease, background-color 0.2s ease !important;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background-color: var(--accent-hover) !important;
    transform: translateY(-2px);
    box-shadow: 0 8px 20px var(--glow);
}

div.stButton > button p,
div.stDownloadButton > button p {
    color: var(--btn-text) !important;
    margin: 0 !important;
}

/* صفحه اختصاصی و بازِ تنظیمات */
.settings-header-box {
    background: var(--header-grad);
    border-radius: 18px;
    padding: 20px 24px;
    border: 1px solid var(--border);
    box-shadow: 0 6px 20px var(--glow);
    animation: panelFade 0.4s ease-out forwards;
}

div[data-testid="stMarkdownContainer"] .settings-header-box h2 {
    margin: 0 !important;
    color: #FFFFFF !important;
    font-family: var(--title-font) !important;
    font-size: 1.9rem !important;
}

div[data-testid="stMarkdownContainer"] .settings-header-box p {
    margin: 6px 0 0 0 !important;
    color: #FFFFFF !important;
    opacity: 0.92;
}

.settings-section-title {
    font-family: var(--title-font) !important;
    font-size: 1.25rem;
    color: var(--accent) !important;
    border-bottom: 2px solid var(--border);
    padding-bottom: 6px;
    margin: 10px 0 12px 0;
}

/* بنر بالای صفحه با عنوان سفید */
.hero-banner {
    position: relative;
    overflow: hidden;
    background: var(--header-grad);
    padding: 28px 24px;
    border-radius: 22px;
    border: 1px solid var(--border);
    text-align: center;
    box-shadow: 0 8px 24px var(--glow);
    animation: bannerReveal 0.65s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.hero-banner:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 30px var(--glow);
}

.hero-banner::after {
    content: "";
    position: absolute;
    top: 0;
    left: -130%;
    width: 55%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.18), transparent);
    transform: skewX(-25deg);
    transition: left 0.85s ease;
}

.hero-banner:hover::after {
    left: 140%;
}

div[data-testid="stMarkdownContainer"] .hero-banner .hero-title {
    margin: 0 !important;
    font-family: var(--title-font) !important;
    font-size: 2.45rem !important;
    font-weight: 400 !important;
    color: #FFFFFF !important;
    text-shadow: var(--title-shadow);
    line-height: 1.35;
}

div[data-testid="stMarkdownContainer"] .hero-banner .hero-subtitle {
    margin: 10px 0 0 0 !important;
    font-size: 1rem !important;
    color: #FFFFFF !important;
    opacity: 0.94;
}

.hero-badge-row {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 14px;
}

.hero-badge {
    display: inline-block;
    padding: 5px 14px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.28);
    color: #FFFFFF !important;
    font-size: 0.84rem;
}

/* تابلو اعلانات مدرسه */
.notice-board {
    background-color: var(--card-bg);
    border: 1px solid var(--border);
    border-right: 5px solid var(--accent);
    border-radius: 16px;
    padding: 16px 20px;
    box-shadow: 0 4px 16px var(--glow);
    animation: panelFade 0.55s ease-out forwards;
}

.notice-header {
    font-weight: 800;
    color: var(--accent) !important;
    font-size: 1.05rem;
    margin-bottom: 10px;
}

.notice-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 12px;
}

.notice-item {
    background-color: var(--soft-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 10px 14px;
    font-size: 0.9rem;
    line-height: 1.65;
    color: var(--text) !important;
}

/* نوار آمار کلی کلاس */
.overview-strip {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 14px;
}

.overview-item {
    background-color: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 16px 14px;
    text-align: center;
    box-shadow: 0 4px 14px var(--glow);
    transition: transform 0.25s ease, border-color 0.25s ease;
}

.overview-item:hover {
    transform: translateY(-3px);
    border-color: var(--accent);
}

.overview-num {
    font-size: 1.45rem;
    font-weight: 800;
    color: var(--accent) !important;
}

.overview-lbl {
    font-size: 0.85rem;
    color: var(--muted) !important;
    margin-top: 4px;
}

/* کارت مشخصات دانش‌آموز */
.student-card {
    background-color: var(--card-bg);
    border: 1.5px solid var(--accent);
    border-radius: 20px;
    padding: 22px 26px;
    box-shadow: 0 6px 22px var(--glow);
    animation: rtlSlideIn 0.55s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

.student-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    border-bottom: 1px solid var(--border);
    padding-bottom: 14px;
    margin-bottom: 16px;
}

div[data-testid="stMarkdownContainer"] .student-card h3 {
    margin: 0 !important;
    font-family: var(--title-font) !important;
    font-size: 1.85rem !important;
    font-weight: 400 !important;
    color: var(--accent) !important;
}

.status-pill {
    padding: 6px 16px;
    border-radius: 999px;
    background-color: var(--soft-bg);
    border: 1px solid var(--accent);
    color: var(--accent) !important;
    font-weight: 700;
    font-size: 0.92rem;
}

.meta-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 12px;
    margin-bottom: 18px;
}

.meta-box {
    background-color: var(--soft-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 12px 10px;
    text-align: center;
}

.meta-label {
    font-size: 0.8rem;
    color: var(--muted) !important;
    display: block;
    margin-bottom: 4px;
}

.meta-val {
    font-size: 0.98rem;
    font-weight: 700;
    color: var(--text) !important;
}

.progress-row {
    display: flex;
    justify-content: space-between;
    font-size: 0.92rem;
    margin-bottom: 8px;
    color: var(--text) !important;
}

.progress-track {
    width: 100%;
    height: 11px;
    background-color: var(--border);
    border-radius: 999px;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, var(--accent), var(--accent-hover));
    border-radius: 999px;
    animation: fillBar 1s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

/* باکس‌های تحلیلی و توضیح دبیر */
.info-panel {
    background-color: var(--card-bg);
    border: 1px solid var(--border);
    border-right: 5px solid var(--accent);
    border-radius: 16px;
    padding: 18px 20px;
    box-shadow: 0 4px 16px var(--glow);
    animation: panelFade 0.55s ease-out forwards;
}

.info-panel-title {
    font-weight: 800;
    color: var(--accent) !important;
    font-size: 1.04rem;
    margin-bottom: 8px;
}

.info-panel-body {
    color: var(--text) !important;
    font-size: 0.95rem;
    line-height: 1.85;
}

.mini-stat-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 14px;
}

.mini-stat-card {
    background-color: var(--soft-bg);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 16px 14px;
    text-align: center;
}

.mini-stat-num {
    font-size: 1.4rem;
    font-weight: 800;
    color: var(--accent) !important;
}

.mini-stat-lbl {
    font-size: 0.85rem;
    color: var(--muted) !important;
    margin-top: 6px;
}

/* منوی انتخاب و جست‌وجو */
div[data-baseweb="select"] > div {
    background-color: var(--input-bg) !important;
    border: 2px solid var(--border) !important;
    border-radius: 14px !important;
    color: var(--text) !important;
    min-height: 46px !important;
    transition: all 0.25s ease;
}

div[data-baseweb="select"] > div:focus-within {
    border-color: var(--accent) !important;
    box-shadow: 0 0 14px var(--glow) !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] input {
    color: var(--text) !important;
    -webkit-text-fill-color: var(--text) !important;
}

div[data-baseweb="popover"] ul[role="listbox"] {
    background-color: var(--card-bg) !important;
    border: 1px solid var(--border) !important;
}

div[data-baseweb="popover"] li[role="option"] {
    background-color: var(--card-bg) !important;
    color: var(--text) !important;
    direction: rtl;
    text-align: right;
    padding: 10px 14px !important;
}

div[data-baseweb="popover"] li[role="option"]:hover {
    background-color: var(--row-hover) !important;
}

/* تب‌های کارنامه با فضای باز و خوانا */
div[data-baseweb="tab-list"] {
    gap: 8px;
    flex-wrap: wrap;
    background-color: var(--soft-bg);
    padding: 8px;
    border-radius: 16px;
    border: 1px solid var(--border);
    margin: 6px 0 10px 0;
}

button[data-baseweb="tab"] {
    flex: 1 1 150px;
    border-radius: 11px !important;
    padding: 10px 14px !important;
    color: var(--text) !important;
    font-weight: 600 !important;
    transition: all 0.2s ease;
}

button[data-baseweb="tab"][aria-selected="true"] {
    background-color: var(--accent) !important;
    color: var(--btn-text) !important;
}

button[data-baseweb="tab"][aria-selected="true"] p {
    color: var(--btn-text) !important;
    font-weight: 700 !important;
}

/* کارت‌های آماری با فضای کافی */
div[data-testid="stMetric"] {
    background-color: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 16px 14px;
    text-align: center;
    box-shadow: 0 4px 14px var(--glow);
    opacity: 0;
    animation: metricPop 0.5s ease-out forwards;
    transition: transform 0.25s ease, border-color 0.25s ease;
}

div[data-testid="stColumn"]:nth-child(1) div[data-testid="stMetric"] { animation-delay: 0.05s; }
div[data-testid="stColumn"]:nth-child(2) div[data-testid="stMetric"] { animation-delay: 0.14s; }
div[data-testid="stColumn"]:nth-child(3) div[data-testid="stMetric"] { animation-delay: 0.23s; }
div[data-testid="stColumn"]:nth-child(4) div[data-testid="stMetric"] { animation-delay: 0.32s; }

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: var(--accent);
}

div[data-testid="stMetricValue"] {
    color: var(--accent) !important;
    font-weight: 800 !important;
    font-size: 1.7rem !important;
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricDelta"] {
    justify-content: center;
}

/* جدول نمره‌ها */
div[data-testid="stTable"] {
    animation: panelFade 0.6s ease-out forwards;
}

div[data-testid="stTable"] table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    border-radius: 16px;
    overflow: hidden;
    border: 1px solid var(--border);
    background-color: var(--card-bg);
    box-shadow: 0 6px 20px var(--glow);
}

div[data-testid="stTable"] thead tr th {
    background-color: var(--accent) !important;
    color: var(--btn-text) !important;
    text-align: center !important;
    font-weight: 700 !important;
    padding: 13px 10px !important;
}

div[data-testid="stTable"] tbody tr td,
div[data-testid="stTable"] tbody tr th {
    background-color: var(--card-bg) !important;
    color: var(--text) !important;
    text-align: center !important;
    padding: 12px 10px !important;
    border-top: 1px solid var(--border) !important;
    font-weight: 600;
    transition: background-color 0.2s ease;
}

div[data-testid="stTable"] tbody tr:hover td,
div[data-testid="stTable"] tbody tr:hover th {
    background-color: var(--row-hover) !important;
}

/* نمودار مقایسه‌ای */
div[data-testid="stVegaLiteChart"] {
    background-color: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 18px 16px 10px 16px;
    box-shadow: 0 6px 20px var(--glow);
    animation: panelFade 0.65s ease-out forwards;
}

.chart-legend {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 18px;
    margin: 6px 0 12px 0;
    font-size: 0.92rem;
    color: var(--text);
}

.legend-item {
    display: inline-flex;
    align-items: center;
    gap: 7px;
}

.legend-dot {
    width: 13px;
    height: 13px;
    border-radius: 4px;
    display: inline-block;
}

.legend-dash {
    width: 22px;
    height: 0;
    border-top: 3px dashed;
    display: inline-block;
}

/* فوتر و بخش لایسنس رسمی در انتهای صفحه */
.license-footer {
    margin-top: 22px;
    padding: 20px 22px;
    background-color: var(--card-bg);
    border: 1px solid var(--border);
    border-top: 4px solid var(--accent);
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 5px 18px var(--glow);
}

.license-top {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 10px;
}

.license-brand {
    font-family: var(--title-font) !important;
    font-size: 1.35rem;
    color: var(--accent) !important;
    font-weight: 400;
}

.license-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 999px;
    background-color: var(--soft-bg);
    border: 1px solid var(--accent);
    color: var(--accent) !important;
    font-size: 0.82rem;
    font-weight: 700;
}

.license-maker {
    font-size: 0.98rem;
    color: var(--text) !important;
    margin-bottom: 6px;
}

.license-legal {
    font-size: 0.82rem;
    color: var(--muted) !important;
    line-height: 1.75;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# ۲. نوار بالای صفحه: دکمه تنظیمات دقیقاً در گوشه سمت راست
# ---------------------------------------------------------
top_right, top_spacer, top_left = st.columns([1.4, 2.8, 1.8])

with top_right:
    if st.session_state["show_settings"]:
        if st.button("✖️ بستن تنظیمات", key="toggle_settings_btn", use_container_width=True):
            st.session_state["show_settings"] = False
            st.rerun()
    else:
        if st.button("⚙️ تنظیمات", key="toggle_settings_btn", use_container_width=True):
            st.session_state["show_settings"] = True
            st.rerun()

with top_left:
    st.markdown('<div class="top-status-chip">🏛️ مدرسه هوش مصنوعی • نسخه ۳.۰</div>', unsafe_allow_html=True)

# ---------------------------------------------------------
# ۳. صفحه اختصاصی و کامل تنظیمات (باز و بدون شلوغی)
# ---------------------------------------------------------
if st.session_state["show_settings"]:
    st.markdown("""
    <div class="settings-header-box">
        <h2>⚙️ تنظیمات و شخصی‌سازی سامانه</h2>
        <p>ظاهر، فونت، اندازه نوشته‌ها، نوع نمودار و بخش‌های قابل نمایش سایت را آزادانه تنظیم کنید.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="settings-section-title">🎨 ظاهر و رنگ‌بندی</div>', unsafe_allow_html=True)
    c_set1, c_set2 = st.columns(2)

    with c_set1:
        theme_opts = ["روشن (آبی تیره و سفید)", "تیره (طلایی و مشکی)"]
        new_theme = st.radio(
            "انتخاب تم سامانه:",
            theme_opts,
            index=theme_opts.index(st.session_state["cfg_theme"])
        )
        if new_theme != st.session_state["cfg_theme"]:
            st.session_state["cfg_theme"] = new_theme
            st.rerun()

    with c_set2:
        size_opts = ["فشرده", "استاندارد", "درشت"]
        new_size = st.radio(
            "اندازه نوشته‌های کل سایت:",
            size_opts,
            index=size_opts.index(st.session_state["cfg_size"]),
            horizontal=True
        )
        if new_size != st.session_state["cfg_size"]:
            st.session_state["cfg_size"] = new_size
            st.rerun()

    st.markdown('<div class="settings-section-title">✍️ فونت و نوع نمودار</div>', unsafe_allow_html=True)
    c_set3, c_set4 = st.columns(2)

    with c_set3:
        font_opts = ["وزیرمتن (مدرن و خوانا)", "ساحل (نرم و دوستانه)", "مرکزی (کلاسیک و رسمی)"]
        new_font = st.selectbox(
            "فونت اصلی متن‌های سایت:",
            font_opts,
            index=font_opts.index(st.session_state["cfg_font"])
        )
        if new_font != st.session_state["cfg_font"]:
            st.session_state["cfg_font"] = new_font
            st.rerun()

        tfont_opts = ["لاله‌زار (رسمی و شاخص)", "هماهنگ با فونت متن"]
        new_tfont = st.radio(
            "فونت تیترها و عنوان اصلی:",
            tfont_opts,
            index=tfont_opts.index(st.session_state["cfg_title_font"]),
            horizontal=True
        )
        if new_tfont != st.session_state["cfg_title_font"]:
            st.session_state["cfg_title_font"] = new_tfont
            st.rerun()

    with c_set4:
        chart_opts = ["نمودار ستونی مقایسه‌ای", "نمودار خطی روند نمره‌ها"]
        new_chart = st.radio(
            "مدل نمایش نمودار کارنامه:",
            chart_opts,
            index=chart_opts.index(st.session_state["cfg_chart_type"])
        )
        if new_chart != st.session_state["cfg_chart_type"]:
            st.session_state["cfg_chart_type"] = new_chart
            st.rerun()

    st.markdown('<div class="settings-section-title">🧩 نمایش یا مخفی کردن بخش‌های سایت</div>', unsafe_allow_html=True)
    c_tog1, c_tog2 = st.columns(2)

    with c_tog1:
        v_overview = st.toggle("نمایش نوار آمار کلی کلاس در صفحه اصلی", value=st.session_state["cfg_overview"])
        v_notice = st.toggle("نمایش تابلو اعلانات و تقویم امتحانات", value=st.session_state["cfg_notice"])
        v_effects = st.toggle("نمایش افکت‌های تشویقی (بادکنک و برف)", value=st.session_state["cfg_effects"])

    with c_tog2:
        v_avg_line = st.toggle("نمایش خط‌چین معدل روی نمودار", value=st.session_state["cfg_avg_line"])
        v_teacher = st.toggle("نمایش باکس یادداشت و ارزیابی دبیر", value=st.session_state["cfg_teacher"])

    if (
        v_overview != st.session_state["cfg_overview"]
        or v_notice != st.session_state["cfg_notice"]
        or v_effects != st.session_state["cfg_effects"]
        or v_avg_line != st.session_state["cfg_avg_line"]
        or v_teacher != st.session_state["cfg_teacher"]
    ):
        st.session_state["cfg_overview"] = v_overview
        st.session_state["cfg_notice"] = v_notice
        st.session_state["cfg_effects"] = v_effects
        st.session_state["cfg_avg_line"] = v_avg_line
        st.session_state["cfg_teacher"] = v_teacher
        st.rerun()

    b_col1, b_col2 = st.columns(2)
    with b_col1:
        if st.button("✅ ذخیره و بازگشت به سامانه", use_container_width=True):
            st.session_state["show_settings"] = False
            st.rerun()
    with b_col2:
        if st.button("🔄 بازنشانی تنظیمات به پیش‌فرض", use_container_width=True):
            st.session_state["cfg_theme"] = "روشن (آبی تیره و سفید)"
            st.session_state["cfg_font"] = "وزیرمتن (مدرن و خوانا)"
            st.session_state["cfg_title_font"] = "لاله‌زار (رسمی و شاخص)"
            st.session_state["cfg_size"] = "استاندارد"
            st.session_state["cfg_chart_type"] = "نمودار ستونی مقایسه‌ای"
            st.session_state["cfg_overview"] = True
            st.session_state["cfg_notice"] = True
            st.session_state["cfg_effects"] = True
            st.session_state["cfg_avg_line"] = True
            st.session_state["cfg_teacher"] = True
            st.rerun()

# ---------------------------------------------------------
# ۴. صفحه اصلی سامانه کارنامه (وقتی صفحه تنظیمات بسته است)
# ---------------------------------------------------------
else:
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-title" style="color: #FFFFFF !important;">🎓 سامانه رسمی مشاهده کارنامه</div>
        <div class="hero-subtitle" style="color: #FFFFFF !important;">مدرسه هوش مصنوعی — کارنامه کامل، رتبه‌بندی کلاس، مقایسه همکلاسی‌ها و شبیه‌ساز معدل</div>
        <div class="hero-badge-row">
            <span class="hero-badge">📅 سال تحصیلی ۱۴۰۵–۱۴۰۶</span>
            <span class="hero-badge">📘 پایه دهم ریاضی (نوبت اول)</span>
            <span class="hero-badge">🔓 دسترسی آزاد بدون ثبت‌نام</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # اطلاعات کامل ۸ دانش‌آموز (تمام نمره‌ها صحیح، رند و بدون اعشار)
    students = {
        "فرزاد نوید": {
            "کد": "۱۴۰۵-۱۰۱",
            "کلاس": "دهم ریاضی - الف",
            "انضباط": 20,
            "غیبت": 0,
            "توضیح_معلم": "مشارکت کلاسی فوق‌العاده، نظم عالی در تحویل تمرین‌ها و تسلط چشمگیر در دروس تخصصی و برنامه‌نویسی.",
            "نمرات": {
                "ریاضی": 20,
                "فیزیک": 19,
                "شیمی": 19,
                "ادبیات": 20,
                "زبان انگلیسی": 19,
                "کامپیوتر": 20
            }
        },
        "محمد طاها جمشیدی": {
            "کد": "۱۴۰۵-۱۰۲",
            "کلاس": "دهم ریاضی - الف",
            "انضباط": 20,
            "غیبت": 1,
            "توضیح_معلم": "پیشرفت بسیار خوبی نسبت به ماه گذشته داشته است؛ با تمرین بیشتر روی مسائل فیزیک به‌راحتی به جمع ممتازها می‌رسد.",
            "نمرات": {
                "ریاضی": 18,
                "فیزیک": 18,
                "شیمی": 18,
                "ادبیات": 19,
                "زبان انگلیسی": 18,
                "کامپیوتر": 19
            }
        },
        "امیرحسین کامرانی": {
            "کد": "۱۴۰۵-۱۰۳",
            "کلاس": "دهم ریاضی - الف",
            "انضباط": 20,
            "غیبت": 0,
            "توضیح_معلم": "دقت بالا در حل مسائل تحلیلی و تعادل عالی بین همه دروس. یکی از الگوهای منظم و پرتلاش کلاس.",
            "نمرات": {
                "ریاضی": 20,
                "فیزیک": 19,
                "شیمی": 19,
                "ادبیات": 20,
                "زبان انگلیسی": 20,
                "کامپیوتر": 20
            }
        },
        "امیرعلی محمدی": {
            "کد": "۱۴۰۵-۱۰۴",
            "کلاس": "دهم ریاضی - الف",
            "انضباط": 19,
            "غیبت": 2,
            "توضیح_معلم": "استعداد بسیار خوبی در کامپیوتر و ادبیات دارد؛ با مرور هفتگی شیمی و ریاضی معدلش جهش قابل توجهی خواهد کرد.",
            "نمرات": {
                "ریاضی": 17,
                "فیزیک": 17,
                "شیمی": 16,
                "ادبیات": 18,
                "زبان انگلیسی": 17,
                "کامپیوتر": 19
            }
        },
        "متین تاجیک": {
            "کد": "۱۴۰۵-۱۰۵",
            "کلاس": "دهم ریاضی - الف",
            "انضباط": 20,
            "غیبت": 1,
            "توضیح_معلم": "عملکرد پایدار و بسیار خوب در تمامی آزمون‌ها. تمرکز بیشتر روی جزئیات درس شیمی نتیجه را بی‌نقص می‌کند.",
            "نمرات": {
                "ریاضی": 19,
                "فیزیک": 18,
                "شیمی": 18,
                "ادبیات": 19,
                "زبان انگلیسی": 19,
                "کامپیوتر": 19
            }
        },
        "صدرا فاطمیان": {
            "کد": "۱۴۰۵-۱۰۶",
            "کلاس": "دهم ریاضی - الف",
            "انضباط": 20,
            "غیبت": 0,
            "توضیح_معلم": "درک عمیقی از مفاهیم علمی به‌ویژه شیمی و فیزیک دارد؛ تقویت لغات زبان و ادبیات معدل او را به ۱۹ و ۲۰ می‌رساند.",
            "نمرات": {
                "ریاضی": 18,
                "فیزیک": 18,
                "شیمی": 19,
                "ادبیات": 17,
                "زبان انگلیسی": 17,
                "کامپیوتر": 19
            }
        },
        "امیر علی بابایی": {
            "کد": "۱۴۰۵-۱۰۷",
            "کلاس": "دهم ریاضی - الف",
            "انضباط": 19,
            "غیبت": 2,
            "توضیح_معلم": "خلاقیت بالایی در کارهای عملی و کامپیوتر دارد. با برنامه‌ریزی منظم‌تر برای شیمی و ریاضی قطعاً نتایج درخشانی می‌گیرد.",
            "نمرات": {
                "ریاضی": 16,
                "فیزیک": 16,
                "شیمی": 15,
                "ادبیات": 17,
                "زبان انگلیسی": 16,
                "کامپیوتر": 18
            }
        },
        "سید علی اکبر رضایی": {
            "کد": "۱۴۰۵-۱۰۸",
            "کلاس": "دهم ریاضی - الف",
            "انضباط": 20,
            "غیبت": 0,
            "توضیح_معلم": "بسیار دقیق، بااخلاق و کوشا. تسلط فوق‌العاده روی فیزیک، ادبیات و کامپیوتر تحسین‌برانگیز است.",
            "نمرات": {
                "ریاضی": 19,
                "فیزیک": 20,
                "شیمی": 18,
                "ادبیات": 20,
                "زبان انگلیسی": 19,
                "کامپیوتر": 20
            }
        }
    }

    # محاسبه میانگین رند هر درس در کل کلاس (بدون اعشار و بدون حلقه for)
    avg_riazi = round((
        students["فرزاد نوید"]["نمرات"]["ریاضی"] +
        students["محمد طاها جمشیدی"]["نمرات"]["ریاضی"] +
        students["امیرحسین کامرانی"]["نمرات"]["ریاضی"] +
        students["امیرعلی محمدی"]["نمرات"]["ریاضی"] +
        students["متین تاجیک"]["نمرات"]["ریاضی"] +
        students["صدرا فاطمیان"]["نمرات"]["ریاضی"] +
        students["امیر علی بابایی"]["نمرات"]["ریاضی"] +
        students["سید علی اکبر رضایی"]["نمرات"]["ریاضی"]
    ) / 8)

    avg_fizik = round((
        students["فرزاد نوید"]["نمرات"]["فیزیک"] +
        students["محمد طاها جمشیدی"]["نمرات"]["فیزیک"] +
        students["امیرحسین کامرانی"]["نمرات"]["فیزیک"] +
        students["امیرعلی محمدی"]["نمرات"]["فیزیک"] +
        students["متین تاجیک"]["نمرات"]["فیزیک"] +
        students["صدرا فاطمیان"]["نمرات"]["فیزیک"] +
        students["امیر علی بابایی"]["نمرات"]["فیزیک"] +
        students["سید علی اکبر رضایی"]["نمرات"]["فیزیک"]
    ) / 8)

    avg_shimi = round((
        students["فرزاد نوید"]["نمرات"]["شیمی"] +
        students["محمد طاها جمشیدی"]["نمرات"]["شیمی"] +
        students["امیرحسین کامرانی"]["نمرات"]["شیمی"] +
        students["امیرعلی محمدی"]["نمرات"]["شیمی"] +
        students["متین تاجیک"]["نمرات"]["شیمی"] +
        students["صدرا فاطمیان"]["نمرات"]["شیمی"] +
        students["امیر علی بابایی"]["نمرات"]["شیمی"] +
        students["سید علی اکبر رضایی"]["نمرات"]["شیمی"]
    ) / 8)

    avg_adabiat = round((
        students["فرزاد نوید"]["نمرات"]["ادبیات"] +
        students["محمد طاها جمشیدی"]["نمرات"]["ادبیات"] +
        students["امیرحسین کامرانی"]["نمرات"]["ادبیات"] +
        students["امیرعلی محمدی"]["نمرات"]["ادبیات"] +
        students["متین تاجیک"]["نمرات"]["ادبیات"] +
        students["صدرا فاطمیان"]["نمرات"]["ادبیات"] +
        students["امیر علی بابایی"]["نمرات"]["ادبیات"] +
        students["سید علی اکبر رضایی"]["نمرات"]["ادبیات"]
    ) / 8)

    avg_zaban = round((
        students["فرزاد نوید"]["نمرات"]["زبان انگلیسی"] +
        students["محمد طاها جمشیدی"]["نمرات"]["زبان انگلیسی"] +
        students["امیرحسین کامرانی"]["نمرات"]["زبان انگلیسی"] +
        students["امیرعلی محمدی"]["نمرات"]["زبان انگلیسی"] +
        students["متین تاجیک"]["نمرات"]["زبان انگلیسی"] +
        students["صدرا فاطمیان"]["نمرات"]["زبان انگلیسی"] +
        students["امیر علی بابایی"]["نمرات"]["زبان انگلیسی"] +
        students["سید علی اکبر رضایی"]["نمرات"]["زبان انگلیسی"]
    ) / 8)

    avg_comp = round((
        students["فرزاد نوید"]["نمرات"]["کامپیوتر"] +
        students["محمد طاها جمشیدی"]["نمرات"]["کامپیوتر"] +
        students["امیرحسین کامرانی"]["نمرات"]["کامپیوتر"] +
        students["امیرعلی محمدی"]["نمرات"]["کامپیوتر"] +
        students["متین تاجیک"]["نمرات"]["کامپیوتر"] +
        students["صدرا فاطمیان"]["نمرات"]["کامپیوتر"] +
        students["امیر علی بابایی"]["نمرات"]["کامپیوتر"] +
        students["سید علی اکبر رضایی"]["نمرات"]["کامپیوتر"]
    ) / 8)

    class_moadel = round((avg_riazi + avg_fizik + avg_shimi + avg_adabiat + avg_zaban + avg_comp) / 6)

    # مجموع نمرات، معدل رند و رتبه هر ۸ دانش‌آموز (بدون حلقه for)
    s1 = sum(students["فرزاد نوید"]["نمرات"].values())
    s2 = sum(students["محمد طاها جمشیدی"]["نمرات"].values())
    s3 = sum(students["امیرحسین کامرانی"]["نمرات"].values())
    s4 = sum(students["امیرعلی محمدی"]["نمرات"].values())
    s5 = sum(students["متین تاجیک"]["نمرات"].values())
    s6 = sum(students["صدرا فاطمیان"]["نمرات"].values())
    s7 = sum(students["امیر علی بابایی"]["نمرات"].values())
    s8 = sum(students["سید علی اکبر رضایی"]["نمرات"].values())

    r1 = 1 + int(s2 > s1) + int(s3 > s1) + int(s4 > s1) + int(s5 > s1) + int(s6 > s1) + int(s7 > s1) + int(s8 > s1)
    r2 = 1 + int(s1 > s2) + int(s3 > s2) + int(s4 > s2) + int(s5 > s2) + int(s6 > s2) + int(s7 > s2) + int(s8 > s2)
    r3 = 1 + int(s1 > s3) + int(s2 > s3) + int(s4 > s3) + int(s5 > s3) + int(s6 > s3) + int(s7 > s3) + int(s8 > s3)
    r4 = 1 + int(s1 > s4) + int(s2 > s4) + int(s3 > s4) + int(s5 > s4) + int(s6 > s4) + int(s7 > s4) + int(s8 > s4)
    r5 = 1 + int(s1 > s5) + int(s2 > s5) + int(s3 > s5) + int(s4 > s5) + int(s6 > s5) + int(s7 > s5) + int(s8 > s5)
    r6 = 1 + int(s1 > s6) + int(s2 > s6) + int(s3 > s6) + int(s4 > s6) + int(s5 > s6) + int(s7 > s6) + int(s8 > s6)
    r7 = 1 + int(s1 > s7) + int(s2 > s7) + int(s3 > s7) + int(s4 > s7) + int(s5 > s7) + int(s6 > s7) + int(s8 > s7)
    r8 = 1 + int(s1 > s8) + int(s2 > s8) + int(s3 > s8) + int(s4 > s8) + int(s5 > s8) + int(s6 > s8) + int(s7 > s8)

    top_moadel = round(max(s1, s2, s3, s4, s5, s6, s7, s8) / 6)

    # تابلو اعلانات و تقویم امتحانات مدرسه (قابل کنترل از تنظیمات)
    if show_notice:
        st.markdown("""
        <div class="notice-board">
            <div class="notice-header">📢 تابلو اعلانات و برنامه مدرسه هوش مصنوعی</div>
            <div class="notice-grid">
                <div class="notice-item">📌 <strong>تحویل پروژه پایتون:</strong> یکشنبه هفته آینده ساعت ۱۰ صبح</div>
                <div class="notice-item">🗓️ <strong>شروع امتحانات نوبت دوم:</strong> اول خرداد ۱۴۰۶</div>
                <div class="notice-item">🏅 <strong>کارگاه هوش مصنوعی:</strong> پنج‌شنبه‌ها ساعت ۱۶ در آزمایشگاه کامپیوتر</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # نوار آمار کلی کلاس (قابل کنترل از تنظیمات)
    if show_overview:
        st.markdown(f"""
        <div class="overview-strip">
            <div class="overview-item">
                <div class="overview-num">۸ نفر</div>
                <div class="overview-lbl">تعداد دانش‌آموزان کلاس</div>
            </div>
            <div class="overview-item">
                <div class="overview-num">۶ درس</div>
                <div class="overview-lbl">تعداد دروس ثبت‌شده</div>
            </div>
            <div class="overview-item">
                <div class="overview-num">{str(class_moadel).translate(fa)} از ۲۰</div>
                <div class="overview-lbl">میانگین کل کلاس</div>
            </div>
            <div class="overview-item">
                <div class="overview-num">{str(top_moadel).translate(fa)} از ۲۰</div>
                <div class="overview-lbl">بالاترین معدل کلاس</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # انتخاب یا جست‌وجوی مستقیم نام دانش‌آموز
    student_names = [
        "فرزاد نوید",
        "محمد طاها جمشیدی",
        "امیرحسین کامرانی",
        "امیرعلی محمدی",
        "متین تاجیک",
        "صدرا فاطمیان",
        "امیر علی بابایی",
        "سید علی اکبر رضایی"
    ]

    selected_name = st.selectbox(
        "👤 نام و نام خانوادگی دانش‌آموز را انتخاب کنید (یا داخل کادر تایپ کنید):",
        ["— نام خود را برای مشاهده کارنامه انتخاب کنید —"] + student_names
    )

    if selected_name in students:
        info = students[selected_name]
        nomreha = info["نمرات"]

        jam_nomre = (
            nomreha["ریاضی"] + nomreha["فیزیک"] + nomreha["شیمی"] +
            nomreha["ادبیات"] + nomreha["زبان انگلیسی"] + nomreha["کامپیوتر"]
        )
        moadel_round = round(jam_nomre / 6)
        moadel_percent = round((jam_nomre / 120) * 100)
        ekhtelaf_class = moadel_round - class_moadel

        rotbe = (
            1 + int(s1 > jam_nomre) + int(s2 > jam_nomre) + int(s3 > jam_nomre) +
            int(s4 > jam_nomre) + int(s5 > jam_nomre) + int(s6 > jam_nomre) +
            int(s7 > jam_nomre) + int(s8 > jam_nomre)
        )

        max_nomre = max(
            nomreha["ریاضی"], nomreha["فیزیک"], nomreha["شیمی"],
            nomreha["ادبیات"], nomreha["زبان انگلیسی"], nomreha["کامپیوتر"]
        )
        min_nomre = min(
            nomreha["ریاضی"], nomreha["فیزیک"], nomreha["شیمی"],
            nomreha["ادبیات"], nomreha["زبان انگلیسی"], nomreha["کامپیوتر"]
        )

        if nomreha["ریاضی"] == max_nomre:
            best_dars = "ریاضی"
        elif nomreha["فیزیک"] == max_nomre:
            best_dars = "فیزیک"
        elif nomreha["شیمی"] == max_nomre:
            best_dars = "شیمی"
        elif nomreha["ادبیات"] == max_nomre:
            best_dars = "ادبیات"
        elif nomreha["زبان انگلیسی"] == max_nomre:
            best_dars = "زبان انگلیسی"
        else:
            best_dars = "کامپیوتر"

        if nomreha["ریاضی"] == min_nomre:
            worst_dars = "ریاضی"
        elif nomreha["فیزیک"] == min_nomre:
            worst_dars = "فیزیک"
        elif nomreha["شیمی"] == min_nomre:
            worst_dars = "شیمی"
        elif nomreha["ادبیات"] == min_nomre:
            worst_dars = "ادبیات"
        elif nomreha["زبان انگلیسی"] == min_nomre:
            worst_dars = "زبان انگلیسی"
        else:
            worst_dars = "کامپیوتر"

        momtaz_count = (
            int(nomreha["ریاضی"] >= 18) + int(nomreha["فیزیک"] >= 18) +
            int(nomreha["شیمی"] >= 18) + int(nomreha["ادبیات"] >= 18) +
            int(nomreha["زبان انگلیسی"] >= 18) + int(nomreha["کامپیوتر"] >= 18)
        )
        above_class_count = (
            int(nomreha["ریاضی"] >= avg_riazi) + int(nomreha["فیزیک"] >= avg_fizik) +
            int(nomreha["شیمی"] >= avg_shimi) + int(nomreha["ادبیات"] >= avg_adabiat) +
            int(nomreha["زبان انگلیسی"] >= avg_zaban) + int(nomreha["کامپیوتر"] >= avg_comp)
        )

        moadel_fa = str(moadel_round).translate(fa)
        percent_fa = str(moadel_percent).translate(fa)
        rotbe_fa = str(rotbe).translate(fa)
        max_fa = str(max_nomre).translate(fa)
        min_fa = str(min_nomre).translate(fa)
        class_moadel_fa = str(class_moadel).translate(fa)
        enzebat_fa = str(info["انضباط"]).translate(fa)
        gheybat_fa = str(info["غیبت"]).translate(fa)
        momtaz_fa = str(momtaz_count).translate(fa)
        above_class_fa = str(above_class_count).translate(fa)
        jam_fa = str(jam_nomre).translate(fa)

        # اجرای افکت تشویقی فقط یک‌بار هنگام انتخاب دانش‌آموز جدید
        is_new_student = (st.session_state["last_celebrated"] != selected_name)
        if is_new_student:
            st.session_state["last_celebrated"] = selected_name

        if moadel_round >= 19:
            vaziat = "ممتاز و رتبه برتر 🏆"
            if is_new_student and enable_effects:
                st.balloons()
                st.toast(f"تبریک {selected_name}! رتبه {rotbe_fa} کلاس با معدل {moadel_fa} 🏆", icon="🌟")
        elif moadel_round >= 18:
            vaziat = "عالی و تحسین‌برانگیز ✨"
            if is_new_student and enable_effects:
                st.snow()
                st.toast(f"آفرین {selected_name}! عملکردت عالی بوده ✨", icon="❄️")
        elif moadel_round >= 15:
            vaziat = "خوب و رو به رشد ✅"
            if is_new_student and enable_effects:
                st.toast(f"خوش آمدی {selected_name}! فاصله کمی تا رتبه عالی داری 🎯", icon="🎯")
        else:
            vaziat = "نیاز به تلاش بیشتر 💪"
            if is_new_student and enable_effects:
                st.toast(f"{selected_name} عزیز، با تمرکز بیشتر قطعاً می‌درخشی 💪", icon="📘")

        # کارت مشخصات کامل دانش‌آموز
        st.markdown(f"""
        <div class="student-card">
            <div class="student-header">
                <h3>کارنامه تحصیلی {selected_name}</h3>
                <span class="status-pill">{vaziat}</span>
            </div>
            <div class="meta-grid">
                <div class="meta-box">
                    <span class="meta-label">رتبه در کلاس</span>
                    <span class="meta-val">رتبه {rotbe_fa} از ۸</span>
                </div>
                <div class="meta-box">
                    <span class="meta-label">کد دانش‌آموزی</span>
                    <span class="meta-val">{info["کد"]}</span>
                </div>
                <div class="meta-box">
                    <span class="meta-label">پایه و کلاس</span>
                    <span class="meta-val">{info["کلاس"]}</span>
                </div>
                <div class="meta-box">
                    <span class="meta-label">نمره انضباط</span>
                    <span class="meta-val">{enzebat_fa} از ۲۰</span>
                </div>
                <div class="meta-box">
                    <span class="meta-label">تعداد غیبت</span>
                    <span class="meta-val">{gheybat_fa} جلسه</span>
                </div>
            </div>
            <div class="progress-row">
                <span>درصد تحقق نمره کامل (از ۲۰)</span>
                <strong>{percent_fa}٪</strong>
            </div>
            <div class="progress-track">
                <div class="progress-fill" style="width: {moadel_percent}%;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ۴ کارت آماری کلیدی
        col1, col2, col3, col4 = st.columns(4)
        if ekhtelaf_class > 0:
            col1.metric("معدل کل", moadel_fa, f"+{ekhtelaf_class} نسبت به کلاس".translate(fa))
        elif ekhtelaf_class < 0:
            col1.metric("معدل کل", moadel_fa, f"{ekhtelaf_class} نسبت به کلاس".translate(fa))
        else:
            col1.metric("معدل کل", moadel_fa, "برابر با میانگین کلاس", delta_color="off")

        col2.metric("بالاترین نمره", max_fa, best_dars, delta_color="off")
        col3.metric("کمترین نمره", min_fa, worst_dars, delta_color="off")
        col4.metric("رتبه کلاسی", f"{rotbe_fa} از ۸", f"میانگین کلاس: {class_moadel_fa}", delta_color="off")

        # تعیین سطح ارزیابی هر درس با شرط
        if nomreha["ریاضی"] >= 18: v_riazi = "ممتاز 🏆"
        elif nomreha["ریاضی"] >= 15: v_riazi = "خوب ✨"
        elif nomreha["ریاضی"] >= 12: v_riazi = "قابل قبول ✅"
        else: v_riazi = "نیاز به تلاش 💪"

        if nomreha["فیزیک"] >= 18: v_fizik = "ممتاز 🏆"
        elif nomreha["فیزیک"] >= 15: v_fizik = "خوب ✨"
        elif nomreha["فیزیک"] >= 12: v_fizik = "قابل قبول ✅"
        else: v_fizik = "نیاز به تلاش 💪"

        if nomreha["شیمی"] >= 18: v_shimi = "ممتاز 🏆"
        elif nomreha["شیمی"] >= 15: v_shimi = "خوب ✨"
        elif nomreha["شیمی"] >= 12: v_shimi = "قابل قبول ✅"
        else: v_shimi = "نیاز به تلاش 💪"

        if nomreha["ادبیات"] >= 18: v_adabiat = "ممتاز 🏆"
        elif nomreha["ادبیات"] >= 15: v_adabiat = "خوب ✨"
        elif nomreha["ادبیات"] >= 12: v_adabiat = "قابل قبول ✅"
        else: v_adabiat = "نیاز به تلاش 💪"

        if nomreha["زبان انگلیسی"] >= 18: v_zaban = "ممتاز 🏆"
        elif nomreha["زبان انگلیسی"] >= 15: v_zaban = "خوب ✨"
        elif nomreha["زبان انگلیسی"] >= 12: v_zaban = "قابل قبول ✅"
        else: v_zaban = "نیاز به تلاش 💪"

        if nomreha["کامپیوتر"] >= 18: v_comp = "ممتاز 🏆"
        elif nomreha["کامپیوتر"] >= 15: v_comp = "خوب ✨"
        elif nomreha["کامپیوتر"] >= 12: v_comp = "قابل قبول ✅"
        else: v_comp = "نیاز به تلاش 💪"

        df_riazi = nomreha["ریاضی"] - avg_riazi
        df_fizik = nomreha["فیزیک"] - avg_fizik
        df_shimi = nomreha["شیمی"] - avg_shimi
        df_adabiat = nomreha["ادبیات"] - avg_adabiat
        df_zaban = nomreha["زبان انگلیسی"] - avg_zaban
        df_comp = nomreha["کامپیوتر"] - avg_comp

        t_riazi = (f"+{df_riazi}" if df_riazi > 0 else str(df_riazi)).translate(fa)
        t_fizik = (f"+{df_fizik}" if df_fizik > 0 else str(df_fizik)).translate(fa)
        t_shimi = (f"+{df_shimi}" if df_shimi > 0 else str(df_shimi)).translate(fa)
        t_adabiat = (f"+{df_adabiat}" if df_adabiat > 0 else str(df_adabiat)).translate(fa)
        t_zaban = (f"+{df_zaban}" if df_zaban > 0 else str(df_zaban)).translate(fa)
        t_comp = (f"+{df_comp}" if df_comp > 0 else str(df_comp)).translate(fa)

        # ۵ تب کامل و پرجزئیات
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📋 کارنامه کامل",
            "📊 نمودار مقایسه‌ای",
            "🎯 تحلیل و تک‌درس",
            "⚖️ مقایسه با همکلاسی",
            "🧮 شبیه‌ساز معدل و رتبه"
        ])

        # ---------------- تب ۱: جدول کارنامه + دانلود کارنامه ----------------
        with tab1:
            st.subheader("جدول ریزنمرات و مقایسه با کلاس")
            jadval = [
                {"درس": "ریاضی", "نمره شما": str(nomreha["ریاضی"]).translate(fa), "میانگین کلاس": str(avg_riazi).translate(fa), "اختلاف با کلاس": t_riazi, "سطح ارزیابی": v_riazi},
                {"درس": "فیزیک", "نمره شما": str(nomreha["فیزیک"]).translate(fa), "میانگین کلاس": str(avg_fizik).translate(fa), "اختلاف با کلاس": t_fizik, "سطح ارزیابی": v_fizik},
                {"درس": "شیمی", "نمره شما": str(nomreha["شیمی"]).translate(fa), "میانگین کلاس": str(avg_shimi).translate(fa), "اختلاف با کلاس": t_shimi, "سطح ارزیابی": v_shimi},
                {"درس": "ادبیات", "نمره شما": str(nomreha["ادبیات"]).translate(fa), "میانگین کلاس": str(avg_adabiat).translate(fa), "اختلاف با کلاس": t_adabiat, "سطح ارزیابی": v_adabiat},
                {"درس": "زبان انگلیسی", "نمره شما": str(nomreha["زبان انگلیسی"]).translate(fa), "میانگین کلاس": str(avg_zaban).translate(fa), "اختلاف با کلاس": t_zaban, "سطح ارزیابی": v_zaban},
                {"درس": "کامپیوتر", "نمره شما": str(nomreha["کامپیوتر"]).translate(fa), "میانگین کلاس": str(avg_comp).translate(fa), "اختلاف با کلاس": t_comp, "سطح ارزیابی": v_comp}
            ]
            st.table(jadval)

            st.markdown(f"""
            <div class="mini-stat-row">
                <div class="mini-stat-card">
                    <div class="mini-stat-num">{momtaz_fa} از ۶</div>
                    <div class="mini-stat-lbl">تعداد درس‌های ممتاز (۱۸ به بالا)</div>
                </div>
                <div class="mini-stat-card">
                    <div class="mini-stat-num">{above_class_fa} از ۶</div>
                    <div class="mini-stat-lbl">درس‌های هم‌تراز یا بالاتر از کلاس</div>
                </div>
                <div class="mini-stat-card">
                    <div class="mini-stat-num">{jam_fa} از ۱۲۰</div>
                    <div class="mini-stat-lbl">مجموع کل نمرات نوبت اول</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if show_teacher_note:
                st.markdown(f"""
                <div class="info-panel">
                    <div class="info-panel-title">📝 ارزیابی و یادداشت دبیر راهنما</div>
                    <div class="info-panel-body">{info["توضیح_معلم"]}</div>
                </div>
                """, unsafe_allow_html=True)

            # فایل کارنامه آماده چاپ (HTML فارسی و راست‌چین)
            printable_html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<title>کارنامه {selected_name} | مدرسه هوش مصنوعی</title>
<style>
@import url('https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/misc/Farsi-Digits/Vazirmatn-FD-font-face.css');
body {{ font-family: 'Vazirmatn FD', Tahoma, sans-serif; background: #f4f7fb; color: #0d1b2a; padding: 30px; }}
.sheet {{ max-width: 780px; margin: auto; background: #ffffff; border: 2px solid #0f2a54; border-radius: 16px; padding: 28px; }}
.head {{ text-align: center; border-bottom: 2px solid #0f2a54; padding-bottom: 14px; margin-bottom: 18px; }}
.head h1 {{ margin: 0; color: #0f2a54; font-size: 26px; }}
.meta {{ display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px; background: #edf2f9; padding: 12px 16px; border-radius: 10px; margin-bottom: 18px; }}
table {{ width: 100%; border-collapse: collapse; margin-bottom: 18px; }}
th {{ background: #0f2a54; color: #ffffff; padding: 10px; }}
td {{ border: 1px solid #cbd5e1; padding: 10px; text-align: center; }}
.note {{ background: #f8fafc; border-right: 4px solid #0f2a54; padding: 12px 14px; border-radius: 8px; margin-bottom: 18px; }}
.foot {{ text-align: center; font-size: 13px; color: #475569; border-top: 1px solid #cbd5e1; padding-top: 12px; }}
</style>
</head>
<body>
<div class="sheet">
    <div class="head">
        <h1>🏛️ کارنامه رسمی مدرسه هوش مصنوعی</h1>
        <p>سال تحصیلی ۱۴۰۵–۱۴۰۶ | پایه دهم ریاضی (نوبت اول)</p>
    </div>
    <div class="meta">
        <div><strong>نام دانش‌آموز:</strong> {selected_name}</div>
        <div><strong>کد دانش‌آموزی:</strong> {info["کد"]}</div>
        <div><strong>معدل کل:</strong> {moadel_fa} از ۲۰</div>
        <div><strong>رتبه کلاسی:</strong> {rotbe_fa} از ۸</div>
        <div><strong>انضباط:</strong> {enzebat_fa}</div>
    </div>
    <table>
        <thead><tr><th>درس</th><th>نمره</th><th>میانگین کلاس</th><th>اختلاف</th><th>ارزیابی</th></tr></thead>
        <tbody>
            <tr><td>ریاضی</td><td>{str(nomreha["ریاضی"]).translate(fa)}</td><td>{str(avg_riazi).translate(fa)}</td><td>{t_riazi}</td><td>{v_riazi}</td></tr>
            <tr><td>فیزیک</td><td>{str(nomreha["فیزیک"]).translate(fa)}</td><td>{str(avg_fizik).translate(fa)}</td><td>{t_fizik}</td><td>{v_fizik}</td></tr>
            <tr><td>شیمی</td><td>{str(nomreha["شیمی"]).translate(fa)}</td><td>{str(avg_shimi).translate(fa)}</td><td>{t_shimi}</td><td>{v_shimi}</td></tr>
            <tr><td>ادبیات</td><td>{str(nomreha["ادبیات"]).translate(fa)}</td><td>{str(avg_adabiat).translate(fa)}</td><td>{t_adabiat}</td><td>{v_adabiat}</td></tr>
            <tr><td>زبان انگلیسی</td><td>{str(nomreha["زبان انگلیسی"]).translate(fa)}</td><td>{str(avg_zaban).translate(fa)}</td><td>{t_zaban}</td><td>{v_zaban}</td></tr>
            <tr><td>کامپیوتر</td><td>{str(nomreha["کامپیوتر"]).translate(fa)}</td><td>{str(avg_comp).translate(fa)}</td><td>{t_comp}</td><td>{v_comp}</td></tr>
        </tbody>
    </table>
    <div class="note"><strong>ارزیابی دبیر راهنما:</strong> {info["توضیح_معلم"]}</div>
    <div class="foot">مدرسه هوش مصنوعی — طراحی و ساخته‌شده توسط فرزاد نوید</div>
</div>
</body>
</html>"""

            st.download_button(
                label=f"📥 دانلود فایل کارنامه آماده چاپ ({selected_name})",
                data=printable_html,
                file_name=f"karname_{selected_name}.html",
                mime="text/html",
                use_container_width=True
            )

        # ---------------- تب ۲: نمودار مقایسه‌ای (ستونی یا خطی از تنظیمات) ----------------
        with tab2:
            st.subheader("نمودار مقایسه نمره هر درس با میانگین کلاس")

            if show_avg_line:
                legend_extra = f'<span class="legend-item"><span class="legend-dash" style="border-color:{avg_line_color};"></span> خط معدل شما ({moadel_fa})</span>'
            else:
                legend_extra = ""

            st.markdown(f"""
            <div class="chart-legend">
                <span class="legend-item"><span class="legend-dot" style="background:{accent_color};"></span> نمره شما</span>
                <span class="legend-item"><span class="legend-dot" style="background:{class_bar_color};"></span> میانگین کل کلاس</span>
                {legend_extra}
            </div>
            """, unsafe_allow_html=True)

            chart_data = [
                {"dars": "ریاضی", "goroh": "نمره شما", "nomre": nomreha["ریاضی"], "nomre_fa": str(nomreha["ریاضی"]).translate(fa)},
                {"dars": "ریاضی", "goroh": "میانگین کلاس", "nomre": avg_riazi, "nomre_fa": str(avg_riazi).translate(fa)},
                {"dars": "فیزیک", "goroh": "نمره شما", "nomre": nomreha["فیزیک"], "nomre_fa": str(nomreha["فیزیک"]).translate(fa)},
                {"dars": "فیزیک", "goroh": "میانگین کلاس", "nomre": avg_fizik, "nomre_fa": str(avg_fizik).translate(fa)},
                {"dars": "شیمی", "goroh": "نمره شما", "nomre": nomreha["شیمی"], "nomre_fa": str(nomreha["شیمی"]).translate(fa)},
                {"dars": "شیمی", "goroh": "میانگین کلاس", "nomre": avg_shimi, "nomre_fa": str(avg_shimi).translate(fa)},
                {"dars": "ادبیات", "goroh": "نمره شما", "nomre": nomreha["ادبیات"], "nomre_fa": str(nomreha["ادبیات"]).translate(fa)},
                {"dars": "ادبیات", "goroh": "میانگین کلاس", "nomre": avg_adabiat, "nomre_fa": str(avg_adabiat).translate(fa)},
                {"dars": "زبان انگلیسی", "goroh": "نمره شما", "nomre": nomreha["زبان انگلیسی"], "nomre_fa": str(nomreha["زبان انگلیسی"]).translate(fa)},
                {"dars": "زبان انگلیسی", "goroh": "میانگین کلاس", "nomre": avg_zaban, "nomre_fa": str(avg_zaban).translate(fa)},
                {"dars": "کامپیوتر", "goroh": "نمره شما", "nomre": nomreha["کامپیوتر"], "nomre_fa": str(nomreha["کامپیوتر"]).translate(fa)},
                {"dars": "کامپیوتر", "goroh": "میانگین کلاس", "nomre": avg_comp, "nomre_fa": str(avg_comp).translate(fa)}
            ]

            y_axis_cfg = {
                "title": "نمره (از ۲۰)",
                "values": [0, 5, 10, 15, 20],
                "labelExpr": "datum.value == 0 ? '۰' : datum.value == 5 ? '۵' : datum.value == 10 ? '۱۰' : datum.value == 15 ? '۱۵' : '۲۰'"
            }

            if chart_type_choice == "نمودار خطی روند نمره‌ها":
                main_layer = {
                    "mark": {"type": "line", "point": {"size": 90}, "strokeWidth": 3.5},
                    "encoding": {
                        "x": {
                            "field": "dars",
                            "type": "nominal",
                            "sort": ["ریاضی", "فیزیک", "شیمی", "ادبیات", "زبان انگلیسی", "کامپیوتر"],
                            "axis": {"title": None, "labelAngle": 0}
                        },
                        "y": {
                            "field": "nomre",
                            "type": "quantitative",
                            "scale": {"domain": [0, 20]},
                            "axis": y_axis_cfg
                        },
                        "color": {
                            "field": "goroh",
                            "type": "nominal",
                            "scale": {
                                "domain": ["نمره شما", "میانگین کلاس"],
                                "range": [accent_color, class_bar_color]
                            },
                            "legend": None
                        },
                        "tooltip": [
                            {"field": "dars", "type": "nominal", "title": "درس"},
                            {"field": "goroh", "type": "nominal", "title": "مورد"},
                            {"field": "nomre_fa", "type": "nominal", "title": "نمره"}
                        ]
                    }
                }
                text_layer = {
                    "mark": {"type": "text", "dy": -12, "fontSize": 13, "fontWeight": "bold", "font": chart_font, "color": text_color},
                    "encoding": {
                        "x": {"field": "dars", "type": "nominal", "sort": ["ریاضی", "فیزیک", "شیمی", "ادبیات", "زبان انگلیسی", "کامپیوتر"]},
                        "y": {"field": "nomre", "type": "quantitative"},
                        "text": {"field": "nomre_fa", "type": "nominal"}
                    }
                }
            else:
                main_layer = {
                    "mark": {"type": "bar", "cornerRadiusTopLeft": 7, "cornerRadiusTopRight": 7},
                    "encoding": {
                        "x": {
                            "field": "dars",
                            "type": "nominal",
                            "sort": ["ریاضی", "فیزیک", "شیمی", "ادبیات", "زبان انگلیسی", "کامپیوتر"],
                            "axis": {"title": None, "labelAngle": 0}
                        },
                        "xOffset": {"field": "goroh", "sort": ["نمره شما", "میانگین کلاس"]},
                        "y": {
                            "field": "nomre",
                            "type": "quantitative",
                            "scale": {"domain": [0, 20]},
                            "axis": y_axis_cfg
                        },
                        "color": {
                            "field": "goroh",
                            "type": "nominal",
                            "scale": {
                                "domain": ["نمره شما", "میانگین کلاس"],
                                "range": [accent_color, class_bar_color]
                            },
                            "legend": None
                        },
                        "tooltip": [
                            {"field": "dars", "type": "nominal", "title": "درس"},
                            {"field": "goroh", "type": "nominal", "title": "مورد"},
                            {"field": "nomre_fa", "type": "nominal", "title": "نمره"}
                        ]
                    }
                }
                text_layer = {
                    "mark": {"type": "text", "dy": -9, "fontSize": 13, "fontWeight": "bold", "font": chart_font, "color": text_color},
                    "encoding": {
                        "x": {"field": "dars", "type": "nominal", "sort": ["ریاضی", "فیزیک", "شیمی", "ادبیات", "زبان انگلیسی", "کامپیوتر"]},
                        "xOffset": {"field": "goroh", "sort": ["نمره شما", "میانگین کلاس"]},
                        "y": {"field": "nomre", "type": "quantitative"},
                        "text": {"field": "nomre_fa", "type": "nominal"}
                    }
                }

            avg_rule_layer = {
                "mark": {"type": "rule", "strokeDash": [6, 5], "size": 2.5, "color": avg_line_color},
                "encoding": {
                    "y": {"datum": moadel_round},
                    "tooltip": {"value": f"خط معدل کل شما: {moadel_fa}"}
                }
            }

            if show_avg_line:
                chart_layers = [main_layer, text_layer, avg_rule_layer]
            else:
                chart_layers = [main_layer, text_layer]

            chart_spec = {
                "background": "transparent",
                "height": 340,
                "layer": chart_layers,
                "config": {
                    "font": chart_font,
                    "view": {"stroke": "transparent"},
                    "axis": {
                        "labelColor": text_color,
                        "titleColor": text_color,
                        "gridColor": grid_color,
                        "domainColor": border_color,
                        "tickColor": border_color,
                        "labelFont": chart_font,
                        "titleFont": chart_font,
                        "labelFontSize": 13,
                        "titleFontSize": 13
                    }
                }
            }

            st.vega_lite_chart(chart_data, chart_spec, use_container_width=True, theme=None)

        # ---------------- تب ۳: تحلیل هوشمند و بررسی تک‌درس ----------------
        with tab3:
            st.subheader("تحلیل هوشمند عملکرد شما")

            moadel_hadaf = round((jam_nomre - min_nomre + 20) / 6)
            roshd_moadel = moadel_hadaf - moadel_round
            hadaf_fa = str(moadel_hadaf).translate(fa)
            roshd_fa = str(roshd_moadel).translate(fa)

            if roshd_moadel > 0:
                growth_text = f"اگر در نوبت بعد نمره درس <strong>{worst_dars}</strong> (فعلاً {min_fa}) را به ۲۰ برسانید، معدل شما <strong>+{roshd_fa} نمره</strong> رشد کرده و به <strong>{hadaf_fa}</strong> می‌رسد!"
            else:
                growth_text = f"معدل رند شما در حال حاضر در سقف <strong>{moadel_fa}</strong> قرار دارد؛ با رساندن درس <strong>{worst_dars}</strong> (فعلاً {min_fa}) به ۲۰، کارنامه‌تان کاملاً بی‌نقص می‌شود!"

            c_left, c_right = st.columns(2)
            with c_left:
                st.markdown(f"""
                <div class="info-panel">
                    <div class="info-panel-title">🌟 نقطه قوت اصلی شما</div>
                    <div class="info-panel-body">
                        بهترین عملکرد شما در درس <strong>{best_dars}</strong> با نمره <strong>{max_fa}</strong> ثبت شده است. حفظ این سطح، ستون اصلی معدل شماست.
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with c_right:
                st.markdown(f"""
                <div class="info-panel">
                    <div class="info-panel-title">🚀 بهترین فرصت رشد معدل</div>
                    <div class="info-panel-body">{growth_text}</div>
                </div>
                """, unsafe_allow_html=True)

            st.subheader("🔎 بررسی جزئیات یک درس خاص")
            selected_dars = st.selectbox(
                "درس مورد نظر را انتخاب کنید:",
                ["ریاضی", "فیزیک", "شیمی", "ادبیات", "زبان انگلیسی", "کامپیوتر"]
            )

            dars_score = nomreha[selected_dars]
            if selected_dars == "ریاضی":
                dars_avg = avg_riazi
            elif selected_dars == "فیزیک":
                dars_avg = avg_fizik
            elif selected_dars == "شیمی":
                dars_avg = avg_shimi
            elif selected_dars == "ادبیات":
                dars_avg = avg_adabiat
            elif selected_dars == "زبان انگلیسی":
                dars_avg = avg_zaban
            else:
                dars_avg = avg_comp

            dars_diff = dars_score - dars_avg
            fasele_ta_20 = 20 - dars_score

            if dars_score >= 19:
                tosiye = "عملکرد فوق‌العاده! فقط با مرور کوتاه قبل از آزمون‌ها این تسلط را حفظ کن."
            elif dars_score >= 17:
                tosiye = "نمره بسیار خوبی داری؛ حل چند نمونه سوال چالشی تو را به نمره ۲۰ می‌رساند."
            elif dars_score >= 14:
                tosiye = "پایه خوبی داری؛ مرور خلاصه درس‌ها و رفع اشکال مباحث دشوار نتیجه‌ات را عالی می‌کند."
            else:
                tosiye = "پیشنهاد می‌شود برای این درس زمان مطالعه هفتگی جداگانه بگذاری و از تمرین‌های پایه شروع کنی."

            d1, d2, d3 = st.columns(3)
            d1.metric(f"نمره {selected_dars}", str(dars_score).translate(fa))
            if dars_diff > 0:
                d2.metric("میانگین کلاس", str(dars_avg).translate(fa), f"+{dars_diff} بالاتر".translate(fa))
            elif dars_diff < 0:
                d2.metric("میانگین کلاس", str(dars_avg).translate(fa), f"{dars_diff} کمتر".translate(fa))
            else:
                d2.metric("میانگین کلاس", str(dars_avg).translate(fa), "برابر با کلاس", delta_color="off")
            d3.metric("فاصله تا نمره ۲۰", str(fasele_ta_20).translate(fa))

            st.markdown(f"""
            <div class="info-panel">
                <div class="info-panel-title">💡 پیشنهاد اختصاصی برای درس {selected_dars}</div>
                <div class="info-panel-body">{tosiye}</div>
            </div>
            """, unsafe_allow_html=True)

        # ---------------- تب ۴: مقایسه مستقیم دو دانش‌آموز ----------------
        with tab4:
            st.subheader(f"مقایسه کارنامه {selected_name} با یکی از همکلاسی‌ها")
            peer_name = st.selectbox(
                "همکلاسی مورد نظر را برای مقایسه انتخاب کنید:",
                student_names,
                index=2 if selected_name != "امیرحسین کامرانی" else 0
            )

            if peer_name == selected_name:
                st.info("برای مشاهده مقایسه دو نفره، نام یک همکلاسی دیگر را انتخاب کنید.")
            else:
                p_nomre = students[peer_name]["نمرات"]
                p_jam = sum(p_nomre.values())
                p_moadel = round(p_jam / 6)

                cmp_c1, cmp_c2, cmp_c3 = st.columns(3)
                cmp_c1.metric(f"معدل {selected_name}", moadel_fa)
                cmp_c2.metric(f"معدل {peer_name}", str(p_moadel).translate(fa))
                cmp_diff = moadel_round - p_moadel
                if cmp_diff > 0:
                    cmp_c3.metric("اختلاف معدل", f"+{cmp_diff}".translate(fa), f"برتری {selected_name}")
                elif cmp_diff < 0:
                    cmp_c3.metric("اختلاف معدل", str(cmp_diff).translate(fa), f"برتری {peer_name}")
                else:
                    cmp_c3.metric("اختلاف معدل", "۰", "معدل برابر", delta_color="off")

                cmp_table = [
                    {"درس": "ریاضی", selected_name: str(nomreha["ریاضی"]).translate(fa), peer_name: str(p_nomre["ریاضی"]).translate(fa), "اختلاف": (f"+{nomreha['ریاضی'] - p_nomre['ریاضی']}" if nomreha["ریاضی"] > p_nomre["ریاضی"] else str(nomreha["ریاضی"] - p_nomre["ریاضی"])).translate(fa)},
                    {"درس": "فیزیک", selected_name: str(nomreha["فیزیک"]).translate(fa), peer_name: str(p_nomre["فیزیک"]).translate(fa), "اختلاف": (f"+{nomreha['فیزیک'] - p_nomre['فیزیک']}" if nomreha["فیزیک"] > p_nomre["فیزیک"] else str(nomreha["فیزیک"] - p_nomre["فیزیک"])).translate(fa)},
                    {"درس": "شیمی", selected_name: str(nomreha["شیمی"]).translate(fa), peer_name: str(p_nomre["شیمی"]).translate(fa), "اختلاف": (f"+{nomreha['شیمی'] - p_nomre['شیمی']}" if nomreha["شیمی"] > p_nomre["شیمی"] else str(nomreha["شیمی"] - p_nomre["شیمی"])).translate(fa)},
                    {"درس": "ادبیات", selected_name: str(nomreha["ادبیات"]).translate(fa), peer_name: str(p_nomre["ادبیات"]).translate(fa), "اختلاف": (f"+{nomreha['ادبیات'] - p_nomre['ادبیات']}" if nomreha["ادبیات"] > p_nomre["ادبیات"] else str(nomreha["ادبیات"] - p_nomre["ادبیات"])).translate(fa)},
                    {"درس": "زبان انگلیسی", selected_name: str(nomreha["زبان انگلیسی"]).translate(fa), peer_name: str(p_nomre["زبان انگلیسی"]).translate(fa), "اختلاف": (f"+{nomreha['زبان انگلیسی'] - p_nomre['زبان انگلیسی']}" if nomreha["زبان انگلیسی"] > p_nomre["زبان انگلیسی"] else str(nomreha["زبان انگلیسی"] - p_nomre["زبان انگلیسی"])).translate(fa)},
                    {"درس": "کامپیوتر", selected_name: str(nomreha["کامپیوتر"]).translate(fa), peer_name: str(p_nomre["کامپیوتر"]).translate(fa), "اختلاف": (f"+{nomreha['کامپیوتر'] - p_nomre['کامپیوتر']}" if nomreha["کامپیوتر"] > p_nomre["کامپیوتر"] else str(nomreha["کامپیوتر"] - p_nomre["کامپیوتر"])).translate(fa)}
                ]
                st.table(cmp_table)

        # ---------------- تب ۵: شبیه‌ساز معدل نوبت بعد ----------------
        with tab5:
            st.subheader("🧮 شبیه‌ساز هوشمند معدل و رتبه نوبت بعد")
            st.write("نمره‌های هدف خود را برای امتحانات بعدی تغییر دهید تا معدل و رتبه جدیدتان را همان لحظه ببینید:")

            sl1, sl2 = st.columns(2)
            with sl1:
                sim_riazi = st.slider("ریاضی", 0, 20, nomreha["ریاضی"], 1)
                sim_fizik = st.slider("فیزیک", 0, 20, nomreha["فیزیک"], 1)
                sim_shimi = st.slider("شیمی", 0, 20, nomreha["شیمی"], 1)
            with sl2:
                sim_adabiat = st.slider("ادبیات", 0, 20, nomreha["ادبیات"], 1)
                sim_zaban = st.slider("زبان انگلیسی", 0, 20, nomreha["زبان انگلیسی"], 1)
                sim_comp = st.slider("کامپیوتر", 0, 20, nomreha["کامپیوتر"], 1)

            sim_jam = sim_riazi + sim_fizik + sim_shimi + sim_adabiat + sim_zaban + sim_comp
            sim_moadel = round(sim_jam / 6)
            sim_diff = sim_moadel - moadel_round

            # محاسبه رتبه جدید احتمالی نسبت به بقیه کلاس
            sim_rotbe = (
                1
                + (int(s1 > sim_jam) if selected_name != "فرزاد نوید" else 0)
                + (int(s2 > sim_jam) if selected_name != "محمد طاها جمشیدی" else 0)
                + (int(s3 > sim_jam) if selected_name != "امیرحسین کامرانی" else 0)
                + (int(s4 > sim_jam) if selected_name != "امیرعلی محمدی" else 0)
                + (int(s5 > sim_jam) if selected_name != "متین تاجیک" else 0)
                + (int(s6 > sim_jam) if selected_name != "صدرا فاطمیان" else 0)
                + (int(s7 > sim_jam) if selected_name != "امیر علی بابایی" else 0)
                + (int(s8 > sim_jam) if selected_name != "سید علی اکبر رضایی" else 0)
            )

            sm1, sm2, sm3 = st.columns(3)
            if sim_diff > 0:
                sm1.metric("معدل پیش‌بینی‌شده", str(sim_moadel).translate(fa), f"+{sim_diff} رشد".translate(fa))
            elif sim_diff < 0:
                sm1.metric("معدل پیش‌بینی‌شده", str(sim_moadel).translate(fa), f"{sim_diff} کاهش".translate(fa))
            else:
                sm1.metric("معدل پیش‌بینی‌شده", str(sim_moadel).translate(fa), "بدون تغییر", delta_color="off")

            sm2.metric("مجموع نمرات جدید", f"{str(sim_jam).translate(fa)} از ۱۲۰")
            sm3.metric("رتبه احتمالی در کلاس", f"رتبه {str(sim_rotbe).translate(fa)} از ۸")

    else:
        st.session_state["last_celebrated"] = ""
        st.markdown("""
        <div class="info-panel">
            <div class="info-panel-title">👋 خوش آمدید به سامانه کارنامه مدرسه هوش مصنوعی</div>
            <div class="info-panel-body">
                نام خود را از کادر بالا انتخاب کنید تا به کارنامه کامل، نمودار مقایسه‌ای، مقایسه با همکلاسی، شبیه‌ساز معدل و فایل آماده چاپ دسترسی پیدا کنید.
                همچنین از دکمه <strong>⚙️ تنظیمات</strong> در گوشه سمت راست بالا می‌توانید تم، فونت و نوع نمودار سایت را تغییر دهید.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ---------------- جدول رتبه‌بندی و تابلو افتخارات کل کلاس (همیشه در دسترس) ----------------
    st.subheader("🏆 تابلو افتخارات و رتبه‌بندی کامل کلاس")
    leaderboard = [
        {"رتبه": ("🥇 ۱" if r3 == 1 else "🥈 ۲" if r3 == 2 else "🥉 ۳" if r3 == 3 else str(r3).translate(fa)), "نام و نام خانوادگی": "امیرحسین کامرانی", "کد": "۱۴۰۵-۱۰۳", "معدل کل": str(round(s3 / 6)).translate(fa), "مجموع نمرات": f"{str(s3).translate(fa)} از ۱۲۰", "وضعیت": "ممتاز 🏆"},
        {"رتبه": ("🥇 ۱" if r1 == 1 else "🥈 ۲" if r1 == 2 else "🥉 ۳" if r1 == 3 else str(r1).translate(fa)), "نام و نام خانوادگی": "فرزاد نوید", "کد": "۱۴۰۵-۱۰۱", "معدل کل": str(round(s1 / 6)).translate(fa), "مجموع نمرات": f"{str(s1).translate(fa)} از ۱۲۰", "وضعیت": "ممتاز 🏆"},
        {"رتبه": ("🥇 ۱" if r8 == 1 else "🥈 ۲" if r8 == 2 else "🥉 ۳" if r8 == 3 else str(r8).translate(fa)), "نام و نام خانوادگی": "سید علی اکبر رضایی", "کد": "۱۴۰۵-۱۰۸", "معدل کل": str(round(s8 / 6)).translate(fa), "مجموع نمرات": f"{str(s8).translate(fa)} از ۱۲۰", "وضعیت": "ممتاز 🏆"},
        {"رتبه": ("🥇 ۱" if r5 == 1 else "🥈 ۲" if r5 == 2 else "🥉 ۳" if r5 == 3 else str(r5).translate(fa)), "نام و نام خانوادگی": "متین تاجیک", "کد": "۱۴۰۵-۱۰۵", "معدل کل": str(round(s5 / 6)).translate(fa), "مجموع نمرات": f"{str(s5).translate(fa)} از ۱۲۰", "وضعیت": "ممتاز 🏆"},
        {"رتبه": ("🥇 ۱" if r2 == 1 else "🥈 ۲" if r2 == 2 else "🥉 ۳" if r2 == 3 else str(r2).translate(fa)), "نام و نام خانوادگی": "محمد طاها جمشیدی", "کد": "۱۴۰۵-۱۰۲", "معدل کل": str(round(s2 / 6)).translate(fa), "مجموع نمرات": f"{str(s2).translate(fa)} از ۱۲۰", "وضعیت": "عالی ✨"},
        {"رتبه": ("🥇 ۱" if r6 == 1 else "🥈 ۲" if r6 == 2 else "🥉 ۳" if r6 == 3 else str(r6).translate(fa)), "نام و نام خانوادگی": "صدرا فاطمیان", "کد": "۱۴۰۵-۱۰۶", "معدل کل": str(round(s6 / 6)).translate(fa), "مجموع نمرات": f"{str(s6).translate(fa)} از ۱۲۰", "وضعیت": "عالی ✨"},
        {"رتبه": ("🥇 ۱" if r4 == 1 else "🥈 ۲" if r4 == 2 else "🥉 ۳" if r4 == 3 else str(r4).translate(fa)), "نام و نام خانوادگی": "امیرعلی محمدی", "کد": "۱۴۰۵-۱۰۴", "معدل کل": str(round(s4 / 6)).translate(fa), "مجموع نمرات": f"{str(s4).translate(fa)} از ۱۲۰", "وضعیت": "خوب ✅"},
        {"رتبه": ("🥇 ۱" if r7 == 1 else "🥈 ۲" if r7 == 2 else "🥉 ۳" if r7 == 3 else str(r7).translate(fa)), "نام و نام خانوادگی": "امیر علی بابایی", "کد": "۱۴۰۵-۱۰۷", "معدل کل": str(round(s7 / 6)).translate(fa), "مجموع نمرات": f"{str(s7).translate(fa)} از ۱۲۰", "وضعیت": "خوب ✅"}
    ]
    st.table(leaderboard)

# ---------------------------------------------------------
# ۵. فوتر و لایسنس رسمی در پایین صفحه
# ---------------------------------------------------------
st.markdown("""
<div class="license-footer">
    <div class="license-top">
        <span class="license-brand">🏛️ مدرسه هوش مصنوعی</span>
        <span class="license-badge">مجوز آموزشی رسمی • نسخه ۳.۰</span>
    </div>
    <div class="license-maker">
        طراحی، برنامه‌نویسی و ساخته‌شده توسط <strong>فرزاد نوید</strong>
    </div>
    <div class="license-legal">
        © ۱۴۰۵ مدرسه هوش مصنوعی — تمامی حقوق مادی و معنوی این سامانه محفوظ است. استفاده آموزشی و توسعه بیشتر با ذکر نام سازنده بلامانع می‌باشد.
    </div>
</div>
""", unsafe_allow_html=True)
