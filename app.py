
import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AgriSmart Karnataka",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F2F6FA;
    color: #263445;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #17365D !important;
}

/* Paragraph text */
p, label, .stMarkdown {
    color: #263445;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #102A43;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #102A43, #087E8B);
    padding: 45px 25px;
    border-radius: 20px;
    text-align: center;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 42px;
}

.hero h2 {
    color: #B8F2E6 !important;
}

.hero p {
    color: #FFFFFF !important;
    font-size: 18px;
}

/* Feature cards */
.feature {
    background-color: #FFFFFF;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #C9DDEB;
    min-height: 175px;
    box-shadow: 0px 3px 12px rgba(16,42,67,0.08);
}

.feature h3 {
    color: #087E8B !important;
}

.feature p {
    color: #455A64 !important;
}

/* Buttons */
.stButton button {
    background-color: #087E8B;
    color: #FFFFFF !important;
    border-radius: 10px;
    border: none;
    font-weight: bold;
    padding: 10px;
}

.stButton button:hover {
    background-color: #102A43;
    color: #FFFFFF !important;
}

/* Input boxes */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #FFFFFF;
    color: #263445;
    border-radius: 8px;
}

/* Footer */
.footer {
    background-color: #102A43;
    color: #FFFFFF;
    text-align: center;
    padding: 20px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

if "page" not in st.session_state:
    st.session_state.page = "Home"

pages = [
    "Home",
    "Crop Details",
    "Crop Prediction",
    "Farmer Guidance",
    "Weather Information",
    "Government Schemes",
    "Farmer Contact Support"
]

st.sidebar.title("🌿 AgriSmart Karnataka")
st.sidebar.write("Smart Agriculture Portal")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    pages,
    index=pages.index(st.session_state.page),
    key="navigation"
)

st.session_state.page = page

st.sidebar.divider()
st.sidebar.success("Supporting Karnataka Farmers")


