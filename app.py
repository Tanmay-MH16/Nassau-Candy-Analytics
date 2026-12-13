from pathlib import Path
import base64
import streamlit as st

# ==========================================
# PATHS AND BRAND COLORS
# ==========================================

BASE_DIR = Path(__file__).parent

DATA_PATH = BASE_DIR / "data" / "nassau_candy_cleaned.csv"
LOGO_PATH = BASE_DIR / "assets" / "nassau_candy_logo_transparent.png"

RED = "#A71930"
DARK_RED = "#651020"
GOLD = "#D5A642"
CREAM = "#FFF9ED"
DARK = "#251B1C"

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Nassau Candy | Analytics",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# LOGO
# ==========================================

def get_logo():
    if LOGO_PATH.exists():
        return base64.b64encode(
            LOGO_PATH.read_bytes()
        ).decode("utf-8")
    return None


logo = get_logo()

watermark = ""

if logo:
    watermark = f"""
    .stApp::before {{
        content: "";
        position: fixed;
        inset: 0;
        background-image: url("data:image/png;base64,{logo}");
        background-repeat: no-repeat;
        background-position: center;
        background-size: 450px;
        opacity: 0.035;
        filter: blur(2px);
        pointer-events: none;
        z-index: 0;
    }}
    """

# ==========================================
# GLOBAL DESIGN AND VISIBILITY
# ==========================================

