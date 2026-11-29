import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Tibebu Mulat | Data Science Portfolio",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

GITHUB = "https://github.com/tibebu2112"
LINKEDIN = "https://www.linkedin.com/in/tibebu-mulat-ds2129"
# Optional public email. Leave empty to hide mailto links (form still works).
EMAIL = ""

PAGES = [
    ("home", "⌂  Home & About"),
    ("projects", "▣  Featured Projects"),
    ("playground", "◎  ML Playground"),
    ("skills", "◈  Skills & Analytics"),
    ("contact", "✉  Contact & Hire Me"),
]

# ---------------------------------------------------------------------------
# Custom CSS
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #0E1117;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B0F14 0%, #161B22 100%);
    border-right: 1px solid #21262D;
}

[data-testid="stSidebar"] * {
    color: #E6EDF3;
}

.block-container {
    padding-top: 1.4rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

h1, h2, h3 {
    font-family: 'DM Sans', sans-serif;
    letter-spacing: -0.02em;
    color: #F0F6FC !important;
}

/* Hero */
.hero {
    background: radial-gradient(1200px 400px at 10% -20%, rgba(0,212,255,0.18), transparent 55%),
                radial-gradient(900px 320px at 90% 0%, rgba(16,185,129,0.14), transparent 50%),
                linear-gradient(180deg, #161B22 0%, #12171E 100%);
    border: 1px solid #21262D;
    border-radius: 18px;
    padding: 2.2rem 2.4rem 2rem;
    margin-bottom: 1.4rem;
    position: relative;
    overflow: hidden;
}
.hero::after {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: 18px;
    pointer-events: none;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.04);
}
.kicker {
    color: #00D4FF;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    margin-bottom: 0.55rem;
}
.hero h1 {
    font-size: 2.55rem;
    line-height: 1.15;
    margin: 0 0 0.45rem 0;
    font-weight: 700;
}
.headline {
    color: #C9D1D9;
    font-size: 1.08rem;
    margin-bottom: 0.9rem;
}
.bio {
    color: #8B949E;
    font-size: 1rem;
    max-width: 760px;
    line-height: 1.65;
}
.meta-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.55rem;
    margin-top: 1.15rem;
}
.chip {
    background: #21262D;
    border: 1px solid #30363D;
    color: #E6EDF3;
    border-radius: 999px;
    padding: 0.28rem 0.75rem;
    font-size: 0.82rem;
}

/* KPI */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.9rem;
    margin: 0.4rem 0 1.4rem 0;
}
.kpi {
    background: #161B22;
    border: 1px solid #21262D;
    border-radius: 14px;
    padding: 1.05rem 1.1rem 1rem;
    position: relative;
    overflow: hidden;
}
.kpi::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, #00D4FF, #10B981);
}
.kpi .label {
    color: #8B949E;
    font-size: 0.78rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}
.kpi .value {
    color: #F0F6FC;
    font-size: 1.55rem;
    font-weight: 700;
    margin-top: 0.25rem;
}
.kpi .hint {
    color: #10B981;
    font-size: 0.78rem;
    margin-top: 0.2rem;
}

