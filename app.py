
import streamlit as st

st.set_page_config(
    page_title="AgriSmart Karnataka",
    page_icon="🌾",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background-color: #f4f8f1;
}
.hero {
    background: linear-gradient(120deg, #124b2b, #36834b);
    padding: 40px 30px;
    border-radius: 18px;
    color: white;
    text-align: center;
}
.hero h1 {
    font-size: 42px;
    color: white;
}
.hero p {
    font-size: 18px;
    color: white;
}
.feature {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #dce8d8;
    min-height: 180px;
}
.feature h3 {
    color: #216b35;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.title("🌾 AgriSmart Karnataka")
st.sidebar.write("Farmer Support Portal")

page = st.sidebar.radio(
    "Navigate",
    [
        "Home",
        "Crop Details",
        "Crop Prediction",
        "Farmer Guidance",
        "Weather Information",
        "Government Schemes",
        "Contact Support"
    ]
)

# ---------- HOME PAGE ----------
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🌾 AgriSmart Karnataka</h1>
        <h2>Smart Farming, Better Future</h2>
        <p>
        Your digital agricultural assistant.
        Get crop information, crop predictions,
        weather updates and expert farmer guidance.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Welcome to Agricultural Support Services")

    st.write("""
    AgriSmart Karnataka is a digital platform designed
    to support farmers by providing useful agricultural
    information and smart farming solutions in one place.
    """)

    st.divider()

    st.subheader("🌱 Explore Our Services")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature">
        <h3>🌾 Crop Details</h3>
        <p>Explore crop varieties, soil requirements,
        cultivation methods, seasons and harvesting details.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        if st.button("Explore Crop Details", use_container_width=True):
            st.session_state["page"] = "Crop Details"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="feature">
        <h3>🤖 Crop Prediction</h3>
        <p>Find suitable crops based on soil nutrients,
        temperature, humidity, rainfall and soil pH.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        if st.button("Predict Suitable Crop", use_container_width=True):
            st.session_state["page"] = "Crop Prediction"
            st.rerun()

    st.write("")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div class="feature">
        <h3>👨‍🌾 Farmer Guidance</h3>
        <p>Get information about fertilizers, irrigation,
        pest control and farming practices.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        if st.button("Get Farmer Guidance", use_container_width=True):
            st.session_state["page"] = "Farmer Guidance"
            st.rerun()

    with col4:
        st.markdown("""
        <div class="feature">
        <h3>🌦️ Weather Information</h3>
        <p>Check weather conditions, temperature,
        humidity and rainfall information.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        if st.button("Check Weather", use_container_width=True):
            st.session_state["page"] = "Weather Information"
            st.rerun()

    st.write("")
    st.divider()

    st.subheader("🏛️ Additional Farmer Services")

    a, b, c = st.columns(3)

    with a:
        st.info("Government Schemes\n\nFind farmer welfare schemes.")

    with b:
        st.info("Soil Information\n\nUnderstand soil health.")

    with c:
        st.info("Market Prices\n\nCheck agricultural market rates.")

    st.divider()

    st.success(
        "Our mission: Empower Karnataka farmers through "
        "technology and accessible agricultural information."
    )

    st.caption("© 2026 AgriSmart Karnataka | Farmer Support Portal")


# ---------- OTHER PAGES ----------
else:

    st.title("🌾 " + page)

    if page == "Crop Details":
        st.write("Explore information about different crops.")
        st.info("Connect your crop details module here.")

    elif page == "Crop Prediction":
        st.write("Get crop recommendations based on soil and climate.")
        st.info("Connect your trained machine learning model here.")

    elif page == "Farmer Guidance":
        st.write("Get farming guidance and cultivation suggestions.")
        st.info("Connect your farmer guidance module here.")

    elif page == "Weather Information":
        st.write("Check current weather and rainfall information.")
        st.info("Connect your live weather API here.")

    elif page == "Government Schemes":
        st.write("Explore agricultural government schemes.")
        st.markdown(
            "[Visit Karnataka Agriculture Department]"
            "(https://raitamitra.karnataka.gov.in/)"
        )

    elif page == "Contact Support":
        st.write("Agricultural support and farmer assistance.")
        st.markdown(
            "[Visit Karnataka Agriculture Department]"
            "(https://raitamitra.karnataka.gov.in/)"
        )

    if st.button("⬅ Back to Home"):
        st.session_state["page"] = "Home"
        st.rerun()
