

import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AgriSmart Karnataka",
    page_icon="🌾",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main page */
.stApp {
    background-color: #F2F6FA;
    color: #263445;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #14532D !important;
}

/* Paragraph text */
p {
    color: #263445 !important;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #102A43 !important;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Sidebar navigation */
[data-testid="stSidebarNav"] a {
    color: #FFFFFF !important;
    background-color: transparent !important;
    font-size: 16px !important;
    font-weight: 500 !important;
}

/* Sidebar hover */
[data-testid="stSidebarNav"] a:hover {
    background-color: #087E8B !important;
    color: #FFFFFF !important;
}

/* Selected sidebar page */
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background-color: #087E8B !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
}

/* Sidebar input */
[data-testid="stSidebar"] input {
    background-color: #FFFFFF !important;
    color: #102A43 !important;
}

/* Hero banner */
.hero {
    background: linear-gradient(120deg, #102A43, #087E8B);
    padding: 45px 25px;
    border-radius: 20px;
    text-align: center;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 45px;
}

.hero h2 {
    color: #B8F2E6 !important;
}

.hero p {
    color: #FFFFFF !important;
    font-size: 18px;
}

/* Feature cards */
.info-card {
    background: #FFFFFF !important;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #C9DDEB;
    min-height: 195px;
    margin-bottom: 15px;
    box-shadow: 0 4px 12px rgba(16,42,67,0.08);
}

.info-card h3 {
    color: #087E8B !important;
}

.info-card p {
    color: #34495E !important;
    font-size: 15px;
    line-height: 1.6;
}

/* Benefits cards */
.benefit-card {
    background: #FFFFFF !important;
    padding: 25px;
    border-radius: 15px;
    min-height: 150px;
    border: 1px solid #C9DDEB;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    text-align: center;
}

.benefit-card h3 {
    color: #087E8B !important;
    font-size: 21px;
}

.benefit-card p {
    color: #263445 !important;
    font-size: 16px;
    line-height: 1.6;
}

/* Footer */
.footer {
    background: #102A43;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}

.footer h2 {
    color: #FFFFFF !important;
}

.footer p {
    color: #B8F2E6 !important;
}

/* Links */
a {
    color: #008B8B !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">

<h1>🌾 AgriSmart Karnataka</h1>

<h2>Smart Farming, Better Future</h2>

<p>
A Digital Agricultural Support System
for Karnataka Farmers
</p>

<p>
Empowering Farmers Through Technology
and Smart Agricultural Solutions.
</p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# FARM IMAGE
# ==========================================

st.write("")

st.image(
    "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1400",
    use_container_width=True
)


# ==========================================
# ABOUT PROJECT
# ==========================================

st.markdown("""
<h2>🌱 About Our Project</h2>

<p style="font-size:17px;">
AgriSmart Karnataka is a digital agricultural support
platform developed to help farmers access important
farming information through modern technology.
</p>

<p style="font-size:17px;">
The platform provides crop details, crop prediction,
farmer guidance, weather information, government schemes
and farmer contact support in one place.
It helps farmers improve their agricultural knowledge
and make better farming decisions.
</p>
""", unsafe_allow_html=True)


st.divider()


# ==========================================
# MAIN PROJECT FEATURES
# ==========================================

st.markdown("""
<h2 style="text-align:center;color:#087E8B;">
🌿 Our Main Features
</h2>
""", unsafe_allow_html=True)


# FIRST ROW

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="info-card">

    <h3>🌾 Crop Details</h3>

    <p>
    Provides information about different agricultural crops,
    including crop varieties, soil requirements, suitable
    seasons, cultivation methods, irrigation and harvesting.
    </p>

    </div>
    """, unsafe_allow_html=True)


with col2:

    st.markdown("""
    <div class="info-card">

    <h3>🤖 Crop Prediction</h3>

    <p>
    Helps farmers identify suitable crops based on soil
    nutrients such as Nitrogen, Phosphorus, Potassium,
    soil pH, temperature, humidity and rainfall using
    crop prediction technology.
    </p>

    </div>
    """, unsafe_allow_html=True)


# SECOND ROW

col3, col4 = st.columns(2)

with col3:

    st.markdown("""
    <div class="info-card">

    <h3>👨‍🌾 Farmer Guidance</h3>

    <p>
    Provides useful farming guidance about soil preparation,
    fertilizer management, irrigation, pest control,
    disease management and modern agricultural practices.
    </p>

    </div>
    """, unsafe_allow_html=True)


with col4:

    st.markdown("""
    <div class="info-card">

    <h3>🌦️ Weather Information</h3>

    <p>
    Provides weather information such as temperature,
    humidity, rainfall and wind speed. Helps farmers
    understand weather conditions and plan agricultural
    activities.
    </p>

    </div>
    """, unsafe_allow_html=True)


# THIRD ROW

col5, col6 = st.columns(2)

with col5:

    st.markdown("""
    <div class="info-card">

    <h3>🏛️ Government Schemes</h3>

    <p>
    Provides information about agricultural government
    schemes, farmer subsidies, crop insurance, financial
    assistance and farmer welfare programmes.
    </p>

    </div>
    """, unsafe_allow_html=True)


with col6:

    st.markdown("""
    <div class="info-card">

    <h3>☎️ Farmer Contact Support</h3>

    <p>
    Helps farmers find agricultural department contacts,
    support services and assistance for farming-related
    problems and agricultural queries.
    </p>

    </div>
    """, unsafe_allow_html=True)


st.divider()


# ==========================================
# PROJECT OBJECTIVES
# ==========================================

st.markdown("""
<h2>🎯 Project Objectives</h2>
""", unsafe_allow_html=True)

objectives = [
    "Provide useful agricultural information to farmers.",
    "Recommend suitable crops based on soil and climate conditions.",
    "Improve agricultural knowledge and farming decisions.",
    "Provide weather information for agricultural planning.",
    "Create awareness about government agricultural schemes.",
    "Connect farmers with agricultural support services."
]

for objective in objectives:

    st.markdown(
        f"<p style='font-size:17px;color:#263445;'>"
        f"✔️ {objective}</p>",
        unsafe_allow_html=True
    )


st.divider()


# ==========================================
# PROJECT BENEFITS
# ==========================================

st.markdown("""
<h2 style="text-align:center;color:#087E8B;">
🌱 Benefits of AgriSmart Karnataka
</h2>
""", unsafe_allow_html=True)


c1, c2, c3 = st.columns(3)

with c1:

    st.markdown("""
    <div class="benefit-card">

        <h3>🌾 Easy Access</h3>

        <p>
        Agricultural information available
        in one platform.
        </p>

    </div>
    """, unsafe_allow_html=True)


with c2:

    st.markdown("""
    <div class="benefit-card">

        <h3>🤖 Smart Decisions</h3>

        <p>
        Helps farmers make better crop
        and farming decisions.
        </p>

    </div>
    """, unsafe_allow_html=True)


with c3:

    st.markdown("""
    <div class="benefit-card">

        <h3>👨‍🌾 Farmer Support</h3>

        <p>
        Provides useful agricultural
        resources and assistance.
        </p>

    </div>
    """, unsafe_allow_html=True)


st.write("")
st.divider()


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">

<h2>🌾 AgriSmart Karnataka</h2>

<p>Smart Farming | Better Agriculture | Better Future</p>

<p>Empowering Farmers Through Technology</p>

</div>
""", unsafe_allow_html=True)

# ==========================================
# PROJECT BENEFITS
# ==========================================
import streamlit as st

st.set_page_config(
    page_title="AgriSmart Karnataka",
    page_icon="🌾",
    layout="wide"
)
st.markdown("""
<h2 style="text-align:center; color:#087E8B;">
🌱 Benefits of AgriSmart Karnataka
</h2>
""", unsafe_allow_html=True)

# Benefits card styling
st.markdown("""
<style>

.benefit-box {
    background-color: #FFFFFF;
    padding: 28px 18px;
    border-radius: 16px;
    min-height: 190px;
    border: 1px solid #C9DDEB;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    text-align: center;
}

.benefit-title {
    color: #087E8B !important;
    font-size: 21px;
    font-weight: bold;
    margin-bottom: 20px;
}

.benefit-description {
    color: #263445 !important;
    font-size: 16px;
    line-height: 1.7;
}

</style>
""", unsafe_allow_html=True)


c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="benefit-box">
        <div class="benefit-title">
            🌾 Easy Access
        </div>
        <div class="benefit-description">
            Agricultural information available
            in one platform.
        </div>
    </div>
    """, unsafe_allow_html=True)


with c2:
    st.markdown("""
    <div class="benefit-box">
        <div class="benefit-title">
            🤖 Smart Decisions
        </div>
        <div class="benefit-description">
            Helps farmers make better crop
            and farming decisions.
        </div>
    </div>
    """, unsafe_allow_html=True)


with c3:
    st.markdown("""
    <div class="benefit-box">
        <div class="benefit-title">
            👨‍🌾 Farmer Support
        </div>
        <div class="benefit-description">
            Provides useful agricultural
            resources and assistance.
        </div>
    </div>
    """, unsafe_allow_html=True)


st.write("")
st.divider()