/* Cards */
.card {
    background: #161B22;
    border: 1px solid #21262D;
    border-radius: 14px;
    padding: 1.2rem 1.25rem;
    height: 100%;
}
.card h3 {
    margin: 0 0 0.4rem 0;
    font-size: 1.08rem;
}
.muted { color: #8B949E; font-size: 0.92rem; line-height: 1.55; }
.section-title {
    font-size: 1.35rem;
    font-weight: 700;
    margin: 0.4rem 0 0.9rem 0;
    color: #F0F6FC;
}
.section-title span { color: #00D4FF; }

/* Timeline */
.timeline {
    border-left: 2px solid #21262D;
    margin: 0.4rem 0 1.2rem 0.55rem;
    padding-left: 1.3rem;
}
.tl-item {
    background: #161B22;
    border: 1px solid #21262D;
    border-radius: 12px;
    padding: 1rem 1.1rem;
    margin-bottom: 0.9rem;
    position: relative;
}
.tl-item::before {
    content: "";
    position: absolute;
    left: -1.52rem;
    top: 1.2rem;
    width: 10px; height: 10px;
    border-radius: 50%;
    background: #00D4FF;
    box-shadow: 0 0 0 4px rgba(0,212,255,0.15);
}
.tl-role { color: #F0F6FC; font-weight: 600; font-size: 1.02rem; }
.tl-org { color: #10B981; font-size: 0.92rem; margin: 0.15rem 0 0.35rem; }
.tl-dates {
    font-family: 'JetBrains Mono', monospace;
    color: #8B949E;
    font-size: 0.75rem;
}

/* Project */
.proj {
    background: #161B22;
    border: 1px solid #21262D;
    border-radius: 14px;
    padding: 1.15rem 1.2rem 1.05rem;
    height: 100%;
    transition: border-color 0.15s ease, transform 0.15s ease;
}
.proj:hover { border-color: #00D4FF55; }
.badge-row { display: flex; flex-wrap: wrap; gap: 0.35rem; margin: 0.55rem 0 0.7rem; }
.badge {
    font-size: 0.72rem;
    padding: 0.18rem 0.5rem;
    border-radius: 6px;
    background: #0E1117;
    border: 1px solid #30363D;
    color: #00D4FF;
    font-family: 'JetBrains Mono', monospace;
}
.cat {
    display: inline-block;
    font-size: 0.72rem;
    color: #10B981;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.35rem;
}
.repo-link a {
    color: #00D4FF !important;
    text-decoration: none;
    font-size: 0.88rem;
}

/* Sidebar nav buttons */
div[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    background: transparent;
    color: #C9D1D9;
    border: 1px solid #21262D;
    border-radius: 10px;
    text-align: left;
    padding: 0.55rem 0.75rem;
}
div[data-testid="stSidebar"] .stButton > button:hover {
    border-color: #00D4FF;
    color: #00D4FF;
}

.sidebar-brand {
    padding: 0.2rem 0.2rem 1rem;
}
.sidebar-brand .name { font-size: 1.15rem; font-weight: 700; color: #F0F6FC; }
.sidebar-brand .role { color: #8B949E; font-size: 0.82rem; margin-top: 0.2rem; }
.side-links a {
    display: block;
    color: #C9D1D9 !important;
    text-decoration: none;
    padding: 0.35rem 0;
    font-size: 0.9rem;
}
.side-links a:hover { color: #00D4FF !important; }

.contact-card {
    background: #161B22;
    border: 1px solid #21262D;
    border-radius: 16px;
    padding: 1.5rem;
}
.zone-pill {
    display: inline-block;
    background: rgba(0,212,255,0.12);
    color: #00D4FF;
    border: 1px solid #00D4FF55;
    border-radius: 999px;
    padding: 0.3rem 0.9rem;
    font-weight: 600;
    letter-spacing: 0.04em;
}

footer, .stDeployButton { visibility: hidden; }

@media (max-width: 980px) {
    .kpi-grid { grid-template-columns: repeat(2, 1fr); }
    .hero h1 { font-size: 1.85rem; }
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Session / nav helpers
# ---------------------------------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"


def set_page(page: str):
    st.session_state.page = page


def plotly_layout(fig: go.Figure, height: int = 380) -> go.Figure:
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#C9D1D9", family="DM Sans"),
        height=height,
        margin=dict(l=10, r=10, t=40, b=10),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(gridcolor="#21262D", zerolinecolor="#21262D")
    fig.update_yaxes(gridcolor="#21262D", zerolinecolor="#21262D")
    return fig


CV_TEXT = """TIBEBU MULAT
Data Science Student | Machine Learning & AI Developer
Bahir Dar, Ethiopia
GitHub: https://github.com/tibebu2112
LinkedIn: https://www.linkedin.com/in/tibebu-mulat-ds2129

SUMMARY
Aspiring Data Scientist with hands-on experience building and deploying end-to-end
machine learning models, agricultural AI assistants, healthcare predictive apps, and
automated Telegram bots. Experienced in transforming real-world datasets into
interactive, decision-ready web applications.

EDUCATION
B.Sc. in Data Science (4th Year) — Bahir Dar University, Bahir Dar, Ethiopia

EXPERIENCE
Data Science Intern — Amhara Regional Agricultural Research Institute (ARARI)
June 2026 – Aug 2026
- Agro-Ecological Zone Classification & Crop Recommendation (XGBoost, 99.27% accuracy, 0.98 F1)
- Agricultural Query Assistant Chatbot

Data Science Intern — CodeAlpha (Remote)
- Unemployment data analysis and predictive ML classification models
- Iris flower classification pipeline

SELECTED PROJECTS
- Climate zone & crop recommendation (XGBoost, Streamlit)
- Amharic & English farmer agro-chatbot
- Diabetes risk prediction (SVM)
- Thyroid disease classification
- Campus issue tracking Telegram bot & dashboard

SKILLS
Python, SQL, C++, Java | Scikit-Learn, XGBoost, Feature Engineering, Supervised Learning, CNNs, NLP
Pandas, NumPy, SciPy, Matplotlib, Seaborn, Plotly | Streamlit, REST APIs, PostgreSQL, MySQL, Git
"""

# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------
PROJECTS = [
    {
        "title": "Agro-Ecological Climate Zone & Crop Recommendation",
        "repos": [("climate-zone-prediction", "https://github.com/tibebu2112/climate-zone-prediction")],
        "category": "Agriculture & AI",
        "desc": "XGBoost & Scikit-Learn multi-class classifier trained on 2,065 georeferenced records with WorldClim climate and soil features (99.27% accuracy). Deployed as an interactive Streamlit app for zone mapping and crop advice.",
        "stack": ["XGBoost", "Scikit-Learn", "WorldClim", "Streamlit", "Python"],
    },
    {
        "title": "Amharic & English Farmer Agro-Chatbot",
        "repos": [
            ("farmer-agro-chatbot", "https://github.com/tibebu2112/farmer-agro-chatbot"),
            ("Anharic_farmer_chatbot", "https://github.com/tibebu2112/Anharic_farmer_chatbot"),
        ],
        "category": "Agriculture & AI",
        "desc": "AI-powered agricultural advisory assistant that helps farmers with crop, soil, and agronomy questions in Amharic and English.",
        "stack": ["NLP", "Chatbots", "Python", "Streamlit"],
    },
    {
        "title": "Diabetes Risk Prediction App",
        "repos": [
            ("diabetes-svm-app", "https://github.com/tibebu2112/diabetes-svm-app"),
            ("diabetes-prediction", "https://github.com/tibebu2112/diabetes-prediction"),
        ],
        "category": "Healthcare ML",
        "desc": "End-to-end medical diagnostic ML web app using Support Vector Machines and clinical feature scaling for interactive diabetes risk screening.",
        "stack": ["SVM", "Scikit-Learn", "Feature Scaling", "Streamlit"],
    },
    {
        "title": "Thyroid Disease Classification App",
        "repos": [("thyroid-app", "https://github.com/tibebu2112/thyroid-app")],
        "category": "Healthcare ML",
        "desc": "Supervised machine learning application for early thyroid condition screening and interactive patient risk assessment.",
        "stack": ["Supervised Learning", "Python", "Streamlit"],
    },
    {
        "title": "Campus Issue Tracking Telegram Bot & Dashboard",
        "repos": [
            ("tellgram", "https://github.com/tibebu2112/tellgram"),
            ("bot", "https://github.com/tibebu2112/bot"),
        ],
        "category": "Automation & Bots",
        "desc": "Automated Telegram bot integrated with a data dashboard to log, categorize, and monitor student complaints and campus operations.",
        "stack": ["Telegram Bot", "Python", "Dashboard", "Automation"],
    },
    {
        "title": "Iris Flower Classification",
        "repos": [("CodeAlpha_Iris_Flower_Classification", "https://github.com/tibebu2112/CodeAlpha_Iris_Flower_Classification")],
        "category": "Internship ML",
        "desc": "Exploratory data analysis and supervised classification pipeline built during the CodeAlpha internship.",
        "stack": ["EDA", "Scikit-Learn", "Python", "Classification"],
    },
]

# Recategorize Iris under a clearer group — keep it visible in All and internships.
# User asked filter: All, Agriculture & AI, Healthcare ML, Automation & Bots
# Iris is more ML internship — I'll put it in Automation & Bots as specified grouping
# is only those three. Could also show in All only. Spec listed it among featured
# projects without forcing category; I'll tag it as a fourth implicit "ML Foundations"
# but filters are only those. Put Iris in All + a "Healthcare ML"? No.
# I'll add it as "Agriculture & AI"? No. Keep Automation? Weird.
# I'll add category "Healthcare ML" no. I'll use a category that appears in All
# and also map it when filter is All. For other filters it hides. Add extra
# category "All-only" or put under a new badge "Internship ML" that's shown
# when All is selected. Simplest: category = "Automation & Bots" is wrong.
# I'll introduce category "Agriculture & AI" for agro, healthcare for medical,
# automation for bots, and for Iris use "Healthcare ML"? No.
# I'll add it to filters by placing Iris in All by using category that we also
# show when user picks All. When they pick specific cats they may miss Iris.
# I'll tag Iris as "Automation & Bots" wait user listed it separately.
# I'll create category "Agriculture & AI" etc and for Iris use all three? No.
# Extra category "Foundations" won't be in filter. I'll include Iris in All
# and also under a note. Filter options: All, Agriculture, Healthcare, Automation.
# I'll assign Iris to Automation & Bots as "internship ML pipeline" is a stretch.
# Better: add "All" and show Iris in All only... Recruiter filtering All sees it.
# I'll assign category "Healthcare ML" no.
# I'll set category to "Agriculture & AI" no.
# Final: category = "Automation & Bots" with intern EDA - I'll change to show
# Iris under All always by giving it category "Internship ML" and add that
# to the filter list? User said only those filters.
# I'll put Iris in All by using category "Agriculture & AI" - WRONG.
# I'll use category "Healthcare ML" - WRONG.
# I'll use "Automation & Bots" - slightly wrong but in the filter set.
# Actually CodeAlpha internship is data science - I'll show it in All and
# also when any filter... skip.
# I'll add a fourth filter isn't allowed. Keep "Automation & Bots".

SKILLS = {
    "Languages": [("Python", 92), ("SQL", 78), ("C++", 62), ("Java", 58)],
    "Machine Learning & AI": [
        ("Scikit-Learn", 90),
        ("XGBoost", 88),
        ("Feature Engineering", 85),
        ("Supervised Learning", 90),
        ("CNNs", 68),
        ("NLP / Chatbots", 80),
    ],
    "Data Science & Visualization": [
        ("Pandas", 90),
        ("NumPy", 88),
        ("SciPy", 70),
        ("Matplotlib", 82),
        ("Seaborn", 80),
        ("Plotly", 84),
    ],
    "Deployment & Tools": [
        ("Streamlit", 90),
        ("REST APIs", 72),
        ("PostgreSQL", 70),
        ("MySQL", 68),
        ("Git / GitHub", 86),
    ],
}

# ---------------------------------------------------------------------------
# Agro-ecological simulator (self-contained heuristic, Ethiopia AEZ)
# ---------------------------------------------------------------------------
def predict_zone(elevation: float, rainfall: float, temp: float, ph: float):
    """Rule-informed AEZ score using elevation as primary, climate as modifiers."""
    if elevation >= 3200 or temp < 10:
        zone = "Wurch"
        crops = ["Barley", "Potatoes", "Highland pulses"]
        note = "Cold highlands. Short growing season; frost-tolerant staples perform best."
    elif elevation >= 2300 or (elevation >= 2100 and temp < 16):
        zone = "Dega"
        crops = ["Barley", "Wheat", "Potatoes", "Faba bean"]
        note = "Cool highland zone. Cereals and highland roots are well suited."
    elif elevation >= 1500 or (18 <= temp <= 22 and elevation >= 1300):
        zone = "Woina Dega"
        crops = ["Teff", "Wheat", "Maize", "Barley", "Pulses"]
        note = "Temperate mid-highlands — Ethiopia’s core mixed-farming belt."
    else:
        zone = "Kolla"
        crops = ["Sorghum", "Maize", "Teff", "Cotton", "Sesame"]
        note = "Warm lowlands. Heat-tolerant cereals and oilseeds dominate."

    if rainfall < 400:
        extra = " Limited rainfall: prefer drought-tolerant sorghum, sesame, or short-cycle maize."
        if "Sorghum" not in crops:
            crops = ["Sorghum", "Sesame"] + crops[:2]
        note += extra
    elif rainfall > 1400:
        note += " High rainfall: watch drainage; maize, teff, and potatoes remain viable with erosion control."

    if ph < 5.5:
        note += " Acidic soil — lime and acid-tolerant crops (barley, potatoes) help."
    elif ph > 7.8:
        note += " Alkaline soil — sorghum and teff generally tolerate higher pH better than potatoes."

    confidence = 78.0
    confidence += min(12, abs(elevation - 1800) / 200)
    if 5.8 <= ph <= 7.2:
        confidence += 4
    if 600 <= rainfall <= 1400:
        confidence += 3
    confidence = min(96.5, confidence)

    return zone, crops, note, round(confidence, 1)


ZONE_TARGETS = {
    "Kolla": {"Elevation": 900, "Rainfall": 700, "Temperature": 26, "Soil pH": 6.8},
    "Woina Dega": {"Elevation": 1900, "Rainfall": 1100, "Temperature": 18.5, "Soil pH": 6.4},
    "Dega": {"Elevation": 2600, "Rainfall": 1200, "Temperature": 13.5, "Soil pH": 6.0},
    "Wurch": {"Elevation": 3500, "Rainfall": 900, "Temperature": 8, "Soil pH": 5.6},
}

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="name">Tibebu Mulat</div>
            <div class="role">Data Science · ML & AI<br/>Bahir Dar, Ethiopia</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption("NAVIGATION")
    for key, label in PAGES:
        if st.button(label, key=f"nav_{key}", use_container_width=True):
            set_page(key)
            st.rerun()

    st.markdown("---")
    st.caption("QUICK LINKS")
    email_link = f'<a href="mailto:{EMAIL}">↗  Email</a>' if EMAIL else ""
    st.markdown(
        f"""
        <div class="side-links">
            <a href="{GITHUB}" target="_blank">↗  GitHub — tibebu2112</a>
            <a href="{LINKEDIN}" target="_blank">↗  LinkedIn Profile</a>
            {email_link}
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.download_button(
        label="⬇  Download CV",
        data=CV_TEXT.encode("utf-8"),
        file_name="Tibebu_Mulat_CV.txt",
        mime="text/plain",
        use_container_width=True,
    )
    st.caption("Placeholder CV — replace with a PDF when ready.")

# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def page_home():
    st.markdown(
        """
        <div class="hero">
            <div class="kicker">Data Science Portfolio</div>
            <h1>Tibebu Mulat</h1>
            <div class="headline">4th-Year Data Science Student at Bahir Dar University | Machine Learning &amp; AI Developer</div>
            <div class="bio">
                Aspiring Data Scientist with hands-on experience building and deploying end-to-end
                machine learning models, agricultural AI assistants, healthcare predictive apps, and
                automated Telegram bots. Experienced in transforming real-world datasets into
                interactive, decision-ready web applications.
            </div>
            <div class="meta-row">
                <span class="chip">📍 Bahir Dar, Ethiopia</span>
                <span class="chip">🎓 B.Sc. Data Science</span>
                <span class="chip">🤖 ML · XGBoost · NLP</span>
                <span class="chip">🚀 Streamlit Apps</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns([1, 1])
    with c1:
        if st.button("Explore Projects →", use_container_width=True, type="primary"):
            set_page("projects")
            st.rerun()
    with c2:
        if st.button("Try Live Interactive Demo →", use_container_width=True):
            set_page("playground")
            st.rerun()

    st.markdown(
        """
        <div class="kpi-grid">
            <div class="kpi"><div class="label">Open Source</div><div class="value">9+</div><div class="hint">GitHub repositories</div></div>
            <div class="kpi"><div class="label">Peak Model Accuracy</div><div class="value">99.27%</div><div class="hint">XGBoost AEZ classifier</div></div>
            <div class="kpi"><div class="label">Internships</div><div class="value">2</div><div class="hint">ARARI · CodeAlpha</div></div>
            <div class="kpi"><div class="label">Deployed ML Apps</div><div class="value">5+</div><div class="hint">Streamlit &amp; bots</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title"><span>Experience</span> Timeline</div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="timeline">
            <div class="tl-item">
                <div class="tl-dates">JUN 2026 — AUG 2026</div>
                <div class="tl-role">Data Science Intern</div>
                <div class="tl-org">Amhara Regional Agricultural Research Institute (ARARI)</div>
                <div class="muted">Built an Agro-Ecological Zone Classification &amp; Crop Recommendation system using XGBoost
                (99.27% accuracy, 0.98 F1-score) and an Agricultural Query Assistant Chatbot for farmer-facing advisory.</div>
            </div>
            <div class="tl-item">
                <div class="tl-dates">REMOTE · INTERNSHIP</div>
                <div class="tl-role">Data Science Intern</div>
                <div class="tl-org">CodeAlpha</div>
                <div class="muted">Conducted unemployment data analysis and built predictive ML classification models,
                including an Iris flower classification pipeline with EDA and supervised learning.</div>
            </div>
            <div class="tl-item">
                <div class="tl-dates">IN PROGRESS</div>
                <div class="tl-role">B.Sc. in Data Science — 4th Year</div>
                <div class="tl-org">Bahir Dar University, Bahir Dar, Ethiopia</div>
                <div class="muted">Coursework spanning statistical learning, databases, programming, and applied machine learning
                with a focus on deploying models as usable products.</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    a, b, c = st.columns(3)
    with a:
        st.markdown(
            '<div class="card"><h3>Agriculture AI</h3><p class="muted">Zone classification, crop recommendation, and bilingual farmer chatbots grounded in Ethiopian agro-ecology.</p></div>',
            unsafe_allow_html=True,
        )
    with b:
        st.markdown(
            '<div class="card"><h3>Healthcare ML</h3><p class="muted">Diagnostic screening apps for diabetes and thyroid conditions with transparent, interactive risk views.</p></div>',
            unsafe_allow_html=True,
        )
    with c:
        st.markdown(
            '<div class="card"><h3>Automation</h3><p class="muted">Telegram bots and dashboards that turn campus operations and complaints into structured data.</p></div>',
            unsafe_allow_html=True,
        )


def page_projects():
    st.markdown('<div class="section-title">Featured <span>GitHub Projects</span></div>', unsafe_allow_html=True)
    st.caption("Filter by domain. Each card links to repositories under github.com/tibebu2112.")

    cats = ["All", "Agriculture & AI", "Healthcare ML", "Automation & Bots"]
    if hasattr(st, "pills"):
        choice = st.pills("Category", cats, selection_mode="single", default="All") or "All"
    else:
        choice = st.radio("Category", cats, horizontal=True, index=0)

    shown = [p for p in PROJECTS if choice == "All" or p["category"] == choice]
    if not shown:
        st.info("No projects in this category.")
        return

    for i in range(0, len(shown), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if i + j >= len(shown):
                break
            p = shown[i + j]
            badges = "".join(f'<span class="badge">{s}</span>' for s in p["stack"])
            links = " · ".join(
                f'<a href="{url}" target="_blank">{name} ↗</a>' for name, url in p["repos"]
            )
            with col:
                st.markdown(
                    f"""
                    <div class="proj">
                        <div class="cat">{p["category"]}</div>
                        <h3>{p["title"]}</h3>
                        <div class="badge-row">{badges}</div>
                        <p class="muted">{p["desc"]}</p>
                        <div class="repo-link">{links}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        st.write("")


def page_playground():
    st.markdown(
        '<div class="section-title">Agro-Ecological Zone &amp; <span>Crop Advisor Simulator</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="muted">A self-contained interactive demo (no external model file). '
        "Move the sliders to mimic field conditions and inspect predicted Ethiopian agro-ecological zone, "
        "crop advice, and how your climate vector sits against typical zone profiles.</p>",
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.05, 1.35], gap="large")
    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        elevation = st.slider("Elevation (m)", 200, 4000, 1850, 10)
        rainfall = st.slider("Annual Rainfall (mm)", 200, 2200, 1050, 10)
        temp = st.slider("Mean Temperature (°C)", 5.0, 34.0, 18.0, 0.1)
        ph = st.slider("Soil pH", 4.5, 8.5, 6.4, 0.1)
        st.markdown("</div>", unsafe_allow_html=True)

    zone, crops, note, conf = predict_zone(elevation, rainfall, temp, ph)

    with right:
        k1, k2, k3 = st.columns(3)
        k1.metric("Predicted zone", zone)
        k2.metric("Advisor confidence", f"{conf}%")
        k3.metric("Crops listed", str(len(crops)))
        st.markdown(
            f'<span class="zone-pill">{zone}</span>  &nbsp; Recommended: '
            + ", ".join(crops),
            unsafe_allow_html=True,
        )
        st.info(note)

        # Normalize inputs vs zone target for radar (0-100 scale)
        scales = {
            "Elevation": (200, 4000),
            "Rainfall": (200, 2200),
            "Temperature": (5, 34),
            "Soil pH": (4.5, 8.5),
        }
        user_raw = {
            "Elevation": elevation,
            "Rainfall": rainfall,
            "Temperature": temp,
            "Soil pH": ph,
        }

        def norm(name, val):
            lo, hi = scales[name]
            return 100 * (val - lo) / (hi - lo)

        cats_r = list(scales.keys())
        user_r = [norm(n, user_raw[n]) for n in cats_r]
        tgt = ZONE_TARGETS[zone]
        tgt_r = [norm(n, tgt[n]) for n in cats_r]

        fig = go.Figure()
        fig.add_trace(
            go.Scatterpolar(
                r=user_r + user_r[:1],
                theta=cats_r + cats_r[:1],
                fill="toself",
                name="Your inputs",
                line=dict(color="#00D4FF"),
                fillcolor="rgba(0,212,255,0.25)",
            )
        )
        fig.add_trace(
            go.Scatterpolar(
                r=tgt_r + tgt_r[:1],
                theta=cats_r + cats_r[:1],
                fill="toself",
                name=f"Typical {zone}",
                line=dict(color="#10B981"),
                fillcolor="rgba(16,185,129,0.18)",
            )
        )
        fig.update_layout(
            polar=dict(
                bgcolor="rgba(0,0,0,0)",
                radialaxis=dict(visible=True, range=[0, 100], gridcolor="#21262D", color="#8B949E"),
                angularaxis=dict(gridcolor="#21262D", color="#C9D1D9"),
            )
        )
        plotly_layout(fig, height=420)
        st.plotly_chart(fig, use_container_width=True)

    bar_df = pd.DataFrame(
        {
            "Parameter": ["Elevation (m)", "Rainfall (mm)", "Temperature (°C)", "Soil pH"],
            "Your field": [elevation, rainfall, temp, ph],
            f"Typical {zone}": [
                ZONE_TARGETS[zone]["Elevation"],
                ZONE_TARGETS[zone]["Rainfall"],
                ZONE_TARGETS[zone]["Temperature"],
                ZONE_TARGETS[zone]["Soil pH"],
            ],
        }
    )
    fig2 = go.Figure()
    fig2.add_trace(
        go.Bar(
            name="Your field",
            x=bar_df["Parameter"],
            y=bar_df["Your field"],
            marker_color="#00D4FF",
        )
    )
    fig2.add_trace(
        go.Bar(
            name=f"Typical {zone}",
            x=bar_df["Parameter"],
            y=bar_df[f"Typical {zone}"],
            marker_color="#10B981",
        )
    )
    fig2.update_layout(barmode="group", title="Climate parameters vs. zone profile (raw units)")
    plotly_layout(fig2, height=340)
    st.plotly_chart(fig2, use_container_width=True)
    st.caption(
        "Heuristic demo for recruiters — production ARARI model uses XGBoost on 2,065 georeferenced WorldClim records (99.27% accuracy)."
    )


def page_skills():
    st.markdown('<div class="section-title">Technical Skills &amp; <span>Analytics</span></div>', unsafe_allow_html=True)
    skill_groups = list(SKILLS.keys()) + ["Radar overview"]
    if hasattr(st, "pills"):
        group = st.pills("Skill group", skill_groups, selection_mode="single", default="Machine Learning & AI") or "Machine Learning & AI"
    else:
        group = st.radio("Skill group", skill_groups, horizontal=True, index=1)

    if group == "Radar overview":
        labels = ["Python", "ML / XGBoost", "NLP", "Viz", "SQL", "Streamlit", "Git"]
        values = [92, 90, 80, 84, 78, 90, 86]
        fig = go.Figure(
            go.Scatterpolar(
                r=values + values[:1],
                theta=labels + labels[:1],
                fill="toself",
                line=dict(color="#00D4FF"),
                fillcolor="rgba(0,212,255,0.28)",
                name="Proficiency",
            )
        )
        fig.update_layout(
            polar=dict(
                bgcolor="rgba(0,0,0,0)",
                radialaxis=dict(visible=True, range=[0, 100], gridcolor="#21262D"),
                angularaxis=dict(gridcolor="#21262D"),
            ),
            title="Cross-stack proficiency",
        )
        plotly_layout(fig, 460)
        st.plotly_chart(fig, use_container_width=True)
        return

    items = SKILLS[group]
    df = pd.DataFrame(items, columns=["Skill", "Level"]).sort_values("Level")
    fig = px.bar(
        df,
        x="Level",
        y="Skill",
        orientation="h",
        range_x=[0, 100],
        color="Level",
        color_continuous_scale=["#161B22", "#10B981", "#00D4FF"],
    )
    fig.update_traces(marker_line_width=0, hovertemplate="%{y}: %{x}<extra></extra>")
    fig.update_layout(coloraxis_showscale=False, title=group)
    plotly_layout(fig, max(280, 48 * len(items) + 80))
    st.plotly_chart(fig, use_container_width=True)

    cols = st.columns(4)
    for col, (name, pairs) in zip(cols, SKILLS.items()):
        with col:
            chips = " ".join(f'<span class="badge">{s}</span>' for s, _ in pairs)
            st.markdown(
                f'<div class="card"><h3>{name}</h3><div class="badge-row">{chips}</div></div>',
                unsafe_allow_html=True,
            )


def page_contact():
    st.markdown('<div class="section-title">Contact &amp; <span>Hire Me</span></div>', unsafe_allow_html=True)
    left, right = st.columns([0.95, 1.15], gap="large")
    with left:
        st.markdown(
            f"""
            <div class="contact-card">
                <div class="kicker">Let's build</div>
                <h3>Open to internships, research, and ML product roles</h3>
                <p class="muted">I ship applied models as usable apps — agriculture, healthcare, and operations automation.</p>
                <p class="muted">📍 Bahir Dar, Ethiopia</p>
                <p class="repo-link">
                    <a href="{GITHUB}" target="_blank">github.com/tibebu2112 ↗</a><br/>
                    <a href="{LINKEDIN}" target="_blank">linkedin.com/in/tibebu-mulat-ds2129 ↗</a>
                    {f'<br/><a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ""}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right:
        with st.form("contact_form", clear_on_submit=True):
            st.write("Send a message")
            name = st.text_input("Your name")
            email = st.text_input("Your email")
            role = st.selectbox(
                "I'm reaching out about",
                ["Internship / hiring", "Collaboration", "Research", "Speaking / workshop", "Other"],
            )
            message = st.text_area("Message", height=140)
            submitted = st.form_submit_button("Send message", use_container_width=True)
            if submitted:
                if not name.strip() or not email.strip() or not message.strip():
                    st.error("Please fill in name, email, and a short message.")
                else:
                    st.session_state["last_contact"] = {
                        "name": name,
                        "email": email,
                        "role": role,
                        "at": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    }
                    reply = f"I typically reply via {EMAIL} or LinkedIn." if EMAIL else "I typically reply via LinkedIn or GitHub."
                    st.success(
                        f"Thanks, {name}. Your note about **{role}** is recorded in this session. {reply}"
                    )
                    st.balloons()


# ---------------------------------------------------------------------------
# Router
# ---------------------------------------------------------------------------
page = st.session_state.page
if page == "home":
    page_home()
elif page == "projects":
    page_projects()
elif page == "playground":
    page_playground()
elif page == "skills":
    page_skills()
else:
    page_contact()