st.markdown(f"""
<style>

/* MAIN BACKGROUND */

.stApp {{
    background: linear-gradient(
        135deg,
        #fffaf1,
        #fff4e5,
        #f8e9dc
    ) !important;
    color: {DARK} !important;
}}

/* KEEP CONTENT ABOVE WATERMARK */

[data-testid="stAppViewContainer"] {{
    position: relative;
}}

[data-testid="stMain"] {{
    position: relative;
    z-index: 1;
}}

{watermark}

/* MAIN CONTENT */

.main .block-container {{
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}}

/* GLOBAL TEXT VISIBILITY */

.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp small,
.stApp .stMarkdown {{
    color: {DARK};
}}

.stApp [data-testid="stCaptionContainer"] {{
    color: #51413D !important;
    font-size: 0.9rem !important;
    font-weight: 500 !important;
}}

/* SIDEBAR */

[data-testid="stSidebar"] {{
    background: linear-gradient(
        180deg,
        #651020,
        #A71930
    ) !important;
    border-right: 2px solid {GOLD};
}}

[data-testid="stSidebar"] * {{
    color: #fff9ed !important;
}}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{
    color: #F3D990 !important;
    font-size: 0.9rem !important;
}}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{
    color: #fff9ed !important;
}}

[data-testid="stSidebar"] a {{
    font-size: 1rem !important;
    font-weight: 650 !important;
}}

/* HEADER - KEEP STREAMLIT CONTROLS VISIBLE */

[data-testid="stHeader"] {{
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    background: rgba(255,249,237,0.96) !important;
    z-index: 999990 !important;
}}

[data-testid="stToolbar"] {{
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    z-index: 999999 !important;
}}

[data-testid="stToolbar"] button,
[data-testid="stHeader"] button {{
    visibility: visible !important;
    opacity: 1 !important;
    color: {DARK_RED} !important;
}}

[data-testid="stToolbar"] svg,
[data-testid="stHeader"] svg {{
    fill: {DARK_RED} !important;
    color: {DARK_RED} !important;
    stroke: {DARK_RED} !important;
}}

/* DEPLOY AND MENU CONTROLS */

[data-testid="stDeployButton"],
[data-testid="stMainMenu"],
[data-testid="stStatusWidget"] {{
    visibility: visible !important;
    opacity: 1 !important;
}}

[data-testid="stDeployButton"] button,
[data-testid="stMainMenu"] button {{
    color: {DARK_RED} !important;
    font-weight: 700 !important;
}}

/* HEADINGS */

h1, h2, h3 {{
    color: {DARK_RED} !important;
    font-weight: 800 !important;
}}

h4, h5, h6 {{
    color: {DARK_RED} !important;
    font-weight: 750 !important;
}}

/* HERO SECTION */

.hero {{
    background: linear-gradient(
        120deg,
        #651020,
        #A71930,
        #B94A3D
    );
    border: 1px solid {GOLD};
    border-radius: 20px;
    padding: 28px;
    margin-bottom: 25px;
    color: white !important;
    box-shadow: 0 8px 28px rgba(101,16,32,.16);
}}

.hero h1 {{
    color: white !important;
    margin: 0;
}}

.hero p {{
    color: #fff1d2 !important;
    margin-bottom: 0;
    font-size: 1rem !important;
}}

/* KPI CARDS */

.kpi {{
    background: rgba(255,255,255,.96);
    border: 1px solid #ead6b2;
    border-left: 5px solid {GOLD};
    border-radius: 15px;
    padding: 18px;
    min-height: 120px;
    box-shadow: 0 5px 18px rgba(80,35,20,.07);
    transition: .25s ease;
}}

.kpi:hover {{
    transform: translateY(-4px);
}}

.kpi-label {{
    font-size: 14px;
    font-weight: 750;
    color: #625047 !important;
    text-transform: uppercase;
    letter-spacing: 1px;
}}

.kpi-value {{
    font-size: 26px;
    font-weight: 850;
    color: {DARK_RED} !important;
    margin-top: 10px;
}}

/* SECTION HEADINGS */

.section-heading {{
    color: {DARK_RED} !important;
    font-size: 21px;
    font-weight: 800;
    border-bottom: 2px solid {GOLD};
    padding-bottom: 9px;
    margin: 25px 0 15px;
}}

/* BUTTONS */

div.stButton > button {{
    background: {RED} !important;
    color: white !important;
    border: 1px solid {GOLD} !important;
    border-radius: 9px;
    font-weight: 700;
}}

div.stButton > button:hover {{
    background: {DARK_RED} !important;
    color: white !important;
}}

/* INPUTS AND FILTERS */

.stSelectbox label,
.stMultiSelect label,
.stDateInput label,
.stTextInput label,
.stNumberInput label {{
    color: {DARK_RED} !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
}}

[data-baseweb="select"] *,
[data-baseweb="input"] *,
[data-baseweb="popover"] * {{
    color: {DARK} !important;
}}


/* DATAFRAME TOOLBAR ICON VISIBILITY */
[data-testid="stElementToolbar"],
[data-testid="stElementToolbar"] *,
[data-testid="stDataFrame"] [role="toolbar"],
[data-testid="stDataFrame"] [role="toolbar"] * {{
    visibility: visible !important;
    opacity: 1 !important;
}}

[data-testid="stElementToolbar"] button,
[data-testid="stDataFrame"] [role="toolbar"] button {{
    background: #FFF9ED !important;
    color: #651020 !important;
    border: 1px solid #D5A642 !important;
}}

[data-testid="stElementToolbar"] svg,
[data-testid="stDataFrame"] [role="toolbar"] svg {{
    color: #651020 !important;
    fill: #651020 !important;
    stroke: #651020 !important;
    opacity: 1 !important;
}}

/* Keep Streamlit's dataframe action icons legible on the cream theme */
[data-testid="stDataFrame"] button svg,
[data-testid="stDataFrame"] [data-testid*="Toolbar"] svg {{
    color: #651020 !important;
    fill: #651020 !important;
    stroke: #651020 !important;
}}

/* DATAFRAMES */

[data-testid="stDataFrame"] {{
    border: 1px solid #ead6b2;
    border-radius: 10px;
}}

/* DIVIDERS */

hr {{
    border-color: #D5A642 !important;
}}

/* RESPONSIVE */

@media (max-width: 768px) {{
    .main .block-container {{
        padding-top: 1rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }}

    .hero {{
        padding: 20px;
    }}

    .hero h1 {{
        font-size: 1.7rem !important;
    }}
}}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR BRANDING
# ==========================================

with st.sidebar:

    if LOGO_PATH.exists():
        st.image(str(LOGO_PATH), width=180)
    else:
        st.markdown("## 🍬 NASSAU CANDY")

    st.markdown(
        """
        <p style="
            color:#F3D990 !important;
            font-size:14px;
            font-weight:800;
            letter-spacing:2px;
        ">
        BUSINESS INTELLIGENCE
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("Nassau Candy Analytics")
    st.caption("Data Analyst Internship Project")

# ==========================================
# HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🍬 Nassau Candy</h1>
    <p>
        Turning business data into meaningful decisions.
        Explore products, sales, customers and regional performance.
    </p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# MULTIPAGE NAVIGATION
# ==========================================

pages = [
    st.Page(
        "pages/1_Executive_Overview.py",
        title="Executive Overview",
        icon="🏠",
        default=True
    ),

    st.Page(
        "pages/2_Product_Intelligence.py",
        title="Product Intelligence",
        icon="🍫"
    ),

    st.Page(
        "pages/3_Regional_Analysis.py",
        title="Regional Analysis",
        icon="🌍"
    ),

    st.Page(
        "pages/4_sales_trends.py",
        title="Sales Trends",
        icon="📈"
    ),

    st.Page(
        "pages/5_Data_Explorer.py",
        title="Data Explorer",
        icon="📋"
    )
]

navigation = st.navigation(
    pages,
    position="sidebar"
)

navigation.run()