
# # ==============================================================================
# # سامانه آزمون آنلاین هوشمند (پایه اول تا دوازدهم) — نسخه ۷ (کاملاً مستقل و بدون API)
# # شامل: جدول برترین‌ها، افکت صوتی، بوکمارک سوالات، آواتار، ذخیره دائمی،
# # ضد تقلب خروج از تب، مدال‌ها، مدیریت سوالات اختصاصی، خروجی Excel و تقدیرنامه نئونی
# # ==============================================================================
# 
# import streamlit as st
# import streamlit.components.v1 as components
# import random
# import time
# import math
# import re
# import io
# import csv
# import json
# import os
# import threading
# from datetime import datetime
# import html as html_mod
# 
# st.set_page_config(
#     page_title="سامانه آزمون آنلاین نئونی (نسخه ۷)",
#     page_icon="⚡",
#     layout="wide"
# )
# 
# # ==============================================================================
# # بخش ۱: تنظیمات پایه، ۱۲ تم نئونی، فونت‌ها، آواتارها و فایل ذخیره دائمی
# # ==============================================================================
# 
# def resolve_data_file():
#     # اولویت با متغیر محیطی سرور است؛ سپس Google Drive در صورت متصل بودن؛ در نهایت فایل محلی
#     env_path = os.environ.get("AZMON_DATA_FILE", "").strip()
#     if len(env_path) > 0:
#         return env_path
#     drive_dir = "/content/drive/MyDrive"
#     if os.path.isdir(drive_dir):
#         return os.path.join(drive_dir, "azmon_data.json")
#     return "azmon_data.json"
# 
# DATA_FILE = resolve_data_file()
# 
# @st.cache_resource
# def get_data_lock():
#     return threading.Lock()
# 
# DATA_LOCK = get_data_lock()
# 
# # اطلاعات ورود پنل مخفی مدیریت (در ثبت‌نام عادی رزرو است)
# SECRET_ADMIN_USER = "amirhk1392"
# SECRET_ADMIN_PASS = "amirhj1392"
# SECRET_ADMIN_NAME = "چرت و پرت"
# 
# NEON_THEMES = [
#     ["آبی سایبری نئونی", "#00e5ff", "#2979ff", "#071326", "#0d2547"],
#     ["بنفش و فیروزه‌ای", "#d500f9", "#00e5ff", "#120624", "#240b47"],
#     ["زمردی و آبی الکتریکی", "#00ff9d", "#00b0ff", "#041c1a", "#093338"],
#     ["صورتی و آبی نئونی", "#ff2a85", "#00d4ff", "#1d0721", "#0c1d3d"],
#     ["طلایی و آبی کهکشانی", "#ffd600", "#00e5ff", "#141426", "#0d2438"],
#     ["نارنجی و سرخابی آتشین", "#ff6d00", "#ff1744", "#21080c", "#331006"],
#     ["لیمویی و سبز اسیدی", "#c6ff00", "#00e676", "#0c1c06", "#06291a"],
#     ["ارغوانی و یاسی نئونی", "#ea80fc", "#7c4dff", "#160726", "#220d3d"],
#     ["قرمز لیزری و آبی شب", "#ff1744", "#2979ff", "#1f0612", "#081838"],
#     ["فیروزه‌ای یخی و نقره‌ای", "#18ffff", "#80d8ff", "#041a24", "#0a2f3f"],
#     ["طلایی و بنفش سلطنتی", "#ffea00", "#aa00ff", "#1a1205", "#220733"],
#     ["نعنایی و مرجانی نئونی", "#64ffda", "#ff6e40", "#05211c", "#29120c"]
# ]
# 
# FONT_OPTIONS = [
#     ["وزیرمتن (مدرن و خوانا)", "'Vazirmatn', Tahoma, sans-serif"],
#     ["لاله‌زار (ضخیم و جذاب)", "'Lalezar', 'Vazirmatn', Tahoma, sans-serif"],
#     ["ریدکس پرو (شیک و مینیمال)", "'Readex Pro', 'Vazirmatn', Tahoma, sans-serif"],
#     ["امیری (کتابی و کلاسیک)", "'Amiri', Tahoma, serif"],
#     ["نوتو نسخ عربی (رسمی و شفاف)", "'Noto Naskh Arabic', Tahoma, serif"],
#     ["تاهوما (ساده و سیستمی)", "Tahoma, sans-serif"]
# ]
# 
# AVATAR_OPTIONS = ["🧑‍🎓", "👩‍🎓", "⚡", "🤖", "🚀", "🧠", "🦊", "🦁", "🐺", "🎮", "👑", "🌟"]
# 
# ALL_GRADES = [
#     "پایه اول", "پایه دوم", "پایه سوم", "پایه چهارم", "پایه پنجم", "پایه ششم",
#     "پایه هفتم", "پایه هشتم", "پایه نهم", "پایه دهم", "پایه یازدهم", "پایه دوازدهم"
# ]
# HIGH_SCHOOL_GRADES = ["پایه دهم", "پایه یازدهم", "پایه دوازدهم"]
# ALL_MAJORS = ["ریاضی و فیزیک", "علوم تجربی", "علوم انسانی"]
# 
# def get_font_css(font_label):
#     for item in FONT_OPTIONS:
#         if item[0] == font_label:
#             return item[1]
#     return "'Vazirmatn', Tahoma, sans-serif"
# 
# def default_prefs():
#     return {
#         "font_name": "وزیرمتن (مدرن و خوانا)",
#         "font_size": 16,
#         "option_size": 21,
#         "text_color": "#ffffff",
#         "auto_neon": True,
#         "fixed_theme_index": 0,
#         "glow_level": "قوی",
#         "card_radius": 16,
#         "avatar": "🧑‍🎓",
#         "sound_on": True
#     }
# 
# def default_data():
#     return {
#         "usernames": [
#             "ali@azmon.ir", "sara@azmon.ir", "reza@azmon.ir",
#             "narges@azmon.ir", "amir@azmon.ir", "amirali@azmon.ir"
#         ],
#         "passwords": ["alipass", "sarapw", "rezapass", "narges", "amirpw", "amirh2"],
#         "full_names": [
#             "علی رضایی", "سارا محمدی", "رضا کریمی",
#             "نرگس احمدی", "امیرحسین جلالی", "امیرعلی محمدی"
#         ],
#         "login_counts": [0, 0, 0, 0, 0, 0],
#         "last_logins": ["هنوز وارد نشده"] * 6,
#         "user_prefs": {},
#         "exam_history": [],
#         "bookmarks": {},
#         "custom_questions": []
#     }
# 
# def ensure_data_schema(d):
#     base = default_data()
#     for k in base:
#         if k not in d:
#             d[k] = base[k]
#     n = len(d["usernames"])
#     while len(d["passwords"]) < n:
#         d["passwords"].append("pass123")
#     while len(d["full_names"]) < n:
#         d["full_names"].append("کاربر")
#     while len(d["login_counts"]) < n:
#         d["login_counts"].append(0)
#     while len(d["last_logins"]) < n:
#         d["last_logins"].append("هنوز وارد نشده")
#     if not isinstance(d["user_prefs"], dict):
#         d["user_prefs"] = {}
#     if not isinstance(d["exam_history"], list):
#         d["exam_history"] = []
#     if not isinstance(d["bookmarks"], dict):
#         d["bookmarks"] = {}
#     if not isinstance(d["custom_questions"], list):
#         d["custom_questions"] = []
#     return d
# 
# def load_data():
#     with DATA_LOCK:
#         if not os.path.exists(DATA_FILE):
#             d = default_data()
#             parent_dir = os.path.dirname(DATA_FILE)
#             if parent_dir and not os.path.exists(parent_dir):
#                 os.makedirs(parent_dir, exist_ok=True)
#             with open(DATA_FILE, "w", encoding="utf-8") as f:
#                 json.dump(d, f, ensure_ascii=False, indent=2)
#             return d
#         try:
#             with open(DATA_FILE, "r", encoding="utf-8") as f:
#                 d = json.load(f)
#         except Exception:
#             d = default_data()
#         return ensure_data_schema(d)
# 
# def save_data(data):
#     with DATA_LOCK:
#         parent_dir = os.path.dirname(DATA_FILE)
#         if parent_dir and not os.path.exists(parent_dir):
#             os.makedirs(parent_dir, exist_ok=True)
#         with open(DATA_FILE, "w", encoding="utf-8") as f:
#             json.dump(ensure_data_schema(data), f, ensure_ascii=False, indent=2)
# 
# def get_user_prefs(data, username):
#     base = default_prefs()
#     if username in data["user_prefs"]:
#         saved = data["user_prefs"][username]
#         for k in base:
#             if k in saved:
#                 base[k] = saved[k]
#     return base
# 
# # ==============================================================================
# # بخش ۲: حافظه موقت نشست (Session State)
# # ==============================================================================
# 
# if "step" not in st.session_state:
#     st.session_state.step = 1
# if "failed_attempts" not in st.session_state:
#     st.session_state.failed_attempts = 0
# if "current_user" not in st.session_state:
#     st.session_state.current_user = ""
# if "current_fullname" not in st.session_state:
#     st.session_state.current_fullname = ""
# if "is_admin" not in st.session_state:
#     st.session_state.is_admin = False
# if "admin_selected_user" not in st.session_state:
#     st.session_state.admin_selected_user = ""
# if "setup_done" not in st.session_state:
#     st.session_state.setup_done = False
# if "show_settings" not in st.session_state:
#     st.session_state.show_settings = False
# if "active_prefs" not in st.session_state:
#     st.session_state.active_prefs = default_prefs()
# 
# if "q_lessons" not in st.session_state:
#     st.session_state.q_lessons = []
#     st.session_state.q_types = []
#     st.session_state.q_levels = []
#     st.session_state.q_texts = []
#     st.session_state.q_options = []
#     st.session_state.q_correct = []
#     st.session_state.q_explain = []
#     st.session_state.q_keywords = []
#     st.session_state.q_num_ans = []
# 
# if "selected_grade" not in st.session_state:
#     st.session_state.selected_grade = ""
#     st.session_state.selected_major = ""
#     st.session_state.selected_book = ""
#     st.session_state.target_lesson = 1
#     st.session_state.exam_start_time = 0.0
#     st.session_state.exam_duration_sec = 0
#     st.session_state.exam_results = []
#     st.session_state.exam_saved_flag = False
#     st.session_state.last_cert_serial = ""
#     st.session_state.last_tab_switches = 0
# 
# # ==============================================================================
# # بخش ۳: استایل نئونی، تعویض خودکار رنگ هر ۴ ثانیه، راست‌چین کامل و گزینه‌های بزرگ
# # ==============================================================================
# 
# prefs = st.session_state.active_prefs
# active_font_css = get_font_css(prefs["font_name"])
# base_font_px = int(prefs["font_size"])
# opt_font_px = int(prefs["option_size"])
# user_text_color = prefs["text_color"]
# auto_neon_enabled = bool(prefs["auto_neon"])
# fixed_idx = int(prefs["fixed_theme_index"]) % len(NEON_THEMES)
# glow_level = prefs["glow_level"]
# card_radius = int(prefs["card_radius"])
# active_avatar = prefs.get("avatar", "🧑‍🎓")
# sound_enabled = bool(prefs.get("sound_on", True))
# 
# if glow_level == "ملایم":
#     glow_px, glow_strong = "8px", "14px"
# elif glow_level == "متوسط":
#     glow_px, glow_strong = "15px", "24px"
# else:
#     glow_px, glow_strong = "22px", "36px"
# 
# initial_theme = NEON_THEMES[fixed_idx]
# init_n1, init_n2, init_bg1, init_bg2 = initial_theme[1], initial_theme[2], initial_theme[3], initial_theme[4]
# 
# auto_css_block = ""
# if auto_neon_enabled:
#     auto_css_block = """
# @keyframes autoNeonBorder {
#     0%   { border-color: #00e5ff; box-shadow: 0 0 __GLOW__ #00e5ff88; }
#     8.3% { border-color: #d500f9; box-shadow: 0 0 __GLOW__ #d500f988; }
#     16.6%{ border-color: #00ff9d; box-shadow: 0 0 __GLOW__ #00ff9d88; }
#     25%  { border-color: #ff2a85; box-shadow: 0 0 __GLOW__ #ff2a8588; }
#     33.3%{ border-color: #ffd600; box-shadow: 0 0 __GLOW__ #ffd60088; }
#     41.6%{ border-color: #ff6d00; box-shadow: 0 0 __GLOW__ #ff6d0088; }
#     50%  { border-color: #c6ff00; box-shadow: 0 0 __GLOW__ #c6ff0088; }
#     58.3%{ border-color: #ea80fc; box-shadow: 0 0 __GLOW__ #ea80fc88; }
#     66.6%{ border-color: #ff1744; box-shadow: 0 0 __GLOW__ #ff174488; }
#     75%  { border-color: #18ffff; box-shadow: 0 0 __GLOW__ #18ffff88; }
#     83.3%{ border-color: #ffea00; box-shadow: 0 0 __GLOW__ #ffea0088; }
#     91.6%{ border-color: #64ffda; box-shadow: 0 0 __GLOW__ #64ffda88; }
#     100% { border-color: #00e5ff; box-shadow: 0 0 __GLOW__ #00e5ff88; }
# }
# @keyframes autoNeonBg {
#     0%   { background: linear-gradient(135deg, #071326 0%, #0d2547 100%); }
#     8.3% { background: linear-gradient(135deg, #120624 0%, #240b47 100%); }
#     16.6%{ background: linear-gradient(135deg, #041c1a 0%, #093338 100%); }
#     25%  { background: linear-gradient(135deg, #1d0721 0%, #0c1d3d 100%); }
#     33.3%{ background: linear-gradient(135deg, #141426 0%, #0d2438 100%); }
#     41.6%{ background: linear-gradient(135deg, #21080c 0%, #331006 100%); }
#     50%  { background: linear-gradient(135deg, #0c1c06 0%, #06291a 100%); }
#     58.3%{ background: linear-gradient(135deg, #160726 0%, #220d3d 100%); }
#     66.6%{ background: linear-gradient(135deg, #1f0612 0%, #081838 100%); }
#     75%  { background: linear-gradient(135deg, #041a24 0%, #0a2f3f 100%); }
#     83.3%{ background: linear-gradient(135deg, #1a1205 0%, #220733 100%); }
#     91.6%{ background: linear-gradient(135deg, #05211c 0%, #29120c 100%); }
#     100% { background: linear-gradient(135deg, #071326 0%, #0d2547 100%); }
# }
# .stApp { animation: autoNeonBg 48s linear infinite !important; }
# .neon-header, .neon-card, .lesson-banner { animation: autoNeonBorder 48s linear infinite !important; }
# """.replace("__GLOW__", glow_px)
# 
# css_code = """
# <style>
# @import url('https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/Vazirmatn-font-face.css');
# @import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Lalezar&family=Noto+Naskh+Arabic:wght@400;600;700&family=Readex+Pro:wght@400;600;700&display=swap');
# 
# :root {
#     --neon1: __N1__;
#     --neon2: __N2__;
#     --bg1: __BG1__;
#     --bg2: __BG2__;
#     --txt: __TXT__;
# }
# 
# html, body, .stApp {
#     direction: rtl !important;
#     text-align: right !important;
#     font-family: __FONT__ !important;
#     font-size: __FSIZE__px !important;
#     color: var(--txt) !important;
# }
# 
# .stApp {
#     background: radial-gradient(circle at 15% 15%, rgba(0,229,255,0.14) 0%, transparent 38%),
#                 radial-gradient(circle at 85% 80%, rgba(213,0,249,0.14) 0%, transparent 40%),
#                 linear-gradient(135deg, var(--bg1) 0%, var(--bg2) 100%);
#     background-attachment: fixed;
#     transition: background 1.2s ease;
# }
# 
# /* راست‌چین کامل همه بخش‌های فارسی */
# .stMarkdown, .stMarkdown p, .stMarkdown div, .stMarkdown span,
# .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4,
# .stMarkdown li, .stMarkdown ul, .stMarkdown ol,
# [data-testid="stCaptionContainer"],
# [data-testid="stAlert"], [data-testid="stAlert"] p, [data-testid="stAlert"] div,
# [data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label,
# [data-testid="stExpander"], [data-testid="stExpander"] summary, [data-testid="stExpanderDetails"],
# [data-testid="stMetric"], [data-testid="stMetricLabel"], [data-testid="stMetricValue"],
# [data-baseweb="tab-list"], [data-baseweb="tab"],
# div[data-baseweb="select"], div[data-baseweb="select"] *,
# div[data-baseweb="popover"], ul[role="listbox"], li[role="option"],
# .stTextArea textarea, .stSelectbox, .stNumberInput label,
# .stCheckbox label, .stToggle label, .stRadio, .stRadio label {
#     direction: rtl !important;
#     text-align: right !important;
#     font-family: __FONT__ !important;
# }
# 
# .stMarkdown p, .stMarkdown li, [data-testid="stAlert"] p {
#     font-size: __FSIZE__px !important;
#     line-height: 1.9 !important;
#     color: var(--txt);
# }
# 
# textarea, select, input[type="text"] {
#     direction: rtl !important;
#     text-align: right !important;
#     font-family: __FONT__ !important;
# }
# 
# /* فقط فیلدهای انگلیسی نام کاربری و رمز چپ‌چین */
# input[type="password"],
# input[placeholder*="amirali"],
# input[placeholder*="mahdi"],
# input[placeholder*="ali@"],
# input[placeholder*="@azmon.ir"] {
#     direction: ltr !important;
#     text-align: left !important;
# }
# 
# /* مخفی کردن فیلد همگام‌سازی ضدتقلب (قابل دسترسی برای JS) */
# div[data-testid="stTextInput"]:has(input[placeholder="__cheat_sync_val__"]) {
#     position: fixed !important;
#     left: -9999px !important;
#     top: -9999px !important;
#     opacity: 0 !important;
#     height: 1px !important;
#     width: 1px !important;
#     overflow: hidden !important;
#     pointer-events: none !important;
# }
# 
# [data-baseweb="tab-list"] {
#     justify-content: flex-start !important;
#     gap: 10px;
# }
# button[data-baseweb="tab"] {
#     font-weight: 800 !important;
#     color: var(--txt) !important;
# }
# 
# .neon-header {
#     background: rgba(255, 255, 255, 0.06);
#     border: 2.5px solid var(--neon1);
#     border-radius: __RADIUS__px;
#     padding: 16px 22px;
#     margin-bottom: 18px;
#     box-shadow: 0 0 __GLOW__ var(--neon1), inset 0 0 12px rgba(255,255,255,0.08);
#     display: flex;
#     align-items: center;
#     justify-content: space-between;
#     flex-wrap: wrap;
#     gap: 15px;
#     transition: border-color 1s ease, box-shadow 1s ease;
# }
# 
# .neon-title {
#     font-size: 1.7rem !important;
#     font-weight: 900 !important;
#     color: var(--txt) !important;
#     text-shadow: 0 0 10px var(--neon1), 0 0 22px var(--neon2);
#     margin: 0 !important;
#     font-family: __FONT__ !important;
# }
# 
# .neon-subtitle {
#     font-size: 0.96rem !important;
#     color: #e4f2ff;
#     margin-top: 4px;
# }
# 
# .neon-card {
#     background: rgba(255, 255, 255, 0.065);
#     border: 2px solid var(--neon2);
#     border-radius: __RADIUS__px;
#     padding: 20px;
#     margin-bottom: 18px;
#     box-shadow: 0 0 __GLOW__ rgba(0, 229, 255, 0.25);
#     backdrop-filter: blur(8px);
#     transition: border-color 1s ease, box-shadow 1s ease;
# }
# 
# .lesson-banner {
#     background: linear-gradient(90deg, rgba(255,255,255,0.12), rgba(255,255,255,0.04));
#     border-right: 7px solid var(--neon1);
#     border-radius: 14px;
#     padding: 12px 18px;
#     margin: 24px 0 14px 0;
#     font-size: 1.25rem;
#     font-weight: 900;
#     color: var(--txt);
#     box-shadow: 0 0 __GLOW__ rgba(0, 229, 255, 0.28);
# }
# 
# .badge-chip {
#     display: inline-block;
#     padding: 7px 14px;
#     margin: 5px;
#     border-radius: 20px;
#     border: 2px solid var(--neon1);
#     background: rgba(0, 0, 0, 0.35);
#     font-weight: 800;
#     font-size: 0.95rem;
#     box-shadow: 0 0 10px rgba(0, 229, 255, 0.35);
# }
# 
# .lb-row {
#     display: flex;
#     justify-content: space-between;
#     align-items: center;
#     padding: 10px 16px;
#     margin: 6px 0;
#     border-radius: 12px;
#     border: 1.5px solid var(--neon2);
#     background: rgba(255, 255, 255, 0.06);
#     font-weight: 800;
# }
# 
# .cheat-banner {
#     display: none;
#     direction: rtl;
#     background: rgba(180, 0, 35, 0.92);
#     border: 2.5px solid #ff5252;
#     border-radius: 14px;
#     padding: 12px 18px;
#     margin: 10px 0;
#     color: #fff;
#     font-weight: 900;
#     font-size: 1.05rem;
#     text-align: center;
#     box-shadow: 0 0 22px #ff1744;
# }
# 
# .stButton > button, .stDownloadButton > button {
#     background: linear-gradient(90deg, var(--neon2), var(--neon1)) !important;
#     color: #051020 !important;
#     font-weight: 900 !important;
#     font-family: __FONT__ !important;
#     font-size: 1.02rem !important;
#     border: none !important;
#     border-radius: 12px !important;
#     padding: 10px 22px !important;
#     box-shadow: 0 0 __GLOW__ var(--neon1) !important;
#     transition: transform 0.2s ease, box-shadow 0.4s ease, background 1s ease !important;
# }
# .stButton > button:hover, .stDownloadButton > button:hover {
#     transform: scale(1.03);
#     box-shadow: 0 0 __GLOWSTRONG__ var(--neon1) !important;
# }
# 
# /* گزینه‌های تستی بزرگ، پررنگ و واضح */
# div[data-testid="stRadio"] > div[role="radiogroup"] {
#     display: flex !important;
#     flex-direction: column !important;
#     gap: 12px !important;
#     width: 100% !important;
#     direction: rtl !important;
# }
# 
# div[data-testid="stRadio"] > div[role="radiogroup"] > label {
#     background: rgba(255, 255, 255, 0.09) !important;
#     border: 2px solid var(--neon2) !important;
#     border-radius: 14px !important;
#     padding: 14px 20px !important;
#     margin: 0 !important;
#     width: 100% !important;
#     cursor: pointer !important;
#     display: flex !important;
#     flex-direction: row !important;
#     align-items: center !important;
#     justify-content: flex-start !important;
#     box-shadow: 0 0 10px rgba(0, 0, 0, 0.28) !important;
#     transition: all 0.22s ease !important;
# }
# 
# div[data-testid="stRadio"] > div[role="radiogroup"] > label:hover {
#     background: rgba(255, 255, 255, 0.16) !important;
#     border-color: var(--neon1) !important;
#     box-shadow: 0 0 __GLOW__ var(--neon1) !important;
#     transform: translateX(-4px);
# }
# 
# div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input:checked) {
#     background: rgba(0, 229, 255, 0.22) !important;
#     border: 3px solid var(--neon1) !important;
#     box-shadow: 0 0 __GLOWSTRONG__ var(--neon1) !important;
# }
# 
# div[data-testid="stRadio"] > div[role="radiogroup"] > label > div:first-child {
#     transform: scale(1.45) !important;
#     margin-left: 14px !important;
#     margin-right: 4px !important;
# }
# 
# div[data-testid="stRadio"] > div[role="radiogroup"] > label p,
# div[data-testid="stRadio"] > div[role="radiogroup"] > label span {
#     font-size: __OPTSIZE__px !important;
#     font-weight: 800 !important;
#     color: var(--txt) !important;
#     line-height: 1.75 !important;
#     text-align: right !important;
#     direction: rtl !important;
# }
# 
# .stProgress > div > div > div > div {
#     background: linear-gradient(90deg, var(--neon2), var(--neon1)) !important;
#     box-shadow: 0 0 __GLOW__ var(--neon1);
# }
# 
# @keyframes floatHero {
#     0% { transform: translateY(0px); }
#     50% { transform: translateY(-10px); }
#     100% { transform: translateY(0px); }
# }
# @keyframes villainShake {
#     0% { transform: rotate(0deg); }
#     25% { transform: rotate(-4deg); }
#     50% { transform: rotate(4deg); }
#     75% { transform: rotate(-3deg); }
#     100% { transform: rotate(0deg); }
# }
# .hero-stage { border-radius: 22px; padding: 24px; text-align: center; margin: 18px 0; }
# .hero-svg { animation: floatHero 2.2s ease-in-out infinite; display: inline-block; }
# .villain-svg { animation: villainShake 1.4s ease-in-out infinite; display: inline-block; }
# .speech-bubble {
#     display: inline-block; margin-top: 12px; padding: 12px 24px;
#     border-radius: 18px; font-size: 1.25rem; font-weight: 900;
#     background: rgba(0, 0, 0, 0.55); border: 2px solid #ffffff;
# }
# 
# __AUTOCSS__
# </style>
# """
# 
# css_code = (css_code
#     .replace("__N1__", init_n1).replace("__N2__", init_n2)
#     .replace("__BG1__", init_bg1).replace("__BG2__", init_bg2)
#     .replace("__TXT__", user_text_color).replace("__FONT__", active_font_css)
#     .replace("__FSIZE__", str(base_font_px)).replace("__OPTSIZE__", str(opt_font_px))
#     .replace("__GLOW__", glow_px).replace("__GLOWSTRONG__", glow_strong)
#     .replace("__RADIUS__", str(card_radius)).replace("__AUTOCSS__", auto_css_block)
# )
# st.markdown(css_code, unsafe_allow_html=True)
# 
# # اسکریپت تعویض خودکار ۱۲ تم نئونی هر ۴ ثانیه
# if auto_neon_enabled:
#     themes_js_json = json.dumps(NEON_THEMES, ensure_ascii=False)
#     components.html("""
#     <script>
#       (function() {
#         var themes = __THEMES__;
#         try {
#           var pWin = window.parent;
#           var root = pWin.document.documentElement;
#           if (pWin.__azmonNeonInterval) { clearInterval(pWin.__azmonNeonInterval); }
#           if (typeof pWin.__azmonThemeIdx === "undefined") { pWin.__azmonThemeIdx = 0; }
#           function applyTheme() {
#             var t = themes[pWin.__azmonThemeIdx % themes.length];
#             root.style.setProperty("--neon1", t[1]);
#             root.style.setProperty("--neon2", t[2]);
#             root.style.setProperty("--bg1", t[3]);
#             root.style.setProperty("--bg2", t[4]);
#             var badge = pWin.document.getElementById("active-neon-name");
#             if (badge) { badge.innerText = t[0]; }
#             pWin.__azmonThemeIdx = (pWin.__azmonThemeIdx + 1) % themes.length;
#           }
#           applyTheme();
#           pWin.__azmonNeonInterval = setInterval(applyTheme, 4000);
#         } catch (e) {}
#       })();
#     </script>
#     """.replace("__THEMES__", themes_js_json), height=0)
# else:
#     components.html("""
#     <script>
#       try {
#         var pWin = window.parent;
#         if (pWin.__azmonNeonInterval) { clearInterval(pWin.__azmonNeonInterval); pWin.__azmonNeonInterval = null; }
#         var root = pWin.document.documentElement;
#         root.style.setProperty("--neon1", "__N1__");
#         root.style.setProperty("--neon2", "__N2__");
#         root.style.setProperty("--bg1", "__BG1__");
#         root.style.setProperty("--bg2", "__BG2__");
#       } catch (e) {}
#     </script>
#     """.replace("__N1__", init_n1).replace("__N2__", init_n2).replace("__BG1__", init_bg1).replace("__BG2__", init_bg2), height=0)
# 
# # تابع جاوااسکریپت افکت صوتی (کلیک گزینه + صدای نتیجه کارنامه)
# def inject_click_sound_listener(enabled):
#     js_enabled = "true" if enabled else "false"
#     components.html("""
#     <script>
#       try {
#         var pWin = window.parent;
#         pWin.__azmonSoundOn = __ON__;
#         if (!pWin.__azmonPlayTone) {
#           pWin.__azmonPlayTone = function(freq, dur, type, vol) {
#             if (!pWin.__azmonSoundOn) return;
#             try {
#               var AC = pWin.AudioContext || pWin.webkitAudioContext;
#               if (!AC) return;
#               if (!pWin.__azmonAC) { pWin.__azmonAC = new AC(); }
#               var ctx = pWin.__azmonAC;
#               if (ctx.state === "suspended") { ctx.resume(); }
#               var osc = ctx.createOscillator();
#               var gain = ctx.createGain();
#               osc.type = type || "sine";
#               osc.frequency.setValueAtTime(freq, ctx.currentTime);
#               gain.gain.setValueAtTime(vol || 0.12, ctx.currentTime);
#               gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + dur);
#               osc.connect(gain);
#               gain.connect(ctx.destination);
#               osc.start();
#               osc.stop(ctx.currentTime + dur);
#             } catch(e) {}
#           };
#         }
#         if (pWin.__azmonClickHandler) {
#           pWin.document.removeEventListener("click", pWin.__azmonClickHandler, true);
#         }
#         pWin.__azmonClickHandler = function(ev) {
#           var lbl = ev.target && ev.target.closest ? ev.target.closest('div[data-testid="stRadio"] label') : null;
#           if (lbl) { pWin.__azmonPlayTone(660, 0.09, "triangle", 0.11); }
#         };
#         pWin.document.addEventListener("click", pWin.__azmonClickHandler, true);
#       } catch(e) {}
#     </script>
#     """.replace("__ON__", js_enabled), height=0)
# 
# def play_result_sound(score_20, enabled):
#     if not enabled:
#         return
#     if score_20 >= 17:
#         mode = "great"
#     elif score_20 >= 12:
#         mode = "good"
#     else:
#         mode = "bad"
#     components.html("""
#     <script>
#       try {
#         var pWin = window.parent;
#         var AC = pWin.AudioContext || pWin.webkitAudioContext;
#         if (AC) {
#           var ctx = pWin.__azmonAC || new AC();
#           pWin.__azmonAC = ctx;
#           if (ctx.state === "suspended") { ctx.resume(); }
#           function beep(f, startOff, dur, tp) {
#             var osc = ctx.createOscillator();
#             var g = ctx.createGain();
#             osc.type = tp;
#             osc.frequency.setValueAtTime(f, ctx.currentTime + startOff);
#             g.gain.setValueAtTime(0.14, ctx.currentTime + startOff);
#             g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + startOff + dur);
#             osc.connect(g); g.connect(ctx.destination);
#             osc.start(ctx.currentTime + startOff);
#             osc.stop(ctx.currentTime + startOff + dur);
#           }
#           var m = "__MODE__";
#           if (m === "great") {
#             beep(523, 0.0, 0.22, "triangle");
#             beep(659, 0.14, 0.22, "triangle");
#             beep(784, 0.28, 0.25, "triangle");
#             beep(1046, 0.44, 0.45, "sine");
#           } else if (m === "good") {
#             beep(440, 0.0, 0.2, "sine");
#             beep(554, 0.16, 0.2, "sine");
#             beep(659, 0.32, 0.35, "sine");
#           } else {
#             beep(260, 0.0, 0.28, "sawtooth");
#             beep(210, 0.24, 0.30, "sawtooth");
#             beep(165, 0.48, 0.45, "sawtooth");
#           }
#         }
#       } catch(e) {}
#     </script>
#     """.replace("__MODE__", mode), height=0)
# 
# inject_click_sound_listener(sound_enabled)
# 
# # هدر بالای صفحه + دکمه سریع قطع/وصل صدا و آپلود لوگو
# col_logo, col_top_ctrl = st.columns([4, 1])
# with col_top_ctrl:
#     sound_btn_txt = "🔊 صدا: روشن" if sound_enabled else "🔇 صدا: خاموش"
#     if st.session_state.current_user != "" and (not st.session_state.is_admin):
#         if st.button(sound_btn_txt, use_container_width=True, key="quick_sound_btn"):
#             new_so = not sound_enabled
#             st.session_state.active_prefs["sound_on"] = new_so
#             d_tmp = load_data()
#             up_tmp = get_user_prefs(d_tmp, st.session_state.current_user)
#             up_tmp["sound_on"] = new_so
#             d_tmp["user_prefs"][st.session_state.current_user] = up_tmp
#             save_data(d_tmp)
#             st.rerun()
#     uploaded_logo = st.file_uploader("لوگوی دلخواه", type=["png", "jpg", "jpeg"], label_visibility="collapsed")
#     if uploaded_logo is not None:
#         st.image(uploaded_logo, width=78)
# 
# with col_logo:
#     mode_label = 'تعویض خودکار هر ۴ ثانیه: <span id="active-neon-name">' + initial_theme[0] + '</span>' if auto_neon_enabled else 'تم ثابت: ' + initial_theme[0]
#     storage_tag = "ذخیره دائمی (Drive)" if "drive/MyDrive" in DATA_FILE else "ذخیره محلی"
#     header_html = """
#     <div class="neon-header">
#         <div style="display:flex; align-items:center; gap:15px;">
#             <svg width="60" height="60" viewBox="0 0 100 100">
#                 <polygon points="50,5 93,28 93,72 50,95 7,72 7,28" fill="none" stroke="var(--neon1)" stroke-width="5"/>
#                 <text x="50" y="61" text-anchor="middle" fill="#ffffff" font-size="38" font-weight="bold">⚡</text>
#             </svg>
#             <div>
#                 <h1 class="neon-title">سامانه رسمی آزمون آنلاین هوشمند (اول تا دوازدهم)</h1>
#                 <div class="neon-subtitle">نسخه ۷ | __STAG__ | __MODE__ 🚀</div>
#             </div>
#         </div>
#     </div>
#     """.replace("__MODE__", mode_label).replace("__STAG__", storage_tag)
#     st.markdown(header_html, unsafe_allow_html=True)
# 
# # ==============================================================================
# # بخش ۴: توابع بررسی نام کاربری، رمز، ساعت واقعی، مدال‌ها، جدول برترین‌ها و خروجی‌ها
# # ==============================================================================
# 
# def clean_hidden_chars(text):
#     t = str(text)
#     for ch in ["\u200e", "\u200f", "\u200c", "\u202a", "\u202b", "\u202c", "\u2066", "\u2067", "\u2068", "\u2069", "\ufeff"]:
#         t = t.replace(ch, "")
#     return t
# 
# def normalize_persian_text(text):
#     t = str(text).strip().lower()
#     persian_digits = "۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩"
#     english_digits = "01234567890123456789"
#     t = t.translate(str.maketrans(persian_digits, english_digits))
#     t = t.replace("ي", "ی").replace("ك", "ک").replace("ة", "ه")
#     t = t.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("\u200c", " ")
#     for ch in ["،", "؛", ":", "!", "؟", "(", ")", "[", "]", "{", "}", "«", "»", "\"", "'", "٫"]:
#         t = t.replace(ch, " ")
#     return " ".join(t.split())
# 
# def check_username_rules(raw_username):
#     u = clean_hidden_chars(raw_username).strip().lower()
#     if len(u) == 0:
#         return False, "❌ خطا: لطفاً نام کاربری را وارد کنید (مثال: amirali@azmon.ir)."
#     if u == SECRET_ADMIN_USER:
#         return False, "❌ خطا: این نام کاربری رزرو شده است."
#     if not u.isascii():
#         return False, "❌ خطا: کیبورد شما فارسی است! لطفاً انگلیسی تایپ کنید (مثال: amirali@azmon.ir)."
#     suffix = "@azmon.ir"
#     if not u.endswith(suffix):
#         return False, "❌ خطا: نام کاربری باید حتماً به @azmon.ir ختم شود (مثال: amirali@azmon.ir)."
#     name_part = u[:-len(suffix)]
#     if len(name_part) < 3:
#         return False, "❌ خطا: بخش قبل از @azmon.ir باید حداقل ۳ حرف انگلیسی داشته باشد."
#     if " " in name_part:
#         return False, "❌ خطا: در نام کاربری نباید فاصله بگذارید."
#     if "@" in name_part:
#         return False, "❌ خطا: فقط یک علامت @ (در @azmon.ir) مجاز است."
#     if not name_part[:3].isalpha():
#         return False, "❌ خطا: ۳ حرف اول نام کاربری باید فقط حروف انگلیسی باشد (بدون علامت، نقطه یا عدد)."
#     return True, u
# 
# def check_password_rules(raw_password):
#     p = clean_hidden_chars(raw_password)
#     if len(p) == 0:
#         return False, "❌ خطا: لطفاً رمز عبور را وارد کنید (مثال: amirh2)."
#     if not p.isascii():
#         return False, "❌ خطا: کیبورد شما فارسی است! رمز عبور باید انگلیسی باشد."
#     if len(p) < 6:
#         return False, "❌ خطا: رمز عبور باید حداقل ۶ کاراکتر داشته باشد."
#     if "@azmon.ir" in p.lower():
#         return False, "❌ خطا: رمز عبور نباید شامل @azmon.ir باشد."
#     if " " in p:
#         return False, "❌ خطا: رمز عبور نباید فاصله داشته باشد."
#     if not p[:3].isalpha():
#         return False, "❌ خطا: ۳ حرف اول رمز عبور باید فقط حروف انگلیسی باشد (بدون علامت، نقطه یا عدد)."
#     return True, p
# 
# def render_live_clock(neon_color):
#     components.html("""
#     <div style="direction:rtl; font-family:Tahoma,sans-serif; background:rgba(5,15,35,0.85);
#         border:2px solid __COL__; border-radius:14px; padding:12px 18px; text-align:center;
#         color:#fff; box-shadow:0 0 14px __COL__66;">
#         <div id="live-time" style="font-size:24px; font-weight:900; color:__COL__; letter-spacing:2px;">--:--:--</div>
#         <div id="live-date" style="font-size:13px; color:#dbeafe; margin-top:4px;">در حال خواندن تاریخ...</div>
#     </div>
#     <script>
#       function updateClock() {
#         var now = new Date();
#         try {
#           document.getElementById('live-time').innerText = '🕒 ' + now.toLocaleTimeString('fa-IR', {hour:'2-digit', minute:'2-digit', second:'2-digit', hour12:false});
#           document.getElementById('live-date').innerText = '📅 ' + now.toLocaleDateString('fa-IR', {weekday:'long', year:'numeric', month:'long', day:'numeric'});
#         } catch(e) {
#           document.getElementById('live-time').innerText = now.toTimeString().slice(0,8);
#         }
#       }
#       updateClock();
#       setInterval(updateClock, 1000);
#     </script>
#     """.replace("__COL__", neon_color), height=88)
# 
# def compute_user_badges(user_exams):
#     badges = []
#     n = len(user_exams)
#     if n >= 1:
#         badges.append(["🌟", "شروع قدرتمند", "تکمیل اولین آزمون"])
#     if n >= 3:
#         badges.append(["🔥", "دانش‌آموز پرتلاش", "حداقل ۳ آزمون کامل"])
#     if n >= 5:
#         badges.append(["🏅", "قهرمان پیگیر", "حداقل ۵ آزمون کامل"])
#     if any(r.get("score_20", 0) >= 20 for r in user_exams):
#         badges.append(["💎", "اولین نمره ۲۰", "کسب نمره کامل ۲۰ از ۲۰"])
#     if n >= 2 and (sum(r.get("score_20", 0) for r in user_exams) / n) >= 17:
#         badges.append(["👑", "معدل طلایی", "میانگین ۱۷ به بالا"])
#     if any(any(k in r.get("book", "") for k in ["ریاضی", "حسابان", "هندسه", "آمار", "گسسته"]) and r.get("score_20", 0) >= 18 for r in user_exams):
#         badges.append(["🧮", "استاد ریاضی", "نمره ۱۸+ در درس ریاضی"])
#     if any(any(k in r.get("book", "") for k in ["علوم تجربی", "فیزیک", "شیمی", "زیست"]) and r.get("score_20", 0) >= 18 for r in user_exams):
#         badges.append(["🔬", "دانشمند علوم", "نمره ۱۸+ در علوم و آزمایشگاهی"])
#     if any(r.get("wrong_count", 1) == 0 and r.get("partial_count", 1) == 0 and r.get("blank_count", 1) == 0 for r in user_exams):
#         badges.append(["🎯", "بی‌نقص", "پاسخ صحیح به تمام سوالات"])
#     if any(int(r.get("tab_switches", 0)) == 0 for r in user_exams):
#         badges.append(["🛡️", "آزمون‌دهنده صادق", "آزمون بدون خروج از صفحه"])
#     return badges
# 
# def render_badges_html(badges):
#     if len(badges) == 0:
#         return "<p>هنوز مدالی دریافت نشده است؛ اولین آزمون را تمام کن تا مدال بگیری!</p>"
#     out = '<div style="display:flex; flex-wrap:wrap; gap:6px;">'
#     for b in badges:
#         out += f'<span class="badge-chip" title="{html_mod.escape(b[2])}">{b[0]} {html_mod.escape(b[1])}</span>'
#     out += '</div>'
#     return out
# 
# def render_leaderboard(data):
#     # جدول برترین‌ها: فقط نام کوچک + آواتار، بر اساس بالاترین میانگین نمره از ۲۰
#     rows = []
#     history = data["exam_history"]
#     for i, u_name in enumerate(data["usernames"]):
#         u_exams = [r for r in history if r.get("username") == u_name]
#         if len(u_exams) > 0:
#             avg_20 = round(sum(r.get("score_20", 0) for r in u_exams) / len(u_exams), 2)
#             fn_parts = data["full_names"][i].strip().split()
#             first_name = fn_parts[0] if len(fn_parts) > 0 else "دانش‌آموز"
#             av = get_user_prefs(data, u_name).get("avatar", "🧑‍🎓")
#             rows.append([avg_20, len(u_exams), first_name, av])
# 
#     st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#     st.subheader("🏆 جدول برترین‌ها (بر اساس میانگین نمره از ۲۰)")
#     if len(rows) == 0:
#         st.info("هنوز آزمونی ثبت نشده است. اولین نفر جدول باش!")
#     else:
#         rows.sort(key=lambda x: (x[0], x[1]), reverse=True)
#         medals = ["🥇", "🥈", "🥉"]
#         for rank_i, r in enumerate(rows[:10]):
#             badge = medals[rank_i] if rank_i < 3 else f"#{rank_i + 1}"
#             row_html = f"""
#             <div class="lb-row">
#                 <div>{badge}   {r[3]}   {html_mod.escape(r[2])}</div>
#                 <div>میانگین: <span style="color:var(--neon1);">{r[0]} / 20</span>  |  ({r[1]} آزمون)</div>
#             </div>
#             """
#             st.markdown(row_html, unsafe_allow_html=True)
#     st.markdown('</div>', unsafe_allow_html=True)
# 
# def build_certificate_html(full_name, avatar, grade, major, book, target_lesson, score_20, percent, date_str, serial_code):
#     if score_20 >= 20:
#         tier_title = "نشان الماس — ممتاز کامل"
#         accent = "#00f5d4"
#     elif score_20 >= 18.5:
#         tier_title = "نشان طلایی — عملکرد عالی"
#         accent = "#ffd600"
#     else:
#         tier_title = "نشان نقره‌ای — درخشان"
#         accent = "#80d8ff"
# 
#     safe_name = html_mod.escape(full_name)
#     safe_book = html_mod.escape(book)
#     safe_grade = html_mod.escape(grade + ((" — رشته " + major) if major else ""))
#     safe_date = html_mod.escape(date_str)
#     safe_serial = html_mod.escape(serial_code)
# 
#     return f"""<!DOCTYPE html>
# <html lang="fa" dir="rtl">
# <head>
# <meta charset="UTF-8">
# <title>تقدیرنامه دیجیتال — {safe_name}</title>
# <style>
# @import url('https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/Vazirmatn-font-face.css');
# body {{
#     font-family: 'Vazirmatn', Tahoma, sans-serif;
#     background: #060b18;
#     color: #ffffff;
#     margin: 0;
#     padding: 30px;
#     text-align: center;
#     -webkit-print-color-adjust: exact !important;
#     print-color-adjust: exact !important;
# }}
# .cert {{
#     max-width: 820px;
#     margin: auto;
#     padding: 45px 40px;
#     background: radial-gradient(circle at top, #12294d 0%, #070e1f 70%);
#     border: 4px solid {accent};
#     border-radius: 26px;
#     box-shadow: 0 0 38px {accent}88, inset 0 0 24px #2979ff55;
#     position: relative;
# }}
# .inner {{
#     border: 1.5px dashed {accent}aa;
#     border-radius: 18px;
#     padding: 32px 24px;
# }}
# h1 {{
#     font-size: 2.3rem;
#     color: {accent};
#     margin: 10px 0 4px 0;
#     text-shadow: 0 0 18px {accent};
# }}
# .tier {{
#     display: inline-block;
#     padding: 6px 22px;
#     border-radius: 99px;
#     border: 2px solid {accent};
#     background: rgba(0,0,0,0.4);
#     font-weight: 900;
#     margin: 12px 0;
#     color: {accent};
# }}
# .student {{
#     font-size: 2rem;
#     font-weight: 900;
#     margin: 18px 0 8px 0;
#     color: #ffffff;
#     text-shadow: 0 0 12px #00e5ff;
# }}
# .desc {{
#     font-size: 1.15rem;
#     line-height: 2.1;
#     color: #e3f2fd;
# }}
# .stats {{
#     display: flex;
#     justify-content: center;
#     gap: 20px;
#     flex-wrap: wrap;
#     margin: 24px 0;
# }}
# .pill {{
#     background: rgba(255,255,255,0.08);
#     border: 1.5px solid {accent};
#     border-radius: 14px;
#     padding: 10px 22px;
#     font-weight: 800;
#     font-size: 1.05rem;
# }}
# .footer {{
#     display: flex;
#     justify-content: space-between;
#     margin-top: 28px;
#     font-size: 0.92rem;
#     color: #b0c4de;
#     padding: 0 16px;
# }}
# .print-btn {{
#     margin-top: 22px;
#     padding: 12px 28px;
#     border: none;
#     border-radius: 12px;
#     background: linear-gradient(90deg, #2979ff, {accent});
#     color: #051020;
#     font-family: 'Vazirmatn', Tahoma, sans-serif;
#     font-size: 1rem;
#     font-weight: 900;
#     cursor: pointer;
# }}
# @media print {{ .print-btn {{ display: none; }} body {{ padding: 0; background: #060b18; }} }}
# </style>
# </head>
# <body>
#   <div class="cert">
#     <div class="inner">
#       <svg width="86" height="86" viewBox="0 0 100 100">
#         <polygon points="50,4 63,34 95,38 71,60 77,92 50,76 23,92 29,60 5,38 37,34" fill="{accent}" stroke="#ffffff" stroke-width="3"/>
#       </svg>
#       <h1>تقدیرنامه دیجیتال افتخار</h1>
#       <div class="tier">🏆 {tier_title}</div>
#       <div class="student">{avatar} {safe_name}</div>
#       <p class="desc">
#         بدین‌وسیله با افتخار گواهی می‌شود که دانش‌آموز گرامی در آزمون رسمی سامانه آنلاین هوشمند<br>
#         مقطع <b>{safe_grade}</b> — کتاب <b>{safe_book}</b> (از درس ۱ تا درس {target_lesson})<br>
#         با موفقیت درخشیده و این تقدیرنامه را کسب نموده است.
#       </p>
#       <div class="stats">
#         <div class="pill">نمره نهایی: {score_20} از ۲۰</div>
#         <div class="pill">درصد کسب‌شده: {percent}٪</div>
#       </div>
#       <div class="footer">
#         <div>📅 تاریخ صدور: {safe_date}</div>
#         <div>🔖 کد رهگیری: {safe_serial}</div>
#       </div>
#     </div>
#   </div>
#   <button class="print-btn" onclick="window.print()">🖨️ چاپ یا ذخیره به‌صورت PDF</button>
# </body>
# </html>"""
# 
# def build_csv_bytes(rows):
#     buf = io.StringIO()
#     writer = csv.writer(buf)
#     writer.writerow(["نام واقعی", "نام کاربری", "تاریخ و ساعت", "پایه", "رشته", "کتاب", "تا درس", "نمره از ۲۰", "درصد", "کل سوال", "پاسخ‌داده‌شده", "درست", "نیمه‌درست", "غلط", "نزده", "خروج از تب"])
#     for r in rows:
#         writer.writerow([
#             r.get("full_name", ""), r.get("username", ""), r.get("timestamp", ""),
#             r.get("grade", ""), r.get("major", ""), r.get("book", ""),
#             r.get("target_lesson", 1), r.get("score_20", 0), r.get("percent", 0),
#             r.get("total_q", 0), r.get("answered_count", 0), r.get("correct_count", 0),
#             r.get("partial_count", 0), r.get("wrong_count", 0), r.get("blank_count", 0),
#             r.get("tab_switches", 0)
#         ])
#     return buf.getvalue().encode("utf-8-sig")
# 
# def build_excel_bytes(rows):
#     try:
#         import openpyxl
#         from openpyxl.styles import Font, PatternFill, Alignment
#         wb = openpyxl.Workbook()
#         ws = wb.active
#         ws.title = "نمرات آزمون"
#         ws.views.sheetView[0].rightToLeft = True
#         headers = ["نام واقعی", "نام کاربری", "تاریخ و ساعت", "پایه", "رشته", "کتاب", "تا درس", "نمره از ۲۰", "درصد", "کل سوال", "پاسخ‌داده‌شده", "درست", "نیمه‌درست", "غلط", "نزده", "خروج از تب"]
#         ws.append(headers)
#         fill = PatternFill(start_color="0D47A1", end_color="0D47A1", fill_type="solid")
#         hfont = Font(bold=True, color="FFFFFF")
#         for col_i in range(1, len(headers) + 1):
#             cell = ws.cell(row=1, column=col_i)
#             cell.fill = fill
#             cell.font = hfont
#             cell.alignment = Alignment(horizontal="center")
#         for r in rows:
#             ws.append([
#                 r.get("full_name", ""), r.get("username", ""), r.get("timestamp", ""),
#                 r.get("grade", ""), r.get("major", ""), r.get("book", ""),
#                 r.get("target_lesson", 1), r.get("score_20", 0), r.get("percent", 0),
#                 r.get("total_q", 0), r.get("answered_count", 0), r.get("correct_count", 0),
#                 r.get("partial_count", 0), r.get("wrong_count", 0), r.get("blank_count", 0),
#                 r.get("tab_switches", 0)
#             ])
#         buf = io.BytesIO()
#         wb.save(buf)
#         return buf.getvalue()
#     except Exception:
#         return None
# 
# # ==============================================================================
# # بخش ۵: لیست کامل کتاب‌های پایه‌های اول تا دوازدهم
# # ==============================================================================
# 
# def get_books_list(grade_name, major_name):
#     if grade_name == "پایه اول":
#         return ["فارسی اول", "ریاضی اول", "علوم تجربی اول", "آموزش قرآن اول"]
#     elif grade_name == "پایه دوم":
#         return ["فارسی دوم", "ریاضی دوم", "علوم تجربی دوم", "هدیه‌های آسمان دوم", "آموزش قرآن دوم"]
#     elif grade_name == "پایه سوم":
#         return ["فارسی سوم", "ریاضی سوم", "علوم تجربی سوم", "مطالعات اجتماعی سوم", "هدیه‌های آسمان سوم", "آموزش قرآن سوم"]
#     elif grade_name == "پایه چهارم":
#         return ["فارسی چهارم", "ریاضی چهارم", "علوم تجربی چهارم", "مطالعات اجتماعی چهارم", "هدیه‌های آسمان چهارم", "آموزش قرآن چهارم"]
#     elif grade_name == "پایه پنجم":
#         return ["فارسی پنجم", "ریاضی پنجم", "علوم تجربی پنجم", "مطالعات اجتماعی پنجم", "هدیه‌های آسمان پنجم", "آموزش قرآن پنجم"]
#     elif grade_name == "پایه ششم":
#         return ["فارسی ششم", "ریاضی ششم", "علوم تجربی ششم", "مطالعات اجتماعی ششم", "هدیه‌های آسمان ششم", "آموزش قرآن ششم", "تفکر و پژوهش ششم", "کار و فناوری ششم"]
#     elif grade_name == "پایه هفتم":
#         return ["ریاضی هفتم", "علوم تجربی هفتم", "فارسی هفتم", "عربی هفتم", "زبان انگلیسی هفتم", "مطالعات اجتماعی هفتم", "پیام‌های آسمان هفتم", "آموزش قرآن هفتم", "تفکر و سبک زندگی هفتم", "کار و فناوری هفتم"]
#     elif grade_name == "پایه هشتم":
#         return ["ریاضی هشتم", "علوم تجربی هشتم", "فارسی هشتم", "عربی هشتم", "زبان انگلیسی هشتم", "مطالعات اجتماعی هشتم", "پیام‌های آسمان هشتم", "آموزش قرآن هشتم", "تفکر و سبک زندگی هشتم", "کار و فناوری هشتم"]
#     elif grade_name == "پایه نهم":
#         return ["ریاضی نهم", "علوم تجربی نهم", "فارسی نهم", "عربی نهم", "زبان انگلیسی نهم", "مطالعات اجتماعی نهم", "پیام‌های آسمان نهم", "آموزش قرآن نهم", "آمادگی دفاعی نهم", "کار و فناوری نهم"]
#     elif grade_name == "پایه دهم":
#         if major_name == "ریاضی و فیزیک":
#             return ["ریاضی ۱", "فیزیک ۱", "شیمی ۱", "هندسه ۱", "فارسی ۱", "نگارش ۱", "عربی ۱", "زبان انگلیسی ۱", "دین و زندگی ۱", "جغرافیای ایران", "آمادگی دفاعی", "تفکر و سواد رسانه‌ای"]
#         elif major_name == "علوم تجربی":
#             return ["ریاضی ۱", "زیست‌شناسی ۱", "فیزیک ۱", "شیمی ۱", "فارسی ۱", "نگارش ۱", "عربی ۱", "زبان انگلیسی ۱", "دین و زندگی ۱", "جغرافیای ایران", "آمادگی دفاعی", "تفکر و سواد رسانه‌ای"]
#         else:
#             return ["ریاضی و آمار ۱", "علوم و فنون ادبی ۱", "منطق", "اقتصاد", "جامعه‌شناسی ۱", "تاریخ ۱", "عربی ۱ (انسانی)", "فارسی ۱", "نگارش ۱", "زبان انگلیسی ۱", "دین و زندگی ۱", "جغرافیای ایران", "آمادگی دفاعی"]
#     elif grade_name == "پایه یازدهم":
#         if major_name == "ریاضی و فیزیک":
#             return ["حسابان ۱", "هندسه ۲", "آمار و احتمال", "فیزیک ۲", "شیمی ۲", "فارسی ۲", "نگارش ۲", "عربی ۲", "زبان انگلیسی ۲", "دین و زندگی ۲", "تاریخ معاصر ایران", "زمین‌شناسی"]
#         elif major_name == "علوم تجربی":
#             return ["ریاضی ۲", "زیست‌شناسی ۲", "فیزیک ۲", "شیمی ۲", "زمین‌شناسی", "فارسی ۲", "نگارش ۲", "عربی ۲", "زبان انگلیسی ۲", "دین و زندگی ۲", "تاریخ معاصر ایران", "انسان و محیط زیست"]
#         else:
#             return ["ریاضی و آمار ۲", "علوم و فنون ادبی ۲", "فلسفه ۱", "روان‌شناسی", "جامعه‌شناسی ۲", "تاریخ ۲", "جغرافیا ۲", "عربی ۲ (انسانی)", "فارسی ۲", "نگارش ۲", "زبان انگلیسی ۲", "دین و زندگی ۲"]
#     elif grade_name == "پایه دوازدهم":
#         if major_name == "ریاضی و فیزیک":
#             return ["حسابان ۲", "هندسه ۳", "ریاضیات گسسته", "فیزیک ۳", "شیمی ۳", "فارسی ۳", "نگارش ۳", "عربی ۳", "زبان انگلیسی ۳", "دین و زندگی ۳", "هویت اجتماعی", "سلامت و بهداشت"]
#         elif major_name == "علوم تجربی":
#             return ["ریاضی ۳", "زیست‌شناسی ۳", "فیزیک ۳", "شیمی ۳", "فارسی ۳", "نگارش ۳", "عربی ۳", "زبان انگلیسی ۳", "دین و زندگی ۳", "هویت اجتماعی", "سلامت و بهداشت"]
#         else:
#             return ["ریاضی و آمار ۳", "علوم و فنون ادبی ۳", "فلسفه ۲", "جامعه‌شناسی ۳", "تاریخ ۳", "جغرافیا ۳", "عربی ۳ (انسانی)", "فارسی ۳", "نگارش ۳", "زبان انگلیسی ۳", "دین و زندگی ۳", "سلامت و بهداشت"]
#     return []
# 
# # ==============================================================================
# # بخش ۶: موتور تولید خودکار سوال (پشتیبانی از سوالات اختصاصی مدیر) و تصحیح آفلاین
# # ==============================================================================
# 
# def make_num_options(correct_val, allow_negative=False, offsets=None, unit=""):
#     if offsets is None:
#         offsets = [1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 10, -10]
#     vals = [correct_val]
#     tries = 0
#     while len(vals) < 4 and tries < 80:
#         tries += 1
#         cand = correct_val + random.choice(offsets)
#         if (not allow_negative) and cand < 0:
#             cand = abs(cand) + random.randint(1, 3)
#         if cand not in vals:
#             vals.append(cand)
#     extra = 1
#     while len(vals) < 4:
#         cand = correct_val + extra
#         if cand not in vals:
#             vals.append(cand)
#         extra += 1
#     random.shuffle(vals)
#     opts = [str(v) + (" " + unit if len(unit) > 0 else "") for v in vals]
#     corr = str(correct_val) + (" " + unit if len(unit) > 0 else "")
#     return opts, corr
# 
# def fmt_signed(n):
#     return "+ " + str(n) if n >= 0 else "- " + str(abs(n))
# 
# def fmt_frac(num, den):
#     g = math.gcd(abs(num), abs(den))
#     n, d = num // g, den // g
#     return str(n) if d == 1 else str(n) + "/" + str(d)
# 
# def make_mcq_item(lesson_num, level, text, options, correct, explain):
#     shuffled = list(options)
#     random.shuffle(shuffled)
#     return ["تستی", lesson_num, level, text, shuffled, correct, explain, [], ""]
# 
# def make_desc_item(lesson_num, level, text, model_answer, keywords, explain, num_ans=""):
#     return ["تشریحی", lesson_num, level, text, [], model_answer, explain, keywords, str(num_ans)]
# 
# def grade_descriptive_offline(student_answer, keywords, num_ans):
#     norm_ans = normalize_persian_text(student_answer)
#     if len(norm_ans) == 0:
#         return 0.0, "پاسخ داده نشده است."
#     if len(str(num_ans).strip()) > 0:
#         target = normalize_persian_text(num_ans)
#         found_nums = re.findall(r"-?\d+(?:/\d+|\.\d+)?", norm_ans)
#         has_exact = (target in found_nums) or (norm_ans == target)
#         has_steps = (len(norm_ans.split()) >= 3) or any(op in student_answer for op in ["=", "+", "-", "×", "÷", "*", "/"])
#         if has_exact:
#             return (1.0, "عالی! پاسخ نهایی و توضیحات کامل و درست است.") if has_steps else (0.75, "آفرین! پاسخ عددی درست است؛ برای نمره کامل مراحل حل را هم بنویسید.")
#         if any(normalize_persian_text(kw) in norm_ans for kw in keywords):
#             return 0.25, "بخشی از فرمول یا روش مرتبط ذکر شده، اما عدد نهایی درست نیست (بدون نمره منفی)."
#         return 0.0, "پاسخ نهایی با جواب استاندارد هم‌خوانی نداشت (بدون نمره منفی)."
# 
#     if len(keywords) == 0:
#         return (0.75, "پاسخ شما ثبت و بررسی شد.") if len(norm_ans.split()) >= 5 else (0.25, "پاسخ بسیار کوتاه بود.")
#     found = [kw for kw in keywords if normalize_persian_text(kw) in norm_ans]
#     missing = [kw for kw in keywords if normalize_persian_text(kw) not in norm_ans]
#     ratio = len(found) / len(keywords)
#     if ratio >= 0.75:
#         return 1.0, "عالی! تمام نکات کلیدی در نوشته شما وجود دارد."
#     elif ratio >= 0.50:
#         return 0.75, "خوب بود! نکات تکمیلی: " + "، ".join(missing)
#     elif ratio >= 0.30:
#         return 0.5, "نصف نکات اصلی پوشش داده شد. موارد تکمیلی: " + "، ".join(missing)
#     elif len(found) >= 1:
#         return 0.25, "اشاره خوبی به «" + found[0] + "» داشتید، اما نیاز به تکمیل دارد."
#     return 0.0, "کلمات کلیدی پاسخ پیدا نشد (بدون نمره منفی)."
# 
# def gen_math_elementary_low(lesson_num, grade_name, is_desc):
#     max_n = 10 if grade_name == "پایه اول" else (45 if grade_name == "پایه دوم" else 150)
#     choices = ["add", "sub", "pattern", "place"]
#     if grade_name in ["پایه دوم", "پایه سوم"]: choices.append("mul")
#     if grade_name == "پایه سوم": choices.extend(["div", "rect_p"])
#     kind = random.choice(choices)
#     if kind == "add":
#         a, b = random.randint(2, max_n), random.randint(2, max_n)
#         ans = a + b
#         if is_desc: return make_desc_item(lesson_num, "ساده", f"مسئله: در یک سبد {a} سیب و در سبد دیگر {b} سیب هست. روی هم چند سیب داریم؟", f"{a}+{b}={ans}", ["جمع", str(ans)], f"{a}+{b}={ans}", ans)
#         opts, corr = make_num_options(ans, False, [1,-1,2,-2,10,-10])
#         return make_mcq_item(lesson_num, "ساده", f"حاصل جمع {a} + {b} برابر با چند است؟", opts, corr, f"{a}+{b}={ans}")
#     elif kind == "sub":
#         b, ans = random.randint(2, max_n), random.randint(1, max_n)
#         a = b + ans
#         if is_desc: return make_desc_item(lesson_num, "ساده", f"سارا {a} مداد داشت و {b} مداد داد به دوستش. چند مداد می‌ماند؟", f"{a}-{b}={ans}", ["تفریق", str(ans)], f"{a}-{b}={ans}", ans)
#         opts, corr = make_num_options(ans, False, [1,-1,2,-2,5,-5])
#         return make_mcq_item(lesson_num, "ساده", f"حاصل تفریق {a} - {b} کدام است؟", opts, corr, f"{a}-{b}={ans}")
#     elif kind == "mul":
#         a, b = random.randint(2, 9), random.randint(2, 9)
#         ans = a * b
#         if is_desc: return make_desc_item(lesson_num, "متوسط", f"در هر جعبه {b} مداد است. در {a} جعبه چند مداد داریم؟", f"{a}×{b}={ans}", ["ضرب", str(ans)], f"{a}×{b}={ans}", ans)
#         opts, corr = make_num_options(ans, False, [a,-a,b,-b,2,-2])
#         return make_mcq_item(lesson_num, "متوسط", f"حاصل ضرب {a} × {b} کدام گزینه است؟", opts, corr, f"{a}×{b}={ans}")
#     elif kind == "div":
#         b, ans = random.randint(2, 9), random.randint(2, 9)
#         a = b * ans
#         if is_desc: return make_desc_item(lesson_num, "متوسط", f"{a} شکلات را بین {b} نفر مساوی تقسیم می‌کنیم. به هر نفر چند شکلات می‌رسد؟", f"{a}÷{b}={ans}", ["تقسیم", str(ans)], f"{a}÷{b}={ans}", ans)
#         opts, corr = make_num_options(ans, False, [1,-1,2,-2,3,-3])
#         return make_mcq_item(lesson_num, "متوسط", f"حاصل تقسیم {a} ÷ {b} چند می‌شود؟", opts, corr, f"{a}÷{b}={ans}")
#     elif kind == "place":
#         h = 0 if grade_name == "پایه اول" else random.randint(1, 9)
#         t, o = random.randint(1, 9), random.randint(0, 9)
#         num, ans = h*100 + t*10 + o, t*10
#         txt = f"در عدد {num}، ارزش مکانی رقم ده‌گان ({t}) چند است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"ارزش مکانی ده‌گان: {ans}", ["دهگان", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, False, [10,-10,100,-1,20])
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, f"رقم {t} در جایگاه ده‌گان برابر {ans} است.")
#     elif kind == "rect_p":
#         w, h = random.randint(3, 15), random.randint(2, 10)
#         ans = 2 * (w + h)
#         txt = f"محیط مستطیلی به طول {w} و عرض {h} سانتی‌متر چند سانتی‌متر است؟"
#         if is_desc: return make_desc_item(lesson_num, "سخت", txt, f"2×({w}+{h})={ans}", ["محیط", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, False, [2,-2,4,-4,w], "سانتی‌متر")
#         return make_mcq_item(lesson_num, "سخت", txt, opts, corr, f"محیط={ans}")
#     else:
#         st_n, step = random.randint(1, 15), random.randint(2, 7)
#         seq = "، ".join([str(st_n + k*step) for k in range(4)])
#         ans = st_n + 4*step
#         txt = f"عدد بعدی در الگوی زیر کدام است؟\n{seq}، ؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"هر بار {step} اضافه می‌شود؛ عدد بعدی {ans}.", [str(step), str(ans)], f"گام={step}", ans)
#         opts, corr = make_num_options(ans, False, [1,-1,step,-step,2])
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"الگو هر بار +{step} می‌شود.")
# 
# def gen_math_elementary_high(lesson_num, is_desc):
#     kind = random.choice(["frac", "pct", "gcd", "tri_area", "tri_ang", "avg"])
#     if kind == "frac":
#         d = random.choice([4,5,6,8,10,12])
#         n1, n2 = random.randint(1, d-2), random.randint(1, d-1)
#         ans_str = fmt_frac(n1+n2, d)
#         txt = f"حاصل ساده‌شده {n1}/{d} + {n2}/{d} کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, ans_str, ["مخرج", ans_str], ans_str, ans_str)
#         opts = [ans_str]
#         for c in [fmt_frac(n1+n2+1,d), fmt_frac(max(1,n1+n2-1),d), fmt_frac(n1+n2,d+1), fmt_frac(n1+n2,2*d)]:
#             if c not in opts and len(opts) < 4: opts.append(c)
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, ans_str, ans_str)
#     elif kind == "pct":
#         pct = random.choice([10,20,25,50,75])
#         base = random.randint(2,15) * (4 if pct in [25,75] else (5 if pct==20 else (10 if pct==10 else 2)))
#         ans = (base*pct)//100
#         txt = f"{pct} درصد عدد {base} برابر با کدام گزینه است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"{ans}", ["درصد", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, False, [1,-1,2,-2,5,-5])
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"{ans}")
#     elif kind == "gcd":
#         g = random.randint(2,7)
#         a, b = g*random.choice([2,3,5]), g*random.choice([4,7,11])
#         ans = math.gcd(a,b)
#         txt = f"بزرگ‌ترین شمارنده مشترک (ب.م.م) دو عدد {a} و {b} کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "سخت", txt, f"{ans}", ["شمارنده", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, False, [1,-1,2,3,g])
#         return make_mcq_item(lesson_num, "سخت", txt, opts, corr, f"{ans}")
#     elif kind == "tri_area":
#         base, height = random.randint(3,12)*2, random.randint(3,14)
#         ans = (base*height)//2
#         txt = f"مساحت مثلثی با قاعده {base} و ارتفاع {height} سانتی‌متر چند سانتی‌متر مربع است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"{ans}", ["قاعده","ارتفاع",str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, False, [base,-base,4,-4])
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"{ans}")
#     elif kind == "tri_ang":
#         a1, a2 = random.randint(25,75), random.randint(25,80)
#         ans = 180 - a1 - a2
#         txt = f"اگر دو زاویه یک مثلث {a1} و {a2} درجه باشند، زاویه سوم چند درجه است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"{ans}", ["180", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, False, [5,-5,10,-10], "درجه")
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, "مجموع زوایای مثلث ۱۸۰ درجه است.")
#     else:
#         mean = random.randint(10,20)
#         d1, d2 = random.randint(1,4), random.randint(1,5)
#         nums = [mean-d1, mean+d1, mean-d2, mean+d2]
#         random.shuffle(nums)
#         txt = f"میانگین چهار عدد ({'، '.join(str(z) for z in nums)}) کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"{mean}", ["میانگین", str(mean)], f"{mean}", mean)
#         opts, corr = make_num_options(mean, False, [1,-1,2,-2,3])
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"{mean}")
# 
# def gen_math_middle(lesson_num, is_desc):
#     kind = random.choice(["int_ops","lin_eq","pyth","prob_bag","poly_ang","sqrt"])
#     if kind == "int_ops":
#         a, b = random.randint(-15,15), random.randint(-12,12)
#         op = random.choice(["+","-","×"])
#         ans = a+b if op=="+" else (a-b if op=="-" else a*b)
#         txt = f"حاصل عبارت اعداد صحیح ({a}) {op} ({b}) کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"{ans}", ["علامت", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, True, [1,-1,2,-2,4,-4])
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, f"{ans}")
#     elif kind == "lin_eq":
#         a, x, b = random.choice([2,3,4,5,-2,-3]), random.randint(-7,9), random.randint(-12,12)
#         c = a*x + b
#         bs = "" if b==0 else " "+fmt_signed(b)
#         txt = f"جواب معادله خطی {a}x{bs} = {c} کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"x = {x}", [str(x)], f"x={x}", x)
#         opts, corr = make_num_options(x, True, [1,-1,2,-2,3,-3])
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"x={x}")
#     elif kind == "pyth":
#         p, q, r = random.choice([(3,4,5),(6,8,10),(5,12,13),(9,12,15),(8,15,17)])
#         txt = f"در مثلث قائم‌الزاویه با دو ضلع قائمه {p} و {q} سانتی‌متر، طول وتر چند سانتی‌متر است؟"
#         if is_desc: return make_desc_item(lesson_num, "سخت", txt, f"{r}", ["فیثاغورس", str(r)], f"{r}", r)
#         opts, corr = make_num_options(r, False, [1,-1,2,-2,3], "سانتی‌متر")
#         return make_mcq_item(lesson_num, "سخت", txt, opts, corr, f"وتر={r}")
#     elif kind == "prob_bag":
#         r, b = random.randint(2,6), random.randint(2,6)
#         tot = r+b
#         ans_str = fmt_frac(r, tot)
#         txt = f"در کیسه‌ای {r} مهره قرمز و {b} مهره آبی است. احتمال انتخاب مهره قرمز کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, ans_str, ["احتمال", ans_str], ans_str, ans_str)
#         opts = [ans_str]
#         for c in [fmt_frac(b,tot), fmt_frac(r,tot+1), fmt_frac(r+1,tot+2), fmt_frac(1,tot)]:
#             if c not in opts and len(opts) < 4: opts.append(c)
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, ans_str, ans_str)
#     elif kind == "poly_ang":
#         n = random.choice([3,4,5,6,8])
#         names = {3:"مثلث",4:"چهارضلعی",5:"پنج‌ضلعی",6:"شش‌ضلعی",8:"هشت‌ضلعی"}
#         ans = (n-2)*180
#         txt = f"مجموع زاویه‌های داخلی یک {names[n]} چند درجه است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"{ans}", ["180", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, False, [90,-90,180,-180], "درجه")
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, f"{ans}")
#     else:
#         k = random.randint(3,14)
#         sq = k*k
#         if is_desc: return make_desc_item(lesson_num, "ساده", f"مقدار √{sq} را به دست آورید.", f"{k}", [str(k)], f"{k}", k)
#         opts, corr = make_num_options(2*k, False, [1,-1,2,-2,k])
#         return make_mcq_item(lesson_num, "ساده", f"حاصل √{sq} + {k} کدام است؟", opts, corr, f"{k}+{k}={2*k}")
# 
# def gen_math_high(lesson_num, is_desc):
#     kind = random.choice(["arith_seq","quad","deriv","comb","log","slope","trig"])
#     if kind == "arith_seq":
#         a1, d, n = random.randint(-4,12), random.randint(2,6), random.randint(5,11)
#         ans = a1 + (n-1)*d
#         txt = f"در دنباله حسابی با جمله اول {a1} و قدر نسبت {d}، جمله {n}ام کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"{ans}", ["دنباله", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, True, [d,-d,1,-1,2,-2])
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"{ans}")
#     elif kind == "quad":
#         r1 = random.randint(-5,5); r2 = random.randint(-5,5)
#         while r2 == r1: r2 = random.randint(-5,5)
#         b, c = -(r1+r2), r1*r2
#         bs = "" if b==0 else " "+fmt_signed(b)+"x"
#         cs = "" if c==0 else " "+fmt_signed(c)
#         ask = random.choice(["sum","prod","delta"])
#         if ask == "sum": ans, txt = r1+r2, f"مجموع ریشه‌های معادله x²{bs}{cs} = 0 کدام است؟"
#         elif ask == "prod": ans, txt = r1*r2, f"حاصل‌ضرب ریشه‌های معادله x²{bs}{cs} = 0 چند است؟"
#         else: ans, txt = b*b - 4*c, f"مقدار دلتا (Δ) معادله x²{bs}{cs} = 0 کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "سخت", txt, f"{ans}", [str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, True, [1,-1,2,-2,4,-4])
#         return make_mcq_item(lesson_num, "سخت", txt, opts, corr, f"{ans}")
#     elif kind == "deriv":
#         a, b, c, x0 = random.randint(1,3), random.randint(-4,5), random.randint(-5,5), random.randint(-2,3)
#         ans = 3*a*(x0**2) + 2*b*x0 + c
#         bs = "" if b==0 else " "+fmt_signed(b)+"x²"
#         cs = "" if c==0 else " "+fmt_signed(c)+"x"
#         txt = f"اگر f(x) = {a}x³{bs}{cs} باشد، مقدار f'({x0}) کدام است؟"
#         if is_desc: return make_desc_item(lesson_num, "سخت", txt, f"{ans}", ["مشتق", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, True, [1,-1,2,-2,3,-3])
#         return make_mcq_item(lesson_num, "سخت", txt, opts, corr, f"{ans}")
#     elif kind == "comb":
#         n = random.randint(4,7); k = random.randint(2,n-1)
#         ans = math.comb(n,k)
#         txt = f"مقدار ترکیب C({n}, {k}) برابر با چند است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"{ans}", ["ترکیب", str(ans)], f"{ans}", ans)
#         opts, corr = make_num_options(ans, False, [1,-1,2,-2,4])
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"{ans}")
#     elif kind == "log":
#         base = random.choice([2,3,5,10])
#         ans = random.randint(2,5) if base==2 else (random.randint(1,4) if base==3 else random.randint(1,3))
#         val = base**ans
#         txt = f"مقدار log_{base}({val}) برابر با کدام گزینه است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"{ans}", [str(ans)], f"{base}^{ans}={val}", ans)
#         opts, corr = make_num_options(ans, False, [1,-1,2,-2,3])
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, f"{base}^{ans}={val}")
#     elif kind == "slope":
#         m = random.choice([-4,-3,-2,-1,1,2,3,4,5])
#         dx, x1, y1 = random.randint(1,4), random.randint(-3,5), random.randint(-3,5)
#         txt = f"شیب خط گذرنده از نقاط ({x1}, {y1}) و ({x1+dx}, {y1+m*dx}) چند است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"m = {m}", ["شیب", str(m)], f"{m}", m)
#         opts, corr = make_num_options(m, True, [1,-1,2,-2,3])
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, f"m={m}")
#     else:
#         tb = random.choice([
#             ["مقدار sin(30°) کدام است؟", ["1/2","√3/2","√2/2","1"], "1/2", "سینوس ۳۰ درجه برابر ۱/۲ است."],
#             ["مقدار cos(60°) کدام است؟", ["1/2","√3/2","0","1"], "1/2", "کسینوس ۶۰ درجه برابر ۱/۲ است."],
#             ["مقدار tan(45°) چند است؟", ["1","0","1/2","√3"], "1", "تانژانت ۴۵ درجه برابر ۱ است."],
#             ["حاصل sin²(x) + cos²(x) برابر کدام است؟", ["1","0","2","-1"], "1", "اتحاد اصلی مثلثات"]
#         ])
#         if is_desc: return make_desc_item(lesson_num, "ساده", "اتحاد اصلی مثلثاتی و مقدار tan(45°) را بنویسید.", "sin²x + cos²x = 1 و tan(45°) = 1", ["1","sin","cos"], "اتحاد فیثاغورسی", "")
#         return make_mcq_item(lesson_num, "ساده", tb[0], tb[1], tb[2], tb[3])
# 
# def gen_physics_item(lesson_num, is_desc):
#     kind = random.choice(["speed","force","density","ohm","energy","temp"])
#     if kind == "speed":
#         v, t = random.randint(4,25), random.randint(2,10); d = v*t
#         txt = f"متحرکی با تندی ثابت {v} متر بر ثانیه به مدت {t} ثانیه حرکت می‌کند. مسافت طی‌شده چند متر است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"{d} متر", ["مسافت", str(d)], f"d={d}", d)
#         opts, corr = make_num_options(d, False, [5,-5,10,-10,v], "متر")
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, f"d={d}")
#     elif kind == "force":
#         m, a = random.randint(2,15), random.randint(2,8); f = m*a
#         txt = f"برای اینکه جسمی به جرم {m} کیلوگرم شتاب {a} m/s² بگیرد، چه نیروی خالصی لازم است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"{f} نیوتن", ["نیوتن", str(f)], f"F={f}", f)
#         opts, corr = make_num_options(f, False, [2,-2,4,-4,m], "نیوتن")
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"F={f}")
#     elif kind == "density":
#         rho, vol = random.randint(2,12), random.randint(3,15); mass = rho*vol
#         txt = f"جرم جسمی {mass} گرم و حجم آن {vol} cm³ است. چگالی آن چند g/cm³ است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"{rho}", ["چگالی", str(rho)], f"ρ={rho}", rho)
#         opts, corr = make_num_options(rho, False, [1,-1,2,-2,3], "g/cm³")
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"ρ={rho}")
#     elif kind == "ohm":
#         i, r = random.randint(2,8), random.randint(3,12); v = i*r
#         txt = f"اگر از مقاومت {r} اهمی جریان {i} آمپر عبور کند، اختلاف پتانسیل دو سر آن چند ولت است؟"
#         if is_desc: return make_desc_item(lesson_num, "سخت", txt, f"{v} ولت", ["اهم", str(v)], f"V={v}", v)
#         opts, corr = make_num_options(v, False, [2,-2,4,-4,r], "ولت")
#         return make_mcq_item(lesson_num, "سخت", txt, opts, corr, f"V={v}")
#     elif kind == "energy":
#         m, v = random.randint(1,6)*2, random.randint(2,8); k = (m*v*v)//2
#         txt = f"انرژی جنبشی جسمی به جرم {m} کیلوگرم با تندی {v} m/s چند ژول است؟"
#         if is_desc: return make_desc_item(lesson_num, "سخت", txt, f"{k} ژول", ["جنبشی", str(k)], f"K={k}", k)
#         opts, corr = make_num_options(k, False, [2,-2,4,-4,10], "ژول")
#         return make_mcq_item(lesson_num, "سخت", txt, opts, corr, f"K={k}")
#     else:
#         c = random.randint(0,100); k = c+273
#         txt = f"دمای {c} درجه سلسیوس در مقیاس کلوین برابر با چند است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"{k}", ["273", str(k)], f"K={k}", k)
#         opts, corr = make_num_options(k, False, [10,-10,20,-20], "کلوین")
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, f"K={k}")
# 
# def gen_chemistry_item(lesson_num, is_desc):
#     kind = random.choice(["atom","molar","ph","moles"])
#     if kind == "atom":
#         z = random.randint(6,20); n = random.randint(z,z+4); a = z+n
#         txt = f"اگر عدد اتمی عنصری {z} و عدد جرمی آن {a} باشد، تعداد نوترون‌ها چند است؟"
#         if is_desc: return make_desc_item(lesson_num, "ساده", txt, f"{n}", ["نوترون", str(n)], f"N={n}", n)
#         opts, corr = make_num_options(n, False, [1,-1,2,-2,3])
#         return make_mcq_item(lesson_num, "ساده", txt, opts, corr, f"نوترون={n}")
#     elif kind == "molar":
#         name, mm = random.choice([["H₂O",18],["CO₂",44],["CH₄",16],["NH₃",17],["O₂",32],["NaOH",40],["H₂SO₄",98]])
#         txt = f"جرم مولی ترکیب {name} تقریباً چند گرم بر مول است؟"
#         if is_desc: return make_desc_item(lesson_num, "متوسط", txt, f"{mm}", ["مول", str(mm)], f"M={mm}", mm)
#         opts, corr = make_num_options(mm, False, [2,-2,4,-4,6], "g/mol")
#         return make_mcq_item(lesson_num, "متوسط", txt, opts, corr, f"M={mm}")
#     elif kind == "moles":
#         name, mm = random.choice([["H₂O",18],["CO₂",44],["CH₄",16],["O₂",32],["NaOH",40]])
#         n = random.randint(2,5); mass = n*mm
#         txt = f"در {mass} گرم از ماده {name} (جرم مولی {mm} g/mol)، چند مول وجود دارد؟"
#         if is_desc: return make_desc_item(lesson_num, "سخت", txt, f"{n} مول", ["مول", str(n)], f"n={n}", n)
#         opts, corr = make_num_options(n, False, [1,-1,2,3], "مول")
#         return make_mcq_item(lesson_num, "سخت", txt, opts, corr, f"n={n}")
#     else:
#         ph = random.choice([2,3,5,7,9,11,13])
#         ans = "اسیدی" if ph < 7 else ("خنثی" if ph == 7 else "بازی (قلیایی)")
#         if is_desc: return make_desc_item(lesson_num, "ساده", "مقیاس pH را برای محلول‌های اسیدی، خنثی و بازی توضیح دهید.", "کمتر از 7 اسیدی، برابر 7 خنثی و بیشتر از 7 بازی است.", ["7","اسیدی","خنثی","بازی"], "مقیاس pH", "")
#         return make_mcq_item(lesson_num, "ساده", f"محلولی با pH برابر {ph} چه خاصیتی دارد؟", ["اسیدی","خنثی","بازی (قلیایی)","غیرقطبی"], ans, "بررسی pH")
# 
# SUBJECT_BANKS = {
#     "science_elem": {
#         "mcq": [
#             ["ساده","کدام بخش گیاه آب و املاح را از خاک جذب می‌کند؟",["ریشه","ساقه","برگ","گل"],"ریشه","ریشه آب و مواد معدنی را جذب می‌کند."],
#             ["ساده","گیاهان در فتوسنتز کدام گاز را آزاد می‌کنند؟",["اکسیژن","کربن دی‌اکسید","نیتروژن","هیدروژن"],"اکسیژن","در فتوسنتز اکسیژن آزاد می‌شود."],
#             ["ساده","تبدیل آب مایع به بخار آب چه نام دارد؟",["تبخیر","میعان","ذوب","انجماد"],"تبخیر","تبخیر تبدیل مایع به گاز است."],
#             ["متوسط","کدام منبع انرژی تجدیدپذیر است؟",["انرژی خورشید و باد","نفت خام","زغال‌سنگ","گاز طبیعی"],"انرژی خورشید و باد","منابع تمام‌نشدنی تجدیدپذیرند."],
#             ["متوسط","چرب کردن سطوح تماس چه اثری بر اصطکاک دارد؟",["کاهش می‌یابد","افزایش می‌یابد","ثابت می‌ماند","دو برابر می‌شود"],"کاهش می‌یابد","اصطکاک کم می‌شود."],
#             ["متوسط","نزدیک‌ترین سیاره به خورشید کدام است؟",["عطارد","زهره","زمین","مریخ"],"عطارد","عطارد نزدیک‌ترین سیاره است."],
#             ["سخت","کدام مخلوط زیر همگن (محلول) است؟",["آب و نمک","آب و روغن","خاک و آب","ماسه و براده آهن"],"آب و نمک","محلول یکنواخت است."]
#         ],
#         "desc": [
#             ["متوسط","چرخه آب در طبیعت را به طور خلاصه توضیح دهید.","آب تبخیر شده، با میعان ابر می‌شود و به صورت بارش برمی‌گردد.",["تبخیر","ابر","بارش"],"چرخه آب"],
#             ["ساده","سه حالت اصلی ماده را نام ببرید.","جامد، مایع و گاز.",["جامد","مایع","گاز"],"حالت‌های ماده"]
#         ]
#     },
#     "science_mid": {
#         "mcq": [
#             ["ساده","واحد اصلی ساختمان و عمل در جانداران چیست؟",["سلول (یاخته)","بافت","اندام","مولکول آب"],"سلول (یاخته)","سلول واحد حیات است."],
#             ["متوسط","کدام اندامک مسئول تولید انرژی در یاخته است؟",["میتوکندری","ریبوزوم","واکوئل","دیواره سلولی"],"میتوکندری","نیروگاه سلول"],
#             ["متوسط","کدام دسته رسانای خوب گرما و الکتریسیته هستند؟",["فلزات","نافلزات","گازهای نجیب","شیشه‌ها"],"فلزات","رسانای عالی"],
#             ["ساده","اندازه‌گیری جرم جسم با کدام وسیله است؟",["ترازو","دماسنج","استوانه مدرج","نیروسنج"],"ترازو","ترازو جرم را می‌سنجد."],
#             ["سخت","واحد اندازه‌گیری نیرو در دستگاه SI چیست؟",["نیوتن","ژول","وات","پاسکال"],"نیوتن","واحد نیرو نیوتن است."],
#             ["متوسط","کدام رگ‌ها خون را از قلب خارج می‌کنند؟",["سرخرگ‌ها","سیاهرگ‌ها","موی‌رگ‌ها","کیسه‌های هوایی"],"سرخرگ‌ها","گردش خون"],
#             ["ساده","کدام تغییر زیر شیمیایی است؟",["سوختن چوب","ذوب یخ","خرد شدن شیشه","انحلال شکر"],"سوختن چوب","ماده جدید تولید می‌شود."]
#         ],
#         "desc": [
#             ["متوسط","تفاوت جرم و وزن جسم را بنویسید.","جرم مقدار ماده (ترازو/کیلوگرم) و وزن نیروی گرانش (نیروسنج/نیوتن) است.",["جرم","وزن","ترازو","نیوتن"],"جرم و وزن"],
#             ["ساده","تفاوت تغییر فیزیکی و شیمیایی چیست؟","در تغییر شیمیایی ماده جدید ساخته می‌شود اما در فیزیکی نه.",["فیزیکی","شیمیایی","جدید"],"انواع تغییر"]
#         ]
#     },
#     "biology": {
#         "mcq": [
#             ["ساده","مولکول حامل اطلاعات وراثتی چیست؟",["DNA","گلوکز","نشاسته","لیپید"],"DNA","اطلاعات ژنتیکی"],
#             ["متوسط","آنزیم‌ها بیشتر از چه نوع مولکولی هستند؟",["پروتئین‌ها","کربوهیدرات‌ها","اسیدهای چرب","ویتامین‌ها"],"پروتئین‌ها","ساختار پروتئینی"],
#             ["متوسط","کدام رگ خون تیره را از بطن راست به شش‌ها می‌برد؟",["سرخرگ ششی","سیاهرگ ششی","آئورت","بزرگ‌سیاهرگ زبرین"],"سرخرگ ششی","سرخرگ ششی"],
#             ["سخت","واحد سازنده و عمل در کلیه‌ها چیست؟",["نفرون (گردیزه)","نورون","آلوئول","سارکومر"],"نفرون (گردیزه)","تصفیه خون"],
#             ["متوسط","کدام غده انسولین ترشح می‌کند؟",["لوزالمعده (پانکراس)","تیروئید","هیپوفیز","فوق‌کلیه"],"لوزالمعده (پانکراس)","تنظیم قند خون"],
#             ["متوسط","کدام بخش مغز مسئول حفظ تعادل بدن است؟",["مخچه","قشر مخ","هیپوتالاموس","نخاع"],"مخچه","تعادل بدن"]
#         ],
#         "desc": [
#             ["متوسط","هم‌ایستایی (هومئوستازی) را تعریف کنید.","پایدار نگه داشتن وضعیت درونی بدن مثل دما و قند خون.",["پایدار","درونی","دما"],"هم‌ایستایی"],
#             ["سخت","تفاوت میتوز و میوز را بیان کنید.","میتوز برای رشد و میوز برای تولید گامت با نصف کروموزوم.",["میتوز","میوز","نصف"],"تقسیم سلول"]
#         ]
#     },
#     "persian": {
#         "mcq": [
#             ["ساده","شاعر حماسه بزرگ «شاهنامه» کیست؟",["فردوسی","سعدی","حافظ","نظامی"],"فردوسی","حکیم فردوسی"],
#             ["ساده","در جمله «علی کتاب را خواند»، نقش «کتاب» چیست؟",["مفعول","نهاد","فعل","متمم"],"مفعول","نشانه را"],
#             ["متوسط","«گلستان» و «بوستان» اثر کدام شاعر است؟",["سعدی","مولانا","عطار","خیام"],"سعدی","سعدی شیرازی"],
#             ["متوسط","در عبارت «سروِ قدّ تو»، کدام آرایه به کار رفته؟",["تشبیه","جناس","تضاد","واج‌آرایی"],"تشبیه","تشبیه بلیغ"],
#             ["متوسط","املای صحیح کدام است؟",["سپاسگزاری","سپاسگذاری","سپاس‌غزاری","سپاسگضاری"],"سپاسگزاری","گزاردن با ز"],
#             ["سخت","نسبت دادن صفات انسانی به اشیا چه نام دارد؟",["تشخیص (جان‌بخشی)","تلمیح","تضاد","اغراق"],"تشخیص (جان‌بخشی)","آرایه تشخیص"]
#         ],
#         "desc": [
#             ["متوسط","تفاوت تشبیه و تشخیص را با مثال بنویسید.","تشبیه مانند کردن و تشخیص دادن صفت انسانی به اشیا است.",["تشبیه","تشخیص","انسان"],"آرایه ادبی"],
#             ["ساده","ارکان جمله «مریم نقاشی زیبایی کشید» را مشخص کنید.","نهاد: مریم، مفعول: نقاشی زیبایی، فعل: کشید.",["مریم","نقاشی","کشید"],"دستور زبان"]
#         ]
#     },
#     "english": {
#         "mcq": [
#             ["ساده","She ___ to school every day.",["goes","go","going","went to"],"goes","Present simple"],
#             ["ساده","معنی کلمه «library» چیست؟",["کتابخانه","بیمارستان","فرودگاه","آشپزخانه"],"کتابخانه","Vocab"],
#             ["متوسط","Yesterday, Ali ___ football.",["played","plays","playing","is play"],"played","Past simple"],
#             ["متوسط","This is ___ book. I bought it.",["my","me","I","mine book"],"my","Possessive"],
#             ["سخت","The letter ___ yesterday.",["was written","wrote","is write","has write"],"was written","Passive"],
#             ["سخت","The teacher ___ helped me is kind.",["who","which","where","when"],"who","Relative pronoun"]
#         ],
#         "desc": [
#             ["ساده","یک جمله انگلیسی با زمان حال استمراری بسازید.","I am studying English now.",["am","is","are","ing"],"حال استمراری"],
#             ["متوسط","تفاوت کاربرد who و which را توضیح دهید.","who برای انسان و which برای اشیا و حیوانات.",["who","which","انسان"],"ضمایر موصولی"]
#         ]
#     },
#     "arabic": {
#         "mcq": [
#             ["ساده","معنی «المدرسة» چیست؟",["مدرسه","کتابخانه","خیابان","آسمان"],"مدرسه","جمع: مدارس"],
#             ["ساده","کدام ضمیر به معنای «آن‌ها (جمع مذکر)» است؟",["هُم","هُنَّ","نَحنُ","أنتَ"],"هُم","ضمیر غایب"],
#             ["متوسط","نوع فعل «یَکتُبُ» چیست؟",["مضارع","ماضی","امر","نهی"],"مضارع","حرف مضارعه ی"],
#             ["متوسط","اسم اشاره نزدیک مؤنث مفرد کدام است؟",["هٰذِهِ","هٰذا","هٰؤُلاءِ","ذٰلِکَ"],"هٰذِهِ","اسم اشاره"],
#             ["سخت","معنی «لِماذا» کدام است؟",["چرا","کجا","چگونه","چه وقت"],"چرا","ادات استفهام"],
#             ["متوسط","جمع مکسر «کِتاب» کدام است؟",["کُتُب","کِتابونَ","کِتابات","مَکتَب"],"کُتُب","جمع مکسر"]
#         ],
#         "desc": [
#             ["ساده","تفاوت فعل ماضی و مضارع عربی را بنویسید.","ماضی گذشته (ذَهَبَ) و مضارع حال/آینده (یَذهَبُ).",["ماضی","مضارع","گذشته"],"افعال"],
#             ["متوسط","معنی أین، متی، کیف و کم را بنویسید.","أین کجا، متی چه وقت، کیف چگونه، کم چند.",["کجا","چگونه","چند"],"استفهام"]
#         ]
#     },
#     "social": {
#         "mcq": [
#             ["ساده","طولانی‌ترین رشته‌کوه ایران کدام است؟",["زاگرس","البرز","سهند","سبلان"],"زاگرس","جغرافیای ایران"],
#             ["ساده","بزرگ‌ترین دریاچه جهان در شمال ایران چیست؟",["دریای خزر","خلیج فارس","دریاچه ارومیه","دریای عمان"],"دریای خزر","خزر"],
#             ["متوسط","پایتخت هخامنشیان در استان فارس کدام است؟",["تخت جمشید (پارسه)","تبریز","اصفهان","شیراز"],"تخت جمشید (پارسه)","تاریخ باستان"],
#             ["متوسط","علت اصلی پیدایش فصول مختلف چیست؟",["گردش انتقالی زمین و کج بودن محور آن","فاصله ماه","جزر و مد","بادها"],"گردش انتقالی زمین و کج بودن محور آن","چهارفصل"],
#             ["ساده","کدام شهر به «نصف جهان» مشهور است؟",["اصفهان","همدان","مشهد","کرمان"],"اصفهان","صفویه"],
#             ["سخت","منشور حقوق بشر باستان منسوب به کدام پادشاه است؟",["کوروش هخامنشی","داریوش سوم","انوشیروان","شاه عباس"],"کوروش هخامنشی","استوانه کوروش"]
#         ],
#         "desc": [
#             ["متوسط","تأثیر البرز و زاگرس بر آب‌وهوای ایران چیست؟","جلوی ابرهای باران‌زا را می‌گیرند؛ دامنه‌های بیرونی پرباران و مرکز خشک است.",["البرز","زاگرس","باران"],"اقلیم ایران"],
#             ["ساده","سه نوع آب‌وهوای اصلی ایران را بنویسید.","معتدل و مرطوب شمال، خشک و نیمه‌خشک مرکز، گرم و مرطوب جنوب.",["شمال","خشک","گرم"],"اقلیم"]
#         ]
#     },
#     "religion": {
#         "mcq": [
#             ["ساده","نماز ظهر و عصر هر کدام چند رکعت است؟",["۴ رکعت","۲ رکعت","۳ رکعت","۵ رکعت"],"۴ رکعت","احکام"],
#             ["ساده","نخستین اصل از اصول دین چیست؟",["توحید","عدل","نبوت","معاد"],"توحید","یگانگی خداوند"],
#             ["متوسط","کتاب آسمانی مسلمانان چیست؟",["قرآن کریم","انجیل","تورات","زبور"],"قرآن کریم","وحی"],
#             ["متوسط","صفت حفظ مال و راز دیگران چه نام دارد؟",["امانتداری","اسراف","عجله","تکبر"],"امانتداری","اخلاق"],
#             ["ساده","مهم‌ترین عبادت در ماه رمضان چیست؟",["روزه‌داری","حج","سفر","قربانی"],"روزه‌داری","تقوا"],
#             ["متوسط","معنی «الرحمن» چیست؟",["بخشاینده (رحمت عام)","نیرومند","منزه","دانا"],"بخشاینده (رحمت عام)","تفسیر"]
#         ],
#         "desc": [
#             ["ساده","چرا امانتداری باعث افزایش اعتماد می‌شود؟","همکاری را آسان‌تر و روابط اجتماعی را سالم‌تر می‌کند.",["اعتماد","همکاری"],"اخلاق"],
#             ["متوسط","پنج اصل دین اسلام را نام ببرید.","توحید، عدل، نبوت، امامت و معاد.",["توحید","عدل","نبوت","امامت","معاد"],"اصول دین"]
#         ]
#     },
#     "humanities": {
#         "mcq": [
#             ["متوسط","استدلال نادرستی که ظاهراً درست می‌نماید چیست؟",["مغالطه","قیاس","حد تام","استقرا"],"مغالطه","منطق"],
#             ["متوسط","افزایش پیوسته سطح عمومی قیمت‌ها چه نام دارد؟",["تورم","رکود","بیکاری","تولید"],"تورم","اقتصاد"],
#             ["متوسط","بخش کوتاه‌مدت نگهداری اطلاعات چیست؟",["حافظه کوتاه‌مدت","حافظه بلندمدت","انگیزش","ادراک"],"حافظه کوتاه‌مدت","روان‌شناسی"],
#             ["ساده","قواعد رفتار درست افراد در جامعه چیست؟",["هنجارها","اقلیم","ابزار","ارزها"],"هنجارها","جامعه‌شناسی"],
#             ["سخت","شاخه بحث درباره وجود در فلسفه چیست؟",["هستی‌شناسی","اخلاق","هنر","زبان‌شناسی"],"هستی‌شناسی","فلسفه"],
#             ["ساده","ارزش بهترین گزینه از دست رفته چیست؟",["هزینه فرصت","سود خالص","مالیات","دستمزد"],"هزینه فرصت","اقتصاد"]
#         ],
#         "desc": [
#             ["متوسط","تفاوت حافظه کوتاه‌مدت و بلندمدت چیست؟","کوتاه‌مدت محدود است اما بلندمدت با تکرار ذخیره طولانی دارد.",["کوتاه","بلند","تکرار"],"حافظه"],
#             ["متوسط","هزینه فرصت را تعریف کنید.","ارزش بهترین انتخابی که از آن صرف‌نظر کرده‌ایم.",["انتخاب","از دست رفته","فرصت"],"اقتصاد"]
#         ]
#     },
#     "general": {
#         "mcq": [
#             ["ساده","نخستین گام در حل مسئله چیست؟",["شناخت و تعریف دقیق مسئله","نتیجه‌گیری سریع","رها کردن موضوع","تکرار اشتباه"],"شناخت و تعریف دقیق مسئله","حل مسئله"],
#             ["متوسط","برای امنیت حساب کاربری چه کنیم؟",["رمز قوی و یکتا","نوشتن رمز در صفحه عمومی","تاریخ تولد","اشتراک رمز"],"رمز قوی و یکتا","امنیت دیجیتال"],
#             ["ساده","مؤثرترین عادت برای سلامت نوجوان چیست؟",["خواب منظم، ورزش و تغذیه سالم","بی‌خوابی","فست‌فود مداوم","کم‌تحرکی"],"خواب منظم، ورزش و تغذیه سالم","سلامت"],
#             ["متوسط","قبل از بازنشر خبر در فضای مجازی چه کنیم؟",["بررسی منبع معتبر","بازنشر فوری","باور بدون تحقیق","ارسال گروهی"],"بررسی منبع معتبر","سواد رسانه‌ای"],
#             ["ساده","در الگوریتم ترتیب دستورات چه اثری دارد؟",["تعیین‌کننده خروجی است","بی‌اهمیت است","فقط رنگ را عوض می‌کند","اثر ندارد"],"تعیین‌کننده خروجی است","برنامه‌نویسی"],
#             ["متوسط","هدف «پدافند غیرعامل» چیست؟",["کاهش آسیب‌پذیری بدون جنگ‌افزار","حمله نظامی","مصرف بیشتر انرژی","ایجاد ترافیک"],"کاهش آسیب‌پذیری بدون جنگ‌افزار","دفاعی"]
#         ],
#         "desc": [
#             ["ساده","سه ویژگی منبع معتبر در اینترنت چیست؟","نویسنده مشخص، به‌روز بودن و ارجاع به منابع علمی.",["نویسنده","معتبر","منبع"],"تحقیق"],
#             ["متوسط","چگونه برنامه درسی مؤثر بسازیم؟","اولویت‌بندی، تقسیم کار، استراحت کوتاه و خواب منظم.",["اولویت","استراحت","برنامه"],"برنامه‌ریزی"]
#         ]
#     }
# }
# 
# def pick_unique_from_bank(bank_items, lesson_num, is_desc, used_texts):
#     pool = list(bank_items)
#     random.shuffle(pool)
#     chosen = None
#     for item in pool:
#         if item[1] not in used_texts:
#             chosen = item
#             break
#     if chosen is None:
#         base = random.choice(bank_items)
#         q_text = f"(مرور درس {lesson_num}) " + base[1]
#         return make_desc_item(lesson_num, base[0], q_text, base[2], base[3], base[4], "") if is_desc else make_mcq_item(lesson_num, base[0], q_text, base[2], base[3], base[4])
#     used_texts.append(chosen[1])
#     return make_desc_item(lesson_num, chosen[0], chosen[1], chosen[2], chosen[3], chosen[4], "") if is_desc else make_mcq_item(lesson_num, chosen[0], chosen[1], chosen[2], chosen[3], chosen[4])
# 
# def build_offline_exam_questions(grade_name, major_name, book_name, target_lesson, custom_questions):
#     all_items = []
#     used_texts = []
#     is_math = any(k in book_name for k in ["ریاضی","حسابان","هندسه","آمار","گسسته"])
#     is_phys = "فیزیک" in book_name
#     is_chem = "شیمی" in book_name
#     is_bio = "زیست" in book_name
#     is_sci = "علوم تجربی" in book_name
#     is_persian = any(k in book_name for k in ["فارسی","نگارش","فنون"])
#     is_eng = "زبان انگلیسی" in book_name
#     is_arab = "عربی" in book_name
#     is_soc = any(k in book_name for k in ["مطالعات","تاریخ","جغرافیا","هویت"])
#     is_rel = any(k in book_name for k in ["قرآن","هدیه","پیام","دین"])
#     is_hum = any(k in book_name for k in ["منطق","فلسفه","روان‌شناسی","جامعه‌شناسی","اقتصاد"])
# 
#     for lesson_i in range(1, int(target_lesson) + 1):
#         # اولویت اول: سوالات اختصاصی اضافه‌شده توسط مدیر در پنل مخفی
#         c_mcq = []
#         c_desc = []
#         for cq in custom_questions:
#             if cq.get("grade") == grade_name and cq.get("book") == book_name and int(cq.get("lesson", 1)) == lesson_i:
#                 m_ok = (grade_name not in HIGH_SCHOOL_GRADES) or (cq.get("major", "") == "" or cq.get("major", "") == major_name)
#                 if m_ok:
#                     if cq.get("type") == "تستی":
#                         c_mcq.append(cq)
#                     else:
#                         c_desc.append(cq)
# 
#         added_mcq = 0
#         for cq in c_mcq[:5]:
#             all_items.append(make_mcq_item(lesson_i, cq.get("level","متوسط"), "✨ " + cq["text"], cq["options"], cq["correct"], cq.get("explain","")))
#             used_texts.append(cq["text"])
#             added_mcq += 1
# 
#         # تکمیل تا ۵ سوال تستی
#         for _ in range(5 - added_mcq):
#             created = None
#             for _t in range(20):
#                 if is_math:
#                     if grade_name in ["پایه اول","پایه دوم","پایه سوم"]: cand = gen_math_elementary_low(lesson_i, grade_name, False)
#                     elif grade_name in ["پایه چهارم","پایه پنجم","پایه ششم"]: cand = gen_math_elementary_high(lesson_i, False)
#                     elif grade_name in ["پایه هفتم","پایه هشتم","پایه نهم"]: cand = gen_math_middle(lesson_i, False)
#                     else: cand = gen_math_high(lesson_i, False)
#                 elif is_phys: cand = gen_physics_item(lesson_i, False)
#                 elif is_chem: cand = gen_chemistry_item(lesson_i, False)
#                 else:
#                     bkey = "biology" if is_bio else (("science_mid" if grade_name in ["پایه هفتم","پایه هشتم","پایه نهم"] else "science_elem") if is_sci else ("persian" if is_persian else ("english" if is_eng else ("arabic" if is_arab else ("social" if is_soc else ("religion" if is_rel else ("humanities" if is_hum else "general")))))))
#                     created = pick_unique_from_bank(SUBJECT_BANKS[bkey]["mcq"], lesson_i, False, used_texts)
#                     break
#                 if cand[3] not in used_texts:
#                     used_texts.append(cand[3]); created = cand; break
#                 created = cand
#             all_items.append(created)
# 
#         added_desc = 0
#         for cq in c_desc[:2]:
#             all_items.append(make_desc_item(lesson_i, cq.get("level","متوسط"), "✨ " + cq["text"], cq["correct"], cq.get("keywords",[]), cq.get("explain",""), cq.get("num_ans","")))
#             used_texts.append(cq["text"])
#             added_desc += 1
# 
#         # تکمیل تا ۲ سوال تشریحی
#         for _ in range(2 - added_desc):
#             created = None
#             for _t in range(20):
#                 if is_math:
#                     if grade_name in ["پایه اول","پایه دوم","پایه سوم"]: cand = gen_math_elementary_low(lesson_i, grade_name, True)
#                     elif grade_name in ["پایه چهارم","پایه پنجم","پایه ششم"]: cand = gen_math_elementary_high(lesson_i, True)
#                     elif grade_name in ["پایه هفتم","پایه هشتم","پایه نهم"]: cand = gen_math_middle(lesson_i, True)
#                     else: cand = gen_math_high(lesson_i, True)
#                 elif is_phys: cand = gen_physics_item(lesson_i, True)
#                 elif is_chem: cand = gen_chemistry_item(lesson_i, True)
#                 else:
#                     bkey = "biology" if is_bio else (("science_mid" if grade_name in ["پایه هفتم","پایه هشتم","پایه نهم"] else "science_elem") if is_sci else ("persian" if is_persian else ("english" if is_eng else ("arabic" if is_arab else ("social" if is_soc else ("religion" if is_rel else ("humanities" if is_hum else "general")))))))
#                     created = pick_unique_from_bank(SUBJECT_BANKS[bkey]["desc"], lesson_i, True, used_texts)
#                     break
#                 if cand[3] not in used_texts:
#                     used_texts.append(cand[3]); created = cand; break
#                 created = cand
#             all_items.append(created)
# 
#     return all_items
# 
# def load_exam_into_state(grade_name, major_name, book_name, target_lesson):
#     data = load_data()
#     st.session_state.q_lessons.clear(); st.session_state.q_types.clear()
#     st.session_state.q_levels.clear(); st.session_state.q_texts.clear()
#     st.session_state.q_options.clear(); st.session_state.q_correct.clear()
#     st.session_state.q_explain.clear(); st.session_state.q_keywords.clear()
#     st.session_state.q_num_ans.clear()
# 
#     for old_key in list(st.session_state.keys()):
#         if old_key.startswith("ans_") or old_key.startswith("bm_") or old_key.startswith("cheat_input_"):
#             del st.session_state[old_key]
# 
#     generated = build_offline_exam_questions(grade_name, major_name, book_name, int(target_lesson), data["custom_questions"])
#     for item in generated:
#         st.session_state.q_types.append(item[0])
#         st.session_state.q_lessons.append(item[1])
#         st.session_state.q_levels.append(item[2])
#         st.session_state.q_texts.append(item[3])
#         st.session_state.q_options.append(item[4])
#         st.session_state.q_correct.append(item[5])
#         st.session_state.q_explain.append(item[6])
#         st.session_state.q_keywords.append(item[7])
#         st.session_state.q_num_ans.append(item[8])
# 
#     st.session_state.selected_grade = grade_name
#     st.session_state.selected_major = major_name
#     st.session_state.selected_book = book_name
#     st.session_state.target_lesson = int(target_lesson)
#     st.session_state.exam_start_time = time.time()
#     st.session_state.exam_duration_sec = len(st.session_state.q_texts) * 120
#     st.session_state.exam_saved_flag = False
#     st.session_state.last_cert_serial = f"AZM-{random.randint(10000,99999)}"
#     st.session_state.last_tab_switches = 0
#     st.session_state.setup_done = True
#     st.session_state.step = 3
# 
# # ==============================================================================
# # بخش ۷: انیمیشن شخصیت‌های کارنامه
# # ==============================================================================
# 
# def show_result_character_animation(score_20):
#     if score_20 >= 17:
#         st.balloons()
#         st.markdown("""
#         <div class="hero-stage" style="background:linear-gradient(135deg,#09203f,#1b4f72); border:3px solid #00ffea; box-shadow:0 0 24px #00ffea;">
#             <div class="hero-svg">
#                 <svg width="160" height="160" viewBox="0 0 200 200">
#                     <circle cx="100" cy="100" r="88" fill="#00ffea22" stroke="#00ffea" stroke-width="4" stroke-dasharray="10 6"/>
#                     <path d="M55,55 Q100,20 145,55 L150,125 Q100,175 50,125 Z" fill="#d50000" stroke="#ffd600" stroke-width="4"/>
#                     <path d="M68,62 L132,62 L136,118 Q100,155 64,118 Z" fill="#ffd600"/>
#                     <rect x="72" y="84" width="22" height="9" rx="4" fill="#00ffff"/>
#                     <rect x="106" y="84" width="22" height="9" rx="4" fill="#00ffff"/>
#                     <circle cx="100" cy="145" r="11" fill="#00ffff" stroke="#ffffff" stroke-width="3"/>
#                 </svg>
#             </div><br>
#             <div class="speech-bubble" style="color:#00ffea; border-color:#00ffea;">🏆 عالی بودی قهرمان! واقعاً فوق‌العاده درخشیدی! ⚡</div>
#         </div>
#         """, unsafe_allow_html=True)
#     elif score_20 >= 12:
#         st.markdown("""
#         <div class="hero-stage" style="background:linear-gradient(135deg,#0a1f44,#004e92); border:3px solid #29b6f6; box-shadow:0 0 24px #29b6f6;">
#             <div class="hero-svg">
#                 <svg width="160" height="160" viewBox="0 0 200 200">
#                     <circle cx="100" cy="100" r="85" fill="none" stroke="#ffd600" stroke-width="5"/>
#                     <path d="M40,95 L22,70 L55,65 L35,40 L75,48 Q110,25 145,55 Q165,90 148,132 Q105,162 60,138 Z" fill="#007bff" stroke="#00e5ff" stroke-width="4"/>
#                     <ellipse cx="105" cy="118" rx="32" ry="20" fill="#ffe0b2"/>
#                     <ellipse cx="92" cy="86" rx="13" ry="18" fill="#ffffff"/>
#                     <ellipse cx="118" cy="86" rx="13" ry="18" fill="#ffffff"/>
#                     <circle cx="95" cy="88" r="6" fill="#00c853"/>
#                     <circle cx="115" cy="88" r="6" fill="#00c853"/>
#                     <path d="M90,122 Q108,134 126,120" fill="none" stroke="#3e2723" stroke-width="4" stroke-linecap="round"/>
#                 </svg>
#             </div><br>
#             <div class="speech-bubble" style="color:#ffd600; border-color:#ffd600;">🚀 خوب بودی! خیلی نزدیکی به رتبه عالی، ادامه بده! ⭐</div>
#         </div>
#         """, unsafe_allow_html=True)
#     else:
#         st.markdown("""
#         <div class="hero-stage" style="background:linear-gradient(135deg,#24000d,#4a0019); border:3px solid #ff1744; box-shadow:0 0 24px #ff1744;">
#             <div class="villain-svg">
#                 <svg width="160" height="160" viewBox="0 0 200 200">
#                     <circle cx="100" cy="100" r="86" fill="#ff174422" stroke="#ff1744" stroke-width="4"/>
#                     <path d="M50,70 Q100,15 150,70 L165,145 Q100,168 35,145 Z" fill="#1a1a24" stroke="#ff1744" stroke-width="4"/>
#                     <polygon points="65,82 95,94 68,98" fill="#ff1744"/>
#                     <polygon points="135,82 105,94 132,98" fill="#ff1744"/>
#                     <polygon points="75,112 125,112 115,142 85,142" fill="#2d2d3a" stroke="#ff5252" stroke-width="2"/>
#                     <line x1="88" y1="118" x2="88" y2="136" stroke="#ff5252" stroke-width="3"/>
#                     <line x1="100" y1="118" x2="100" y2="136" stroke="#ff5252" stroke-width="3"/>
#                     <line x1="112" y1="118" x2="112" y2="136" stroke="#ff5252" stroke-width="3"/>
#                 </svg>
#             </div><br>
#             <div class="speech-bubble" style="color:#ff5252; border-color:#ff1744;">😈 بد بودی! هاهاها... برگرد درس بخون و دفعه بعد شکستَم بده! 🔥</div>
#         </div>
#         """, unsafe_allow_html=True)
# 
# # ==============================================================================
# # بخش ۸: پنل تنظیمات کاربر (بعد از ورود کامل و انتخاب پایه/کتاب/درس)
# # ==============================================================================
# 
# def render_user_settings_panel():
#     btn_label = "✖️ بستن تنظیمات" if st.session_state.show_settings else f"⚙️ تنظیمات، آواتار، مدال‌ها، ساعت واقعی، مرور نشانه‌دار و تغییر کتاب ({active_avatar})"
#     if st.button(btn_label, use_container_width=True, key="toggle_settings_btn"):
#         st.session_state.show_settings = not st.session_state.show_settings
#         st.rerun()
# 
#     if not st.session_state.show_settings:
#         return
# 
#     data = load_data()
#     cur_prefs = get_user_prefs(data, st.session_state.current_user)
#     user_exams = [r for r in data["exam_history"] if r.get("username") == st.session_state.current_user]
# 
#     st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#     st.subheader(f"⚙️ تنظیمات و پروفایل — {cur_prefs['avatar']} {st.session_state.current_fullname}")
# 
#     render_live_clock(NEON_THEMES[int(cur_prefs["fixed_theme_index"]) % len(NEON_THEMES)][1])
# 
#     st_t1, st_t2, st_t3, st_t4, st_t5 = st.tabs([
#         "🎨 فونت، رنگ، آواتار و صدا",
#         "📚 تغییر پایه، کتاب و درس",
#         "🔐 نام کاربری و رمز عبور",
#         "🏅 مدال‌ها و برترین‌ها",
#         "⭐ مرور سوالات نشانه‌دار"
#     ])
# 
#     with st_t1:
#         font_names = [f[0] for f in FONT_OPTIONS]
#         c_f_idx = font_names.index(cur_prefs["font_name"]) if cur_prefs["font_name"] in font_names else 0
#         sel_font = st.selectbox("فونت نوشته‌های سایت:", font_names, index=c_f_idx, key="pref_font")
# 
#         av_cur = cur_prefs["avatar"] if cur_prefs["avatar"] in AVATAR_OPTIONS else AVATAR_OPTIONS[0]
#         sel_avatar = st.selectbox("آواتار پروفایل (دانش‌آموزی / گیمینگ نئونی):", AVATAR_OPTIONS, index=AVATAR_OPTIONS.index(av_cur), key="pref_av")
# 
#         sc1, sc2 = st.columns(2)
#         with sc1:
#             sel_fsize = st.slider("اندازه متن کل سایت (پیکسل):", 14, 22, int(cur_prefs["font_size"]), key="pref_fsize")
#             sel_tcolor = st.color_picker("رنگ دلخواه متن‌ها:", value=cur_prefs["text_color"], key="pref_tcol")
#             sel_glow = st.select_slider("شدت نورپردازی نئونی:", options=["ملایم","متوسط","قوی"], value=cur_prefs["glow_level"], key="pref_glow")
#         with sc2:
#             sel_osize = st.slider("اندازه متن گزینه‌های سوالات:", 17, 28, int(cur_prefs["option_size"]), key="pref_osize")
#             sel_radius = st.slider("گردی گوشه کارت‌ها (پیکسل):", 6, 28, int(cur_prefs["card_radius"]), key="pref_radius")
#             sel_auto = st.toggle("تعویض خودکار رنگ‌های نئونی هر ۴ ثانیه", value=bool(cur_prefs["auto_neon"]), key="pref_auto")
#             sel_sound = st.toggle("پخش افکت صوتی (انتخاب گزینه و نتیجه)", value=bool(cur_prefs["sound_on"]), key="pref_sound")
# 
#         theme_names = [t[0] for t in NEON_THEMES]
#         sel_theme_name = st.selectbox("رنگ نئونی ثابت (وقتی تعویض خودکار خاموش است):", theme_names, index=int(cur_prefs["fixed_theme_index"]) % len(NEON_THEMES), key="pref_theme")
# 
#         if st.button("💾 ذخیره و اعمال تنظیمات", key="save_visual_prefs"):
#             new_p = {
#                 "font_name": sel_font, "font_size": int(sel_fsize), "option_size": int(sel_osize),
#                 "text_color": sel_tcolor, "auto_neon": bool(sel_auto),
#                 "fixed_theme_index": theme_names.index(sel_theme_name),
#                 "glow_level": sel_glow, "card_radius": int(sel_radius),
#                 "avatar": sel_avatar, "sound_on": bool(sel_sound)
#             }
#             d2 = load_data()
#             d2["user_prefs"][st.session_state.current_user] = new_p
#             save_data(d2)
#             st.session_state.active_prefs = new_p
#             st.success("✅ تنظیمات با موفقیت ذخیره شد!")
#             st.rerun()
# 
#     with st_t2:
#         st.info(f"فعلی: **{st.session_state.selected_grade}** | کتاب **{st.session_state.selected_book}** | درس ۱ تا **{st.session_state.target_lesson}**")
#         g_idx = ALL_GRADES.index(st.session_state.selected_grade) if st.session_state.selected_grade in ALL_GRADES else 0
#         new_grade = st.selectbox("پایه تحصیلی جدید:", ALL_GRADES, index=g_idx, key="set_grade")
#         new_major = ""
#         if new_grade in HIGH_SCHOOL_GRADES:
#             m_idx = ALL_MAJORS.index(st.session_state.selected_major) if st.session_state.selected_major in ALL_MAJORS else 0
#             new_major = st.selectbox("رشته تحصیلی جدید:", ALL_MAJORS, index=m_idx, key="set_major")
#         new_books = get_books_list(new_grade, new_major)
#         b_idx = new_books.index(st.session_state.selected_book) if st.session_state.selected_book in new_books else 0
#         new_book = st.selectbox("کتاب جدید:", new_books, index=b_idx, key="set_book")
#         new_lesson = st.number_input("تا درس چندم؟", 1, 20, int(st.session_state.target_lesson), 1, key="set_lesson")
#         if st.button("🔄 تغییر کتاب/پایه/درس و شروع آزمون جدید", key="apply_exam_change"):
#             load_exam_into_state(new_grade, new_major, new_book, int(new_lesson))
#             st.session_state.show_settings = False
#             st.rerun()
# 
#     with st_t3:
#         ed_fullname = st.text_input("نام و نام خانوادگی واقعی:", value=st.session_state.current_fullname, key="ed_fn")
#         ed_username = st.text_input("نام کاربری جدید (پایان @azmon.ir):", value=st.session_state.current_user, key="ed_u")
#         ed_cur_pass = st.text_input("رمز عبور فعلی:", type="password", key="ed_cur_p")
#         ed_new_pass = st.text_input("رمز عبور جدید (اگر عوض نمی‌شود خالی بگذارید):", type="password", placeholder="amirh2", key="ed_new_p")
#         if st.button("✅ ذخیره تغییرات حساب", key="save_account_btn"):
#             d2 = load_data()
#             old_u = st.session_state.current_user
#             if old_u in d2["usernames"]:
#                 idx = d2["usernames"].index(old_u)
#                 if clean_hidden_chars(ed_cur_pass) != d2["passwords"][idx]:
#                     st.error("❌ رمز عبور فعلی اشتباه است!")
#                 elif len(ed_fullname.strip()) < 3:
#                     st.error("❌ نام واقعی باید حداقل ۳ حرف باشد.")
#                 else:
#                     ok_u, res_u = check_username_rules(ed_username)
#                     if not ok_u: st.error(res_u)
#                     elif res_u != old_u and res_u in d2["usernames"]: st.error("❌ این نام کاربری قبلاً انتخاب شده است.")
#                     else:
#                         final_pass = d2["passwords"][idx]; pass_ok = True
#                         if len(ed_new_pass) > 0:
#                             ok_p, res_p = check_password_rules(ed_new_pass)
#                             if not ok_p: st.error(res_p); pass_ok = False
#                             else: final_pass = res_p
#                         if pass_ok:
#                             new_fn = ed_fullname.strip()
#                             d2["usernames"][idx] = res_u
#                             d2["passwords"][idx] = final_pass
#                             d2["full_names"][idx] = new_fn
#                             if res_u != old_u:
#                                 if old_u in d2["user_prefs"]: d2["user_prefs"][res_u] = d2["user_prefs"].pop(old_u)
#                                 if old_u in d2["bookmarks"]: d2["bookmarks"][res_u] = d2["bookmarks"].pop(old_u)
#                                 for rec in d2["exam_history"]:
#                                     if rec.get("username") == old_u: rec["username"] = res_u
#                             for rec in d2["exam_history"]:
#                                 if rec.get("username") == res_u: rec["full_name"] = new_fn
#                             save_data(d2)
#                             st.session_state.current_user = res_u
#                             st.session_state.current_fullname = new_fn
#                             st.success("✅ حساب کاربری به‌روزرسانی شد!")
#                             st.rerun()
# 
#     with st_t4:
#         st.write("#### 🏅 مدال‌ها و دستاوردهای شما:")
#         st.markdown(render_badges_html(compute_user_badges(user_exams)), unsafe_allow_html=True)
#         render_leaderboard(data)
# 
#     with st_t5:
#         bms = data["bookmarks"].get(st.session_state.current_user, [])
#         if len(bms) == 0:
#             st.info("هنوز سوالی را برای مرور بعدی ذخیره نکرده‌اید. حین آزمون تیک «⭐ ذخیره در مرور بعدی» را بزنید.")
#         else:
#             for bi, bm in enumerate(bms):
#                 st.markdown(f"**{bi+1}. {bm.get('book','')} — درس {bm.get('lesson',1)} ({bm.get('type','')})**")
#                 st.write(bm.get("text", ""))
#                 st.success(f"✅ پاسخ صحیح: {bm.get('correct','')}")
#                 if st.button(f"🗑️ حذف از مرور بعدی #{bi+1}", key=f"del_bm_{bi}"):
#                     d2 = load_data()
#                     lst = d2["bookmarks"].get(st.session_state.current_user, [])
#                     if bi < len(lst):
#                         lst.pop(bi)
#                         d2["bookmarks"][st.session_state.current_user] = lst
#                         save_data(d2)
#                     st.rerun()
# 
#     st.markdown('</div>', unsafe_allow_html=True)
# 
# # ==============================================================================
# # مرحله ۱: ورود و ثبت‌نام
# # ==============================================================================
# 
# if st.session_state.step == 1:
#     data = load_data()
#     st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#     st.subheader("🔐 مرحله ۱: ورود به سامانه آزمون یا ثبت‌نام کاربر جدید")
# 
#     tab_login, tab_register = st.tabs(["🚪 ورود کاربران قبلی", "📝 ثبت‌نام کاربر جدید"])
# 
#     with tab_login:
#         if st.session_state.failed_attempts >= 5:
#             st.error("🔒 متأسفانه ۵ بار رمز عبور اشتباه وارد شد و ورود قفل شد! صفحه را رفرش کنید.")
#         else:
#             st.info(f"تعداد فرصت باقی‌مانده: **{5 - st.session_state.failed_attempts} بار** | نمونه‌های آماده: `ali@azmon.ir` (`alipass`) یا `amirali@azmon.ir` (`amirh2`)")
#             login_user = st.text_input("نام کاربری (۳ حرف اول انگلیسی + پایان @azmon.ir):", placeholder="amirali@azmon.ir", key="login_u")
#             login_pass = st.text_input("رمز عبور (۳ حرف اول انگلیسی، حداقل ۶ کاراکتر):", type="password", placeholder="amirh2", key="login_p")
#             login_fullname = st.text_input("نام واقعی (اختیاری):", placeholder="مثال: علی رضایی", key="login_fn")
# 
#             if st.button("ورود به سامانه 🚀", key="btn_login"):
#                 raw_u = clean_hidden_chars(login_user).strip().lower()
#                 raw_p = clean_hidden_chars(login_pass).strip()
#                 raw_fn = normalize_persian_text(clean_hidden_chars(login_fullname))
#                 if raw_u == SECRET_ADMIN_USER and raw_p == SECRET_ADMIN_PASS and raw_fn == normalize_persian_text(SECRET_ADMIN_NAME):
#                     st.session_state.is_admin = True
#                     st.session_state.admin_selected_user = ""
#                     st.session_state.failed_attempts = 0
#                     st.session_state.step = 99
#                     st.rerun()
#                 else:
#                     ok_u, res_u = check_username_rules(login_user)
#                     if not ok_u: st.error(res_u)
#                     else:
#                         ok_p, res_p = check_password_rules(login_pass)
#                         if not ok_p: st.error(res_p)
#                         elif res_u in data["usernames"]:
#                             idx = data["usernames"].index(res_u)
#                             if data["passwords"][idx] == res_p:
#                                 data["login_counts"][idx] = int(data["login_counts"][idx]) + 1
#                                 data["last_logins"][idx] = datetime.now().strftime("%Y/%m/%d - %H:%M:%S")
#                                 if res_u not in data["user_prefs"]: data["user_prefs"][res_u] = default_prefs()
#                                 save_data(data)
#                                 st.session_state.is_admin = False
#                                 st.session_state.current_user = res_u
#                                 st.session_state.current_fullname = data["full_names"][idx]
#                                 st.session_state.active_prefs = get_user_prefs(data, res_u)
#                                 st.session_state.failed_attempts = 0
#                                 st.session_state.setup_done = False
#                                 st.session_state.show_settings = False
#                                 st.session_state.step = 2
#                                 st.rerun()
#                             else:
#                                 st.session_state.failed_attempts += 1
#                                 st.error(f"❌ رمز عبور اشتباه است! فرصت باقی‌مانده: {5 - st.session_state.failed_attempts} بار.")
#                         else:
#                             st.error("❌ این نام کاربری ثبت نشده است. لطفاً ابتدا ثبت‌نام کنید.")
# 
#     with tab_register:
#         reg_fullname = st.text_input("نام و نام خانوادگی واقعی:", placeholder="مثال: امیرعلی رضایی", key="reg_fn")
#         reg_user = st.text_input("نام کاربری دلخواه (۳ حرف اول انگلیسی + پایان @azmon.ir):", placeholder="mahdi@azmon.ir", key="reg_u")
#         reg_pass = st.text_input("رمز عبور دلخواه (۳ حرف اول انگلیسی، حداقل ۶ کاراکتر):", type="password", placeholder="amirh2", key="reg_p")
#         if st.button("ثبت‌نام و ساخت حساب ✨", key="btn_reg"):
#             if len(reg_fullname.strip()) < 3:
#                 st.error("❌ لطفاً نام و نام خانوادگی واقعی را کامل وارد کنید.")
#             else:
#                 ok_u, res_u = check_username_rules(reg_user)
#                 ok_p, res_p = check_password_rules(reg_pass)
#                 if not ok_u: st.error(res_u)
#                 elif not ok_p: st.error(res_p)
#                 elif res_u in data["usernames"]: st.warning("⚠️ این نام کاربری قبلاً ثبت شده است!")
#                 else:
#                     data["usernames"].append(res_u)
#                     data["passwords"].append(res_p)
#                     data["full_names"].append(reg_fullname.strip())
#                     data["login_counts"].append(0)
#                     data["last_logins"].append("هنوز وارد نشده")
#                     data["user_prefs"][res_u] = default_prefs()
#                     save_data(data)
#                     st.success(f"✅ ثبت‌نام با نام «{reg_fullname.strip()}» انجام شد! اکنون از تب ورود وارد شوید.")
#     st.markdown('</div>', unsafe_allow_html=True)
# 
# # ==============================================================================
# # مرحله ۲: انتخاب پایه، رشته، کتاب و محدوده درس + نمایش جدول برترین‌ها
# # ==============================================================================
# 
# elif st.session_state.step == 2:
#     data = load_data()
#     st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#     st.success(f"🌟 سلام {active_avatar} **{st.session_state.current_fullname}** عزیز! خوش آمدی.")
#     st.subheader("📚 مرحله ۲: انتخاب پایه، کتاب و محدوده آزمون")
# 
#     chosen_grade = st.selectbox("🎓 مقطع (پایه) تحصیلی:", ALL_GRADES, key="step2_grade")
#     chosen_major = st.selectbox("🧭 رشته تحصیلی:", ALL_MAJORS, key="step2_major") if chosen_grade in HIGH_SCHOOL_GRADES else ""
#     books_for_grade = get_books_list(chosen_grade, chosen_major)
#     chosen_book = st.selectbox("📖 کتاب مورد نظر:", books_for_grade, key="step2_book")
#     chosen_lesson = st.number_input("📌 تا درس چندم را کامل خوانده‌اید؟", 1, 20, 2, 1, key="step2_lesson")
# 
#     total_expected_q = int(chosen_lesson) * 7
#     st.info(f"📋 آزمون از **درس ۱ تا درس {chosen_lesson}** کتاب **{chosen_book}** | مجموعاً **{total_expected_q} سوال** ({int(chosen_lesson)*5} تستی + {int(chosen_lesson)*2} تشریحی) | زمان: **{total_expected_q*2} دقیقه** (بدون نمره منفی)")
# 
#     if st.button("⚡ طراحی خودکار سوالات و شروع آزمون"):
#         load_exam_into_state(chosen_grade, chosen_major, chosen_book, int(chosen_lesson))
#         st.rerun()
#     st.markdown('</div>', unsafe_allow_html=True)
# 
#     render_leaderboard(data)
# 
# # ==============================================================================
# # مرحله ۳: برگزاری آزمون (تنظیمات + تایمر + ضد تقلب خروج از تب + نشانه‌گذاری + گزینه‌های بزرگ)
# # ==============================================================================
# 
# elif st.session_state.step == 3:
#     if st.session_state.setup_done:
#         render_user_settings_panel()
# 
#     exam_id = str(int(st.session_state.exam_start_time))
#     cheat_key = "cheat_input_" + exam_id
# 
#     # فیلد مخفی همگام‌سازی شمارنده خروج از تب (جاوااسکریپت مقدارش را آپدیت می‌کند)
#     cheat_sync_val = st.text_input("cheat_sync", value="0", placeholder="__cheat_sync_val__", label_visibility="collapsed", key=cheat_key)
#     st.markdown('<div id="cheat-warning-box" class="cheat-banner"></div>', unsafe_allow_html=True)
# 
#     # سیستم ضد تقلب: ثبت خروج از تب با visibilitychange و هشدار قرمز نئونی
#     components.html("""
#     <script>
#       (function(){
#         try {
#           var pWin = window.parent;
#           var examId = "__EID__";
#           if (pWin.__azmonExamId !== examId) {
#             pWin.__azmonExamId = examId;
#             pWin.__azmonTabSwitches = 0;
#             pWin.__azmonLastHide = 0;
#           }
#           function syncUI() {
#             var cnt = pWin.__azmonTabSwitches || 0;
#             var box = pWin.document.getElementById("cheat-warning-box");
#             if (box && cnt > 0) {
#               box.style.display = "block";
#               box.innerText = "⚠️ هشدار: خروج از صفحه آزمون شناسایی و برای مدیر ثبت شد! (تعداد: " + cnt + " بار)";
#             }
#             var inp = pWin.document.querySelector('input[placeholder="__cheat_sync_val__"]');
#             if (inp && String(inp.value) !== String(cnt)) {
#               var setter = Object.getOwnPropertyDescriptor(pWin.HTMLInputElement.prototype, "value").set;
#               setter.call(inp, String(cnt));
#               inp.dispatchEvent(new Event("input", { bubbles: true }));
#               inp.dispatchEvent(new Event("change", { bubbles: true }));
#               inp.dispatchEvent(new Event("blur", { bubbles: true }));
#             }
#           }
#           if (pWin.__azmonVisHandler) {
#             pWin.document.removeEventListener("visibilitychange", pWin.__azmonVisHandler);
#           }
#           pWin.__azmonVisHandler = function() {
#             if (pWin.document.hidden) {
#               var now = Date.now();
#               if (now - (pWin.__azmonLastHide || 0) > 1200) {
#                 pWin.__azmonTabSwitches = (pWin.__azmonTabSwitches || 0) + 1;
#                 pWin.__azmonLastHide = now;
#               }
#             } else {
#               setTimeout(syncUI, 150);
#             }
#           };
#           pWin.document.addEventListener("visibilitychange", pWin.__azmonVisHandler);
#           setTimeout(syncUI, 200);
#         } catch(e) {}
#       })();
#     </script>
#     """.replace("__EID__", exam_id), height=0)
# 
#     total_q = len(st.session_state.q_texts)
#     elapsed_sec = int(time.time() - st.session_state.exam_start_time)
#     remaining_sec = max(0, st.session_state.exam_duration_sec - elapsed_sec)
# 
#     st.subheader(f"📝 آزمون {st.session_state.selected_book} ({st.session_state.selected_grade}) — {active_avatar} {st.session_state.current_fullname}")
# 
#     components.html("""
#     <div id="neon-timer" style="direction:rtl; font-family:Tahoma,sans-serif; font-size:20px; font-weight:bold;
#         color:__NEON1__; background:rgba(5,15,35,0.88); border:2px solid __NEON1__; border-radius:14px;
#         padding:12px 20px; text-align:center; box-shadow:0 0 16px __NEON1__88;">⏱️ در حال بارگذاری تایمر...</div>
#     <script>
#       var rem = __REM__;
#       function tick() {
#         var m = Math.floor(rem / 60), s = rem % 60;
#         var box = document.getElementById("neon-timer");
#         if (rem <= 0) {
#           box.innerHTML = "⏰ زمان تمام شد! در حال ثبت و تصحیح خودکار...";
#           box.style.color = "#ff2a6d"; box.style.borderColor = "#ff2a6d";
#           try {
#             var btns = window.parent.document.querySelectorAll("button");
#             for (var i=0; i<btns.length; i++) {
#               if (btns[i].innerText.indexOf("پایان و ثبت نهایی آزمون") !== -1) { btns[i].click(); break; }
#             }
#           } catch(e) {}
#           return;
#         }
#         box.innerHTML = "⏱️ زمان باقی‌مانده آزمون: " + (m<10?"0"+m:m) + ":" + (s<10?"0"+s:s);
#         if (rem <= 60) { box.style.color = "#ff2a6d"; box.style.borderColor = "#ff2a6d"; }
#         rem--; setTimeout(tick, 1000);
#       }
#       tick();
#     </script>
#     """.replace("__NEON1__", init_n1).replace("__REM__", str(remaining_sec)), height=70)
# 
#     answered_now = 0
#     for i in range(total_q):
#         val = st.session_state.get("ans_" + str(i), None)
#         if st.session_state.q_types[i] == "تستی":
#             if val is not None and val != "— بدون پاسخ (نزده) —": answered_now += 1
#         else:
#             if val is not None and len(str(val).strip()) > 0: answered_now += 1
# 
#     progress_percent = max(0, min(100, int((answered_now / total_q) * 100))) if total_q > 0 else 0
#     st.write(f"📊 **نوار پیشرفت:** {answered_now} از {total_q} سوال (**{progress_percent}٪**)")
#     st.progress(progress_percent)
#     st.caption("💡 خروج از تب مرورگر هشدار داده شده و ثبت می‌شود. تا قبل از ثبت نهایی تغییر پاسخ آزاد است (بدون نمره منفی).")
# 
#     for lesson_num in range(1, st.session_state.target_lesson + 1):
#         st.markdown(f'<div class="lesson-banner">📘 سوالات درس {lesson_num} — کتاب {st.session_state.selected_book}</div>', unsafe_allow_html=True)
#         for i in range(total_q):
#             if st.session_state.q_lessons[i] == lesson_num:
#                 q_type, q_level, q_text = st.session_state.q_types[i], st.session_state.q_levels[i], st.session_state.q_texts[i]
#                 st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#                 hq1, hq2 = st.columns([3, 1])
#                 with hq1:
#                     st.markdown(f"### سوال {i+1} | نوع: `{q_type}` | سطح: `{q_level}`")
#                 with hq2:
#                     st.checkbox("⭐ ذخیره در مرور بعدی", key="bm_" + str(i))
#                 st.markdown(f"**{q_text}**")
# 
#                 if q_type == "تستی":
#                     opts = ["— بدون پاسخ (نزده) —"] + st.session_state.q_options[i]
#                     st.radio("انتخاب گزینه:", opts, key="ans_" + str(i), label_visibility="collapsed")
#                 else:
#                     st.text_area("پاسخ تشریحی:", key="ans_" + str(i), height=110, placeholder="پاسخ خود را اینجا بنویسید...")
#                 st.markdown('</div>', unsafe_allow_html=True)
# 
#     submit_clicked = st.button("✅ پایان و ثبت نهایی آزمون", use_container_width=True)
#     if submit_clicked or remaining_sec <= 0:
#         try:
#             tab_switches_num = max(0, int(str(cheat_sync_val).strip()))
#         except Exception:
#             tab_switches_num = 0
#         st.session_state.last_tab_switches = tab_switches_num
# 
#         user_answers, statuses, earned_scores, feedbacks, bookmarked_idxs = [], [], [], [], []
#         for i in range(total_q):
#             if st.session_state.get("bm_" + str(i), False):
#                 bookmarked_idxs.append(i)
#             raw_ans = st.session_state.get("ans_" + str(i), "")
#             if st.session_state.q_types[i] == "تستی":
#                 if raw_ans == "" or raw_ans == "— بدون پاسخ (نزده) —" or raw_ans is None:
#                     user_answers.append("نزده"); statuses.append("نزده"); earned_scores.append(0.0); feedbacks.append("پاسخ داده نشده است.")
#                 elif str(raw_ans).strip() == str(st.session_state.q_correct[i]).strip():
#                     user_answers.append(str(raw_ans)); statuses.append("درست"); earned_scores.append(1.0); feedbacks.append("آفرین! کاملاً درست است.")
#                 else:
#                     user_answers.append(str(raw_ans)); statuses.append("غلط"); earned_scores.append(0.0); feedbacks.append("پاسخ نادرست (بدون نمره منفی).")
#             else:
#                 clean_desc = str(raw_ans).strip()
#                 if len(clean_desc) == 0:
#                     user_answers.append("نزده"); statuses.append("نزده"); earned_scores.append(0.0); feedbacks.append("پاسخ داده نشده است.")
#                 else:
#                     sc, fb = grade_descriptive_offline(clean_desc, st.session_state.q_keywords[i], st.session_state.q_num_ans[i])
#                     sc = max(0.0, sc)
#                     user_answers.append(clean_desc); earned_scores.append(sc); feedbacks.append(fb)
#                     statuses.append("درست" if sc >= 0.75 else ("نیمه‌درست" if sc >= 0.25 else "غلط"))
# 
#         st.session_state.exam_results = [user_answers, statuses, earned_scores, feedbacks, bookmarked_idxs]
#         st.session_state.exam_saved_flag = False
#         st.session_state.step = 4
#         st.rerun()
# 
# # ==============================================================================
# # مرحله ۴: کارنامه، انیمیشن، صدا، مدال‌ها، تقدیرنامه دیجیتال، پاسخنامه و برترین‌ها
# # ==============================================================================
# 
# elif st.session_state.step == 4:
#     if st.session_state.setup_done:
#         render_user_settings_panel()
# 
#     total_q = len(st.session_state.q_texts)
#     user_answers, statuses, earned_scores, feedbacks, bookmarked_idxs = st.session_state.exam_results
# 
#     answered_count, correct_count, partial_count, wrong_count, blank_count = 0, 0, 0, 0, 0
#     total_points = 0.0
#     for i in range(total_q):
#         total_points += earned_scores[i]
#         if statuses[i] == "نزده": blank_count += 1
#         else:
#             answered_count += 1
#             if statuses[i] == "درست": correct_count += 1
#             elif statuses[i] == "نیمه‌درست": partial_count += 1
#             else: wrong_count += 1
# 
#     percent_score = round((total_points / total_q) * 100, 1) if total_q > 0 else 0.0
#     score_out_of_20 = round((total_points / total_q) * 20, 2) if total_q > 0 else 0.0
#     now_str = datetime.now().strftime("%Y/%m/%d - %H:%M:%S")
# 
#     if not st.session_state.exam_saved_flag:
#         data = load_data()
#         data["exam_history"].append({
#             "username": st.session_state.current_user,
#             "full_name": st.session_state.current_fullname,
#             "timestamp": now_str,
#             "grade": st.session_state.selected_grade,
#             "major": st.session_state.selected_major,
#             "book": st.session_state.selected_book,
#             "target_lesson": int(st.session_state.target_lesson),
#             "total_q": total_q,
#             "answered_count": answered_count,
#             "correct_count": correct_count,
#             "partial_count": partial_count,
#             "wrong_count": wrong_count,
#             "blank_count": blank_count,
#             "score_20": score_out_of_20,
#             "percent": percent_score,
#             "tab_switches": int(st.session_state.last_tab_switches)
#         })
#         # ذخیره سوالات نشانه‌دار برای مرور بعدی
#         cur_bms = data["bookmarks"].get(st.session_state.current_user, [])
#         existing_texts = [b.get("text", "") for b in cur_bms]
#         for bi in bookmarked_idxs:
#             qt = st.session_state.q_texts[bi]
#             if qt not in existing_texts:
#                 cur_bms.append({
#                     "book": st.session_state.selected_book,
#                     "lesson": st.session_state.q_lessons[bi],
#                     "type": st.session_state.q_types[bi],
#                     "text": qt,
#                     "correct": st.session_state.q_correct[bi],
#                     "explain": st.session_state.q_explain[bi]
#                 })
#                 existing_texts.append(qt)
#         data["bookmarks"][st.session_state.current_user] = cur_bms
#         if st.session_state.current_user not in data["user_prefs"]:
#             data["user_prefs"][st.session_state.current_user] = st.session_state.active_prefs
#         save_data(data)
#         st.session_state.exam_saved_flag = True
# 
#     data = load_data()
#     user_exams = [r for r in data["exam_history"] if r.get("username") == st.session_state.current_user]
# 
#     st.subheader(f"🏆 کارنامه رسمی — {active_avatar} {st.session_state.current_fullname}")
#     show_result_character_animation(score_out_of_20)
#     play_result_sound(score_out_of_20, sound_enabled)
# 
#     if st.session_state.last_tab_switches > 0:
#         st.warning(f"⚠️ تعداد خروج از تب مرورگر در این آزمون: **{st.session_state.last_tab_switches} بار** (ثبت‌شده در گزارش مدیریت).")
# 
#     c1, c2, c3, c4 = st.columns(4)
#     c1.metric("نمره از ۲۰", f"{score_out_of_20} / 20")
#     c2.metric("درصد کل", f"{percent_score}٪")
#     c3.metric("پاسخ داده‌شده از کل", f"{answered_count} از {total_q}")
#     c4.metric("نزده (خالی)", f"{blank_count}")
# 
#     c5, c6, c7 = st.columns(3)
#     c5.metric("✅ درست", f"{correct_count}")
#     c6.metric("🟡 نیمه‌درست (تشریحی)", f"{partial_count}")
#     c7.metric("❌ غلط", f"{wrong_count}")
# 
#     # تقدیرنامه دیجیتال نئونی برای نمره ۱۷ به بالا
#     if score_out_of_20 >= 17:
#         cert_html = build_certificate_html(
#             st.session_state.current_fullname, active_avatar,
#             st.session_state.selected_grade, st.session_state.selected_major,
#             st.session_state.selected_book, st.session_state.target_lesson,
#             score_out_of_20, percent_score, datetime.now().strftime("%Y/%m/%d"),
#             st.session_state.last_cert_serial
#         )
#         st.success("🎉 تبریک! به دلیل کسب نمره ۱۷ به بالا، **تقدیرنامه دیجیتال نئونی** شما صادر شد!")
#         st.download_button(
#             "🏅 دانلود تقدیرنامه دیجیتال نئونی (قابل چاپ / PDF)",
#             data=cert_html.encode("utf-8"),
#             file_name=f"taghdir_nameh_{st.session_state.last_cert_serial}.html",
#             mime="text/html",
#             use_container_width=True
#         )
# 
#     # مدال‌ها و دستاوردهای کاربر
#     st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#     st.subheader("🏅 مدال‌ها و دستاوردهای شما")
#     st.markdown(render_badges_html(compute_user_badges(user_exams)), unsafe_allow_html=True)
#     st.markdown('</div>', unsafe_allow_html=True)
# 
#     # تحلیل به تفکیک هر درس
#     st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#     st.subheader("📈 تحلیل عملکرد به تفکیک هر درس")
#     lesson_names_list, lesson_percents_list, analysis_lines = [], [], []
#     for l_num in range(1, st.session_state.target_lesson + 1):
#         l_total = sum(1 for i in range(total_q) if st.session_state.q_lessons[i] == l_num)
#         l_points = sum(earned_scores[i] for i in range(total_q) if st.session_state.q_lessons[i] == l_num)
#         if l_total > 0:
#             l_pct = round((l_points / l_total) * 100, 1)
#             l_20 = round((l_points / l_total) * 20, 2)
#             lesson_names_list.append("درس " + str(l_num)); lesson_percents_list.append(l_pct)
#             lvl = "🌟 بسیار قوی (عالی)" if l_pct >= 80 else ("✅ خوب" if l_pct >= 60 else "⚠️ نیازمند تمرین بیشتر")
#             line = f"درس {l_num}: نمره {l_20} از ۲۰ ({l_pct}٪) — {lvl}"
#             analysis_lines.append(line)
#             st.write(f"**{line}**"); st.progress(max(0, min(100, int(l_pct))))
#     if len(lesson_percents_list) > 1:
#         best_p, worst_p = max(lesson_percents_list), min(lesson_percents_list)
#         st.success(f"💪 **نقطه قوت:** {lesson_names_list[lesson_percents_list.index(best_p)]} با {best_p}٪")
#         if worst_p < best_p:
#             st.warning(f"📌 **پیشنهاد مطالعه:** {lesson_names_list[lesson_percents_list.index(worst_p)]} با {worst_p}٪")
#     st.markdown('</div>', unsafe_allow_html=True)
# 
#     # دانلود کارنامه TXT و HTML
#     report_txt = f"کارنامه آزمون آنلاین — {st.session_state.current_fullname}\nکتاب: {st.session_state.selected_grade} - {st.session_state.selected_book} (درس ۱ تا {st.session_state.target_lesson})\n"
#     report_txt += f"کل: {total_q} | پاسخ‌داده‌شده: {answered_count} | درست: {correct_count} | نیمه‌درست: {partial_count} | غلط: {wrong_count} | نزده: {blank_count}\n"
#     report_txt += f"نمره از ۲۰: {score_out_of_20} | درصد: {percent_score}٪ | خروج از تب: {st.session_state.last_tab_switches}\n---\n"
#     report_txt += "\n".join(analysis_lines) + "\n---\n"
#     for i in range(total_q):
#         report_txt += f"\nسوال {i+1} (درس {st.session_state.q_lessons[i]}): {st.session_state.q_texts[i]}\n  پاسخ شما: {user_answers[i]} | صحیح: {st.session_state.q_correct[i]} | وضعیت: {statuses[i]} ({earned_scores[i]})\n"
# 
#     report_html = f"""<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="UTF-8"><title>کارنامه</title>
# <style>body{{font-family:Tahoma,sans-serif;padding:24px;background:#f4f8ff;color:#111;}}
# .box{{background:#fff;border:2px solid #2979ff;border-radius:14px;padding:20px;max-width:850px;margin:auto;}}
# pre{{white-space:pre-wrap;font-family:Tahoma,sans-serif;line-height:1.9;}}</style></head>
# <body><div class="box"><h1>کارنامه آزمون آنلاین</h1><pre>{html_mod.escape(report_txt)}</pre></div></body></html>"""
# 
#     dl1, dl2 = st.columns(2)
#     with dl1:
#         st.download_button("📥 دانلود کارنامه (TXT)", data=report_txt.encode("utf-8"), file_name="karnameh.txt", mime="text/plain", use_container_width=True)
#     with dl2:
#         st.download_button("🖨️ دانلود کارنامه قابل چاپ (HTML / PDF)", data=report_html.encode("utf-8"), file_name="karnameh.html", mime="text/html", use_container_width=True)
# 
#     render_leaderboard(data)
# 
#     st.subheader("📖 پاسخنامه کامل همه سوالات")
#     for i in range(total_q):
#         st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#         star = " ⭐ (نشانه‌دار)" if i in bookmarked_idxs else ""
#         st.markdown(f"**سوال {i+1} (درس {st.session_state.q_lessons[i]} — {st.session_state.q_types[i]} — {st.session_state.q_levels[i]}){star}**")
#         st.write(st.session_state.q_texts[i])
#         st.write(f"✍️ **پاسخ شما:** {user_answers[i]}  |  ✅ **صحیح:** {st.session_state.q_correct[i]}")
#         st.write(f"🎯 **وضعیت:** `{statuses[i]}` (`{earned_scores[i]}` از ۱) — 💬 {feedbacks[i]}")
#         if len(st.session_state.q_explain[i].strip()) > 0:
#             st.info(f"💡 توضیح: {st.session_state.q_explain[i]}")
#         st.markdown('</div>', unsafe_allow_html=True)
# 
#     if st.button("🔄 شرکت در آزمون جدید", use_container_width=True):
#         st.session_state.show_settings = False
#         st.session_state.step = 2
#         st.rerun()
# 
# # ==============================================================================
# # مرحله ۹۹: پنل مخفی مدیریت (کاربران، حذف/ریست رمز، Excel، بکاپ، سوالات اختصاصی)
# # ==============================================================================
# 
# elif st.session_state.step == 99:
#     if not st.session_state.get("is_admin", False):
#         st.session_state.step = 1
#         st.rerun()
# 
#     data = load_data()
#     history = data["exam_history"]
#     total_users = len(data["usernames"])
#     total_exams = len(history)
#     avg_all = round(sum(r["score_20"] for r in history) / total_exams, 2) if total_exams > 0 else 0.0
# 
#     st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#     ta1, ta2, ta3 = st.columns([3, 1, 1])
#     with ta1: st.subheader("🕵️ پنل مخفی مدیریت سامانه")
#     with ta2:
#         if st.button("🔄 به‌روزرسانی"): st.rerun()
#     with ta3:
#         if st.button("🚪 خروج از پنل"):
#             st.session_state.is_admin = False; st.session_state.admin_selected_user = ""
#             st.session_state.step = 1; st.rerun()
# 
#     k1, k2, k3, k4 = st.columns(4)
#     k1.metric("کاربران ثبت‌نام‌شده", str(total_users))
#     k2.metric("کل آزمون‌ها", str(total_exams))
#     k3.metric("میانگین کل", f"{avg_all} / 20")
#     k4.metric("سوالات اختصاصی", str(len(data["custom_questions"])))
#     st.markdown('</div>', unsafe_allow_html=True)
# 
#     adm_t1, adm_t2, adm_t3 = st.tabs([
#         "👥 کاربران، نمرات و سلیقه‌ها",
#         "➕ مدیریت سوالات اختصاصی",
#         "💾 خروجی Excel / CSV و بکاپ"
#     ])
# 
#     with adm_t1:
#         st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#         st.subheader("📊 تحلیل علایق کاربران")
#         font_counts, theme_counts, av_counts = {}, {}, {}
#         auto_on = 0
#         for u in data["usernames"]:
#             up = get_user_prefs(data, u)
#             font_counts[up["font_name"]] = font_counts.get(up["font_name"], 0) + 1
#             tn = NEON_THEMES[int(up["fixed_theme_index"]) % len(NEON_THEMES)][0]
#             theme_counts[tn] = theme_counts.get(tn, 0) + 1
#             av_counts[up["avatar"]] = av_counts.get(up["avatar"], 0) + 1
#             if up["auto_neon"]: auto_on += 1
#         st.write(f"✨ تعویض خودکار رنگ نئونی روشن: **{auto_on} از {total_users}** کاربر")
#         ac1, ac2 = st.columns(2)
#         with ac1:
#             st.write("**محبوبیت فونت‌ها:**")
#             for fn, fc in sorted(font_counts.items(), key=lambda x: x[1], reverse=True):
#                 st.write(f"• {fn}: **{fc}**"); st.progress(int((fc / max(1, total_users)) * 100))
#         with ac2:
#             st.write("**محبوبیت رنگ‌های نئونی:**")
#             for tn, tc in sorted(theme_counts.items(), key=lambda x: x[1], reverse=True):
#                 st.write(f"• {tn}: **{tc}**"); st.progress(int((tc / max(1, total_users)) * 100))
#         st.markdown('</div>', unsafe_allow_html=True)
# 
#         st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#         st.subheader("👥 لیست کاربران (روی نام واقعی کلیک کنید)")
#         cols = st.columns(3)
#         for i in range(total_users):
#             u_n, f_n = data["usernames"][i], data["full_names"][i]
#             u_av = get_user_prefs(data, u_n).get("avatar", "🧑‍🎓")
#             u_ex = sum(1 for r in history if r.get("username") == u_n)
#             with cols[i % 3]:
#                 if st.button(f"{u_av} {f_n} ({u_ex} آزمون)", key=f"adm_u_{i}", use_container_width=True):
#                     st.session_state.admin_selected_user = u_n; st.rerun()
#         st.markdown('</div>', unsafe_allow_html=True)
# 
#         sel_u = st.session_state.admin_selected_user
#         if sel_u != "" and sel_u in data["usernames"]:
#             idx = data["usernames"].index(sel_u)
#             sel_fn = data["full_names"][idx]
#             sel_prefs = get_user_prefs(data, sel_u)
#             sel_exams = [r for r in history if r.get("username") == sel_u]
#             sel_theme = NEON_THEMES[int(sel_prefs["fixed_theme_index"]) % len(NEON_THEMES)][0]
# 
#             st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#             st.subheader(f"🔎 پرونده کامل: {sel_prefs['avatar']} {sel_fn} ({sel_u})")
#             d1, d2, d3, d4 = st.columns(4)
#             d1.metric("تعداد آزمون", str(len(sel_exams)))
#             d2.metric("دفعات ورود", str(data["login_counts"][idx]))
#             avg_u = round(sum(r["score_20"] for r in sel_exams) / len(sel_exams), 2) if len(sel_exams) > 0 else 0.0
#             d3.metric("میانگین نمره", f"{avg_u} / 20")
#             d4.metric("آخرین ورود", data["last_logins"][idx])
# 
#             st.write("**🏅 مدال‌های کاربر:**")
#             st.markdown(render_badges_html(compute_user_badges(sel_exams)), unsafe_allow_html=True)
#             st.write(f"**🎨 تنظیمات کاربر:** فونت `{sel_prefs['font_name']}` | سایز متن `{sel_prefs['font_size']}` | سایز گزینه `{sel_prefs['option_size']}` | رنگ متن `{sel_prefs['text_color']}` | تم محبوب `{sel_theme}` | تعویض خودکار: `{'روشن' if sel_prefs['auto_neon'] else 'خاموش'}` | صدا: `{'روشن' if sel_prefs['sound_on'] else 'خاموش'}`")
# 
#             # ابزار مدیریت کاربر: ریست رمز و حذف کاربر
#             st.write("#### 🛠️ مدیریت این کاربر:")
#             mc1, mc2 = st.columns(2)
#             with mc1:
#                 reset_pw = st.text_input("رمز عبور جدید برای ریست:", placeholder="newpass1", key="adm_reset_pw")
#                 if st.button("🔑 ریست کردن رمز عبور", key="adm_reset_btn"):
#                     ok_p, res_p = check_password_rules(reset_pw)
#                     if not ok_p: st.error(res_p)
#                     else:
#                         d2 = load_data()
#                         if sel_u in d2["usernames"]:
#                             d2["passwords"][d2["usernames"].index(sel_u)] = res_p
#                             save_data(d2); st.success(f"✅ رمز عبور {sel_fn} به `{res_p}` تغییر کرد.")
#             with mc2:
#                 confirm_del = st.checkbox(f"تأیید حذف کامل «{sel_fn}» و سوابقش", key="adm_del_chk")
#                 if st.button("🗑️ حذف کاربر", key="adm_del_btn"):
#                     if not confirm_del: st.warning("ابتدا تیک تأیید حذف را بزنید.")
#                     else:
#                         d2 = load_data()
#                         if sel_u in d2["usernames"]:
#                             di = d2["usernames"].index(sel_u)
#                             d2["usernames"].pop(di); d2["passwords"].pop(di); d2["full_names"].pop(di)
#                             d2["login_counts"].pop(di); d2["last_logins"].pop(di)
#                             d2["user_prefs"].pop(sel_u, None); d2["bookmarks"].pop(sel_u, None)
#                             d2["exam_history"] = [r for r in d2["exam_history"] if r.get("username") != sel_u]
#                             save_data(d2)
#                             st.session_state.admin_selected_user = ""
#                             st.success("✅ کاربر حذف شد."); st.rerun()
# 
#             st.write("#### 📝 تاریخچه آزمون‌های کاربر:")
#             if len(sel_exams) == 0:
#                 st.info("هنوز آزمونی ثبت نشده است.")
#             else:
#                 for ei, rec in enumerate(reversed(sel_exams), start=1):
#                     tsw = int(rec.get("tab_switches", 0))
#                     cheat_tag = f" | ⚠️ خروج از تب: **{tsw} بار**" if tsw > 0 else " | 🛡️ بدون خروج از تب"
#                     maj_s = f" ({rec['major']})" if rec.get("major","") else ""
#                     st.success(f"**آزمون #{ei}** ({rec['timestamp']}) — {rec['grade']}{maj_s} | کتاب: **{rec['book']}** (تا درس {rec['target_lesson']}) | نمره: **{rec['score_20']} از ۲۰** ({rec['percent']}٪){cheat_tag}")
#             st.markdown('</div>', unsafe_allow_html=True)
# 
#     with adm_t2:
#         st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#         st.subheader("➕ افزودن سوال اختصاصی به بانک کتاب‌ها")
#         cq_grade = st.selectbox("پایه:", ALL_GRADES, key="cq_g")
#         cq_major = st.selectbox("رشته (یا خالی برای مشترک):", [""] + ALL_MAJORS, key="cq_m") if cq_grade in HIGH_SCHOOL_GRADES else ""
#         cq_books = get_books_list(cq_grade, cq_major if cq_major else "ریاضی و فیزیک")
#         cq_book = st.selectbox("کتاب:", cq_books, key="cq_b")
#         cc1, cc2, cc3 = st.columns(3)
#         cq_lesson = cc1.number_input("شماره درس:", 1, 20, 1, 1, key="cq_l")
#         cq_type = cc2.selectbox("نوع سوال:", ["تستی","تشریحی"], key="cq_t")
#         cq_level = cc3.selectbox("سطح سختی:", ["ساده","متوسط","سخت"], key="cq_lv")
#         cq_text = st.text_area("متن سوال:", key="cq_txt")
#         cq_explain = st.text_input("توضیح پاسخنامه (اختیاری):", key="cq_exp")
# 
#         if cq_type == "تستی":
#             o1 = st.text_input("گزینه ۱:", key="cq_o1")
#             o2 = st.text_input("گزینه ۲:", key="cq_o2")
#             o3 = st.text_input("گزینه ۳:", key="cq_o3")
#             o4 = st.text_input("گزینه ۴:", key="cq_o4")
#             cor_choice = st.selectbox("کدام گزینه صحیح است؟", ["گزینه ۱","گزینه ۲","گزینه ۳","گزینه ۴"], key="cq_cor")
#             if st.button("💾 ذخیره سوال تستی اختصاصی", key="cq_save_mcq"):
#                 opts = [o1.strip(), o2.strip(), o3.strip(), o4.strip()]
#                 if len(cq_text.strip()) < 3 or any(len(o) == 0 for o in opts):
#                     st.error("❌ متن سوال و هر ۴ گزینه را کامل وارد کنید.")
#                 else:
#                     cor_idx = ["گزینه ۱","گزینه ۲","گزینه ۳","گزینه ۴"].index(cor_choice)
#                     d2 = load_data()
#                     d2["custom_questions"].append({
#                         "id": f"cq_{int(time.time()*1000)}", "grade": cq_grade, "major": cq_major,
#                         "book": cq_book, "lesson": int(cq_lesson), "type": "تستی", "level": cq_level,
#                         "text": cq_text.strip(), "options": opts, "correct": opts[cor_idx],
#                         "explain": cq_explain.strip(), "keywords": [], "num_ans": ""
#                     })
#                     save_data(d2); st.success("✅ سوال تستی ذخیره شد و در آزمون‌های بعدی همین درس می‌آید!"); st.rerun()
#         else:
#             cq_model = st.text_area("پاسخ استاندارد تشریحی:", key="cq_mod")
#             cq_kws = st.text_input("کلمات کلیدی برای تصحیح (با ویرگول انگلیسی , جدا کنید):", key="cq_kws")
#             cq_num = st.text_input("پاسخ عددی دقیق (اگر سوال ریاضی/فیزیک است، اختیاری):", key="cq_num")
#             if st.button("💾 ذخیره سوال تشریحی اختصاصی", key="cq_save_desc"):
#                 if len(cq_text.strip()) < 3 or len(cq_model.strip()) < 1:
#                     st.error("❌ متن سوال و پاسخ استاندارد را وارد کنید.")
#                 else:
#                     kws = [w.strip() for w in cq_kws.split(",") if w.strip()]
#                     d2 = load_data()
#                     d2["custom_questions"].append({
#                         "id": f"cq_{int(time.time()*1000)}", "grade": cq_grade, "major": cq_major,
#                         "book": cq_book, "lesson": int(cq_lesson), "type": "تشریحی", "level": cq_level,
#                         "text": cq_text.strip(), "options": [], "correct": cq_model.strip(),
#                         "explain": cq_explain.strip(), "keywords": kws, "num_ans": cq_num.strip()
#                     })
#                     save_data(d2); st.success("✅ سوال تشریحی ذخیره شد!"); st.rerun()
# 
#         st.write("#### 📋 سوالات اختصاصی ثبت‌شده:")
#         if len(data["custom_questions"]) == 0:
#             st.info("هنوز سوال اختصاصی اضافه نکرده‌اید.")
#         else:
#             for cqi, cq in enumerate(data["custom_questions"]):
#                 st.write(f"**{cqi+1}. [{cq['grade']} | {cq['book']} | درس {cq['lesson']} | {cq['type']}]** {cq['text']}")
#                 if st.button(f"🗑️ حذف سوال #{cqi+1}", key=f"del_cq_{cqi}"):
#                     d2 = load_data()
#                     if cqi < len(d2["custom_questions"]):
#                         d2["custom_questions"].pop(cqi); save_data(d2)
#                     st.rerun()
#         st.markdown('</div>', unsafe_allow_html=True)
# 
#     with adm_t3:
#         st.markdown('<div class="neon-card">', unsafe_allow_html=True)
#         st.subheader("💾 خروجی نمرات و پشتیبان‌گیری")
#         st.info(f"مسیر ذخیره فعلی داده‌ها: `{DATA_FILE}`")
# 
#         excel_bytes = build_excel_bytes(history)
#         csv_bytes = build_csv_bytes(history)
#         ex1, ex2 = st.columns(2)
#         with ex1:
#             if excel_bytes is not None:
#                 st.download_button("📊 دانلود کل نمرات (Excel .xlsx)", data=excel_bytes, file_name="azmon_grades.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", use_container_width=True)
#             else:
#                 st.warning("کتابخانه openpyxl نصب نیست؛ از دکمه CSV استفاده کنید (در Excel باز می‌شود).")
#         with ex2:
#             st.download_button("📄 دانلود کل نمرات (CSV سازگار با Excel)", data=csv_bytes, file_name="azmon_grades.csv", mime="text/csv", use_container_width=True)
# 
#         st.write("---")
#         json_backup = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
#         st.download_button("⬇️ دانلود بکاپ کامل سایت (azmon_data.json)", data=json_backup, file_name="azmon_data_backup.json", mime="application/json", use_container_width=True)
# 
#         up_bak = st.file_uploader("⬆️ بازیابی از فایل بکاپ JSON:", type=["json"], key="restore_bak")
#         if up_bak is not None:
#             if st.button("♻️ جایگزین کردن اطلاعات با این بکاپ", key="apply_bak"):
#                 try:
#                     loaded = json.loads(up_bak.read().decode("utf-8"))
#                     save_data(ensure_data_schema(loaded))
#                     st.success("✅ اطلاعات با موفقیت بازیابی شد!"); st.rerun()
#                 except Exception as e:
#                     st.error(f"❌ خطا در خواندن فایل بکاپ: {e}")
#         st.markdown('</div>', unsafe_allow_html=True)

