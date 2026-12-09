import streamlit as st

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Government Schemes | AgriSmart Karnataka",
    page_icon="🏛️",
    layout="wide"
)
# ==========================================
# NEW PROFESSIONAL BACKGROUND AND CARD DESIGN
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #F5F7F2;
}

/* Main content */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

/* Page heading */
.scheme-header {
    background: linear-gradient(120deg, #164B35, #278653);
    padding: 32px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 5px 16px rgba(20, 75, 45, 0.12);
}

.scheme-header h1 {
    color: #FFFFFF;
    font-size: 32px;
}

.scheme-header p {
    color: #E7F5EA;
    font-size: 16px;
}

/* Scheme cards */
.scheme-card {
    background: #FFFFFF;
    border: 1px solid #DDE8DD;
    border-left: 5px solid #38875B;
    border-radius: 15px;
    padding: 21px;
    min-height: 340px;
    margin-bottom: 20px;
    box-shadow: 0 4px 14px rgba(30, 65, 40, 0.07);
    transition: 0.2s ease;
}

.scheme-card:hover {
    border-left: 5px solid #176B3A;
    box-shadow: 0 7px 20px rgba(30, 65, 40, 0.13);
    transform: translateY(-3px);
}

.scheme-card h3 {
    color: #176B3A;
    font-size: 19px;
    min-height: 48px;
    margin-bottom: 12px;
}

.scheme-card p {
    color: #38483D;
    font-size: 13px;
    line-height: 1.6;
}

.scheme-card .category {
    display: inline-block;
    background: #E8F2E8;
    color: #176B3A;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: bold;
    margin-bottom: 12px;
}

.scheme-card .scheme-link {
    display: inline-block;
    margin-top: 8px;
    color: #176B3A;
    font-weight: bold;
    text-decoration: none;
}

.scheme-card .scheme-link:hover {
    color: #0B4928;
    text-decoration: underline;
}

/* Section headings */
h2, h3 {
    color: #245C3B;
}

/* Input boxes */
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border-color: #D5E2D5;
    border-radius: 9px;
}

/* Buttons */
div.stButton > button,
div.stLinkButton > a {
    background-color: #247448;
    color: white;
    border: none;
    border-radius: 9px;
}

div.stButton > button:hover,
div.stLinkButton > a:hover {
    background-color: #165A35;
    color: white;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 17px;
    border-radius: 13px;
    border: 1px solid #DDE8DD;
}

/* Information boxes */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Footer */
.scheme-footer {
    color: #647568;
    text-align: center;
    padding: 18px;
}

</style>
""", unsafe_allow_html=True)