# ---------------- HOME PAGE ----------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🌾 AgriSmart Karnataka</h1>
        <h2>Smart Farming, Better Future</h2>
        <p>Your Digital Agricultural Assistant</p>
        <p>
        Discover crop information, predict suitable crops,
        receive farmer guidance and access live weather updates.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.header("👋 Welcome to AgriSmart Karnataka")

    st.write("""
    AgriSmart Karnataka is a digital agricultural support
    platform designed to help farmers access important
    farming information through modern technology.

    Our platform provides crop details, crop prediction,
    farmer guidance, weather information, government schemes
    and farmer contact support in one place.
    """)

    st.divider()

    st.header("🌱 Explore Our Services")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature">
            <h3>🌾 Crop Details</h3>
            <p>Explore crop varieties, soil requirements,
            growing seasons, cultivation methods
            and harvesting information.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Explore Crop Details", use_container_width=True):
            st.session_state.page = "Crop Details"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="feature">
            <h3>🤖 Crop Prediction</h3>
            <p>Find suitable crops using soil nutrients,
            temperature, humidity, rainfall
            and soil pH.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Predict Suitable Crop", use_container_width=True):
            st.session_state.page = "Crop Prediction"
            st.rerun()

    st.write("")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div class="feature">
            <h3>👨‍🌾 Farmer Guidance</h3>
            <p>Get information about fertilizers,
            irrigation, pest control and
            modern farming techniques.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Get Farmer Guidance", use_container_width=True):
            st.session_state.page = "Farmer Guidance"
            st.rerun()

    with col4:
        st.markdown("""
        <div class="feature">
            <h3>🌦️ Weather Information</h3>
            <p>Check temperature, humidity,
            rainfall, wind speed and
            weather forecasts.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Check Weather", use_container_width=True):
            st.session_state.page = "Weather Information"
            st.rerun()

    st.write("")

    col5, col6 = st.columns(2)

    with col5:
        st.markdown("""
        <div class="feature">
            <h3>🏛️ Government Schemes</h3>
            <p>Explore agricultural schemes,
            farmer subsidies, crop insurance
            and government benefits.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("View Government Schemes", use_container_width=True):
            st.session_state.page = "Government Schemes"
            st.rerun()

    with col6:
        st.markdown("""
        <div class="feature">
            <h3>☎️ Farmer Contact Support</h3>
            <p>Find agricultural department
            contacts and farmer assistance
            information.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Contact Support", use_container_width=True):
            st.session_state.page = "Farmer Contact Support"
            st.rerun()

    st.divider()

    st.markdown("""
    <div class="footer">
        🌿 Empowering Farmers Through Technology
        <br><br>
        AgriSmart Karnataka | Agricultural Support Services
    </div>
    """, unsafe_allow_html=True)


# ---------------- CROP DETAILS ----------------

elif page == "Crop Details":

    st.title("🌾 Crop Details")

    crop_data = {
        "Rice": "Suitable soil: Clayey and loamy soil. Requires sufficient water.",
        "Ragi": "Suitable soil: Red and loamy soil. Drought-tolerant crop.",
        "Maize": "Suitable soil: Well-drained loamy soil.",
        "Sugarcane": "Requires warm climate and sufficient irrigation.",
        "Arecanut": "Requires humid climate and well-drained soil.",
        "Coconut": "Requires warm weather and adequate moisture.",
        "Cotton": "Grows well in suitable black soil.",
        "Groundnut": "Suitable for sandy loam and well-drained soil.",
        "Turmeric": "Requires warm, humid conditions.",
        "Tomato": "Requires fertile, well-drained soil and sunlight."
    }

    crop = st.selectbox("Select a Crop", list(crop_data.keys()))

    st.success(f"Selected Crop: {crop}")
    st.subheader("Crop Information")
    st.write(crop_data[crop])


# ---------------- CROP PREDICTION ----------------

elif page == "Crop Prediction":

    st.title("🤖 Crop Prediction")

    st.write("Enter soil and climate information.")

    col1, col2 = st.columns(2)

    with col1:
        n = st.number_input("Nitrogen (N)", 0, 200, 50)
        p = st.number_input("Phosphorus (P)", 0, 200, 40)
        k = st.number_input("Potassium (K)", 0, 200, 40)

    with col2:
        temp = st.number_input("Temperature (°C)", 0.0, 60.0, 25.0)
        humidity = st.number_input("Humidity (%)", 0.0, 100.0, 70.0)
        ph = st.number_input("Soil pH", 0.0, 14.0, 6.5)
        rainfall = st.number_input("Rainfall (mm)", 0.0, 500.0, 100.0)

    if st.button("Predict Crop"):

        if rainfall < 50 and humidity < 40:
            result = "Ragi or other drought-tolerant crops may be considered."
        elif rainfall > 150 and humidity > 70:
            result = "Rice may be considered if soil and season are suitable."
        elif temp > 25 and rainfall > 80:
            result = "Maize may be considered if other conditions are suitable."
        else:
            result = "More detailed local soil and climate assessment is required."

        st.success(result)
        st.warning("Sample rule-based result. Connect a trained ML model for actual crop prediction.")


# ---------------- FARMER GUIDANCE ----------------

elif page == "Farmer Guidance":

    st.title("👨‍🌾 Farmer Guidance")

    guidance = {
        "Soil Preparation":
            "Prepare the land, remove weeds and conduct soil testing.",
        "Fertilizer Management":
            "Apply fertilizers according to soil test results and crop needs.",
        "Irrigation Management":
            "Use appropriate irrigation methods and avoid excess watering.",
        "Pest Management":
            "Monitor crops and use integrated pest management methods.",
        "Organic Farming":
            "Use compost and suitable biological farming methods.",
        "Disease Management":
            "Identify symptoms early and seek local agricultural expert advice."
    }

    for topic, details in guidance.items():
        with st.expander(topic):
            st.write(details)


# ---------------- WEATHER INFORMATION ----------------

elif page == "Weather Information":

    st.title("🌦️ Weather Information")

    st.write("Enter the coordinates of your farming location.")

    col1, col2 = st.columns(2)

    with col1:
        latitude = st.number_input("Latitude", value=13.0033)

    with col2:
        longitude = st.number_input("Longitude", value=76.1004)

    if st.button("Get Live Weather"):

        try:
            url = "https://api.open-meteo.com/v1/forecast"

            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
                "timezone": "Asia/Kolkata"
            }

            response = requests.get(url, params=params, timeout=20)
            response.raise_for_status()

            weather = response.json()["current"]

            a, b, c, d = st.columns(4)

            a.metric("Temperature", f"{weather['temperature_2m']} °C")
            b.metric("Humidity", f"{weather['relative_humidity_2m']}%")
            c.metric("Rainfall", f"{weather['precipitation']} mm")
            d.metric("Wind Speed", f"{weather['wind_speed_10m']} km/h")

        except requests.RequestException as e:
            st.error(f"Weather service error: {e}")

        except (KeyError, ValueError):
            st.error("Weather data is not available.")


# ---------------- GOVERNMENT SCHEMES ----------------

elif page == "Government Schemes":

    st.title("🏛️ Government Agricultural Schemes")

    schemes = {
        "PM-KISAN": "https://pmkisan.gov.in/",
        "FRUITS Karnataka": "https://fruits.karnataka.gov.in/",
        "Samrakshane Crop Insurance": "https://samrakshane.karnataka.gov.in/",
        "Karnataka Agriculture Department": "https://raitamitra.karnataka.gov.in/",
        "e-NAM Market": "https://enam.gov.in/"
    }

    for name, link in schemes.items():
        st.subheader(name)
        st.markdown(f"[Visit Official Website]({link})")
        st.divider()


# ---------------- FARMER CONTACT SUPPORT ----------------

elif page == "Farmer Contact Support":

    st.title("☎️ Farmer Contact Support")

    st.write("Find assistance for agricultural problems.")

    st.info("""
    **Kisan Call Centre**

    Toll-free number: 1800-180-1551

    Contact for agricultural advice and farmer assistance.
    """)

    st.markdown(
        "[Karnataka Agriculture Department](https://raitamitra.karnataka.gov.in/)"
    )

    st.markdown(
        "[Kisan Call Centre Website](https://mkisan.gov.in/)"
    )

    st.divider()

    st.subheader("Send Your Query")

    name = st.text_input("Farmer Name")
    email = st.text_input("Email Address")
    message = st.text_area("Agricultural Query")

    if st.button("Submit Query"):

        if name and email and message:
            st.success("Query details entered successfully. Connect an email or database service to submit them.")
        else:
            st.warning("Please fill in all fields.")

