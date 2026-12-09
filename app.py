
import streamlit as st
import requests

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AgriSmart Karnataka",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. CUSTOM CSS
# ==================================================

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
p, label {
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
    margin-bottom: 25px;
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
    font-size: 17px;
}

/* Information cards */
.info-card {
    background-color: #FFFFFF;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #C9DDEB;
    min-height: 190px;
    margin-bottom: 15px;
    box-shadow: 0px 3px 12px rgba(16,42,67,0.08);
}

.info-card h3 {
    color: #087E8B !important;
    font-size: 21px;
}

.info-card p {
    color: #34495E !important;
    font-size: 15px;
    line-height: 1.6;
}

/* Buttons */
.stButton button {
    background-color: #087E8B;
    color: white !important;
    border-radius: 10px;
    border: none;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #102A43;
    color: white !important;
}

/* Footer */
.footer {
    background-color: #102A43;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}

.footer h2 {
    color: white !important;
}

.footer p {
    color: #B8F2E6 !important;
}

/* Links */
a {
    color: #087E8B !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("🌿 AgriSmart Karnataka")
st.sidebar.write("Smart Agriculture Portal")
st.sidebar.divider()

pages = [
    "Home",
    "Crop Details",
    "Crop Prediction",
    "Farmer Guidance",
    "Weather Information",
    "Government Schemes",
    "Farmer Contact Support"
]

page = st.sidebar.radio(
    "Navigation",
    pages,
    index=0
)

st.sidebar.divider()

st.sidebar.success("Supporting Karnataka Farmers")

st.sidebar.markdown("""
### 🌱 Our Mission

Helping farmers make better
agricultural decisions through
modern technology.
""")


# ==================================================
# 4. HOME PAGE
# ==================================================

if page == "Home":

    # Hero Banner
    st.markdown("""
    <div class="hero">
        <h1>🌾 AgriSmart Karnataka</h1>
        <h2>Smart Farming, Better Future</h2>

        <p>
        A Digital Agricultural Support System
        for Karnataka Farmers
        </p>

        <p>
        Empowering farmers with technology,
        agricultural information and intelligent
        farming solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Project Image
    st.markdown("""
    <div style="
        background:linear-gradient(120deg,#D8EFE4,#B8DCCB);
        padding:35px;
        border-radius:15px;
        text-align:center;
    ">
        <h2 style="color:#17365D;">
            🌱 Growing a Smarter Agricultural Future
        </h2>
        <p style="color:#263445;font-size:17px;">
            Technology • Agriculture • Innovation • Farmer Support
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # About Project
    st.markdown("""
    <h2 style="color:#17365D;">🌿 About Our Project</h2>

    <p style="font-size:17px;color:#263445;">
    AgriSmart Karnataka is a digital agricultural support
    platform developed to help farmers access important
    farming information through modern technology.
    </p>

    <p style="font-size:16px;color:#263445;">
    The platform provides crop details, crop prediction,
    farmer guidance, weather information, government schemes
    and farmer contact support in one place.
    It aims to make agricultural information easier to access
    and support better farming decisions.
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    # Main Features
    st.markdown("""
    <h2 style="color:#087E8B;text-align:center;">
        🌾 Our Main Features
    </h2>
    """, unsafe_allow_html=True)

    # First row
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>🌾 Crop Details</h3>
            <p>
            Provides information about different agricultural
            crops, including crop varieties, soil requirements,
            growing seasons, cultivation methods, irrigation
            and harvesting details.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>🤖 Crop Prediction</h3>
            <p>
            Helps farmers identify suitable crops based on
            soil nutrients such as Nitrogen, Phosphorus,
            Potassium, soil pH, temperature, humidity
            and rainfall using crop prediction technology.
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Second row
    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div class="info-card">
            <h3>👨‍🌾 Farmer Guidance</h3>
            <p>
            Provides useful farming guidance about soil
            preparation, fertilizer management, irrigation,
            pest control, disease management and modern
            agricultural practices.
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

    # Third row
    col5, col6 = st.columns(2)

    with col5:
        st.markdown("""
        <div class="info-card">
            <h3>🏛️ Government Schemes</h3>
            <p>
            Provides information about agricultural government
            schemes, farmer subsidies, crop insurance,
            financial assistance and farmer welfare programmes.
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

    # Project Objectives
    st.markdown("""
    <h2 style="color:#17365D;">🎯 Project Objectives</h2>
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
            f"<p style='color:#263445;font-size:16px;'>"
            f"✔️ {objective}</p>",
            unsafe_allow_html=True
        )

    st.divider()

    # Project Benefits
    st.markdown("""
    <h2 style="color:#087E8B;">🌱 Benefits of AgriSmart Karnataka</h2>
    """, unsafe_allow_html=True)

    b1, b2, b3 = st.columns(3)

    with b1:
        st.info("""
        **Easy Access**

        Agricultural information available in one platform.
        """)

    with b2:
        st.info("""
        **Smart Decisions**

        Support for better crop and farming decisions.
        """)

    with b3:
        st.info("""
        **Farmer Support**

        Useful agricultural resources and assistance.
        """)

    st.write("")

    # Footer
    st.markdown("""
    <div class="footer">
        <h2>🌾 AgriSmart Karnataka</h2>
        <p>Smart Farming | Better Agriculture | Better Future</p>
        <p>Empowering Farmers Through Technology</p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# 5. CROP DETAILS
# ==================================================

elif page == "Crop Details":

    st.title("🌾 Crop Details")

    st.write("""
    Explore agricultural crops and learn about
    their soil requirements and cultivation methods.
    """)

    crop_data = {
        "Rice": {
            "soil": "Clayey and loamy soil",
            "season": "Kharif and suitable irrigated seasons",
            "water": "High water requirement",
            "details": "Rice is an important food crop grown in many parts of Karnataka."
        },

        "Ragi": {
            "soil": "Red and loamy soil",
            "season": "Kharif",
            "water": "Low to moderate water requirement",
            "details": "Ragi is a nutritious millet and is relatively drought tolerant."
        },

        "Maize": {
            "soil": "Well-drained loamy soil",
            "season": "Kharif and Rabi depending on region",
            "water": "Moderate water requirement",
            "details": "Maize is used for food, feed and industrial purposes."
        },

        "Sugarcane": {
            "soil": "Deep fertile loamy soil",
            "season": "Varies by region and planting period",
            "water": "High water requirement",
            "details": "Sugarcane is a long-duration commercial crop."
        },

        "Groundnut": {
            "soil": "Sandy loam soil",
            "season": "Kharif and suitable Rabi areas",
            "water": "Moderate water requirement",
            "details": "Groundnut is an important oilseed crop."
        },

        "Cotton": {
            "soil": "Suitable black soil",
            "season": "Kharif",
            "water": "Moderate water requirement",
            "details": "Cotton is an important fibre crop."
        },

        "Tomato": {
            "soil": "Well-drained fertile soil",
            "season": "Multiple seasons depending on region",
            "water": "Regular irrigation",
            "details": "Tomato is an important vegetable crop."
        },

        "Coconut": {
            "soil": "Well-drained loamy soil",
            "season": "Planting depends on local rainfall",
            "water": "Regular moisture",
            "details": "Coconut is a major plantation crop."
        },

        "Turmeric": {
            "soil": "Fertile well-drained soil",
            "season": "Generally planted before or during monsoon",
            "water": "Regular moisture",
            "details": "Turmeric is an important spice crop."
        }
    }

    crop = st.selectbox(
        "Select a Crop",
        list(crop_data.keys())
    )

    data = crop_data[crop]

    st.subheader(crop + " Information")

    st.success(data["details"])

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Suitable Soil", data["soil"])
        st.metric("Growing Season", data["season"])

    with c2:
        st.metric("Water Requirement", data["water"])


# ==================================================
# 6. CROP PREDICTION
# ==================================================

elif page == "Crop Prediction":

    st.title("🤖 Crop Prediction")

    st.write("""
    Enter soil and climate information to get a sample
    crop recommendation.
    """)

    c1, c2 = st.columns(2)

    with c1:
        nitrogen = st.number_input(
            "Nitrogen (N)",
            min_value=0,
            max_value=200,
            value=50
        )

        phosphorus = st.number_input(
            "Phosphorus (P)",
            min_value=0,
            max_value=200,
            value=40
        )

        potassium = st.number_input(
            "Potassium (K)",
            min_value=0,
            max_value=200,
            value=40
        )

        ph = st.number_input(
            "Soil pH",
            min_value=0.0,
            max_value=14.0,
            value=6.5
        )

    with c2:
        temperature = st.number_input(
            "Temperature (°C)",
            min_value=0.0,
            max_value=60.0,
            value=25.0
        )

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=70.0
        )

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            max_value=500.0,
            value=100.0
        )

    if st.button("Predict Suitable Crop", use_container_width=True):

        if rainfall < 50 and humidity < 40:
            result = "Ragi or other drought-tolerant crops may be considered."

        elif rainfall > 150 and humidity > 70:
            result = "Rice may be considered if soil and season are suitable."

        elif temperature > 25 and rainfall > 80:
            result = "Maize may be considered if soil and nutrients are suitable."

        else:
            result = "A detailed local soil and climate assessment is needed."

        st.success("Crop Recommendation: " + result)

        st.warning("""
        This is a demonstration based on simple rules,
        not a trained machine learning model.
        """)


# ==================================================
# 7. FARMER GUIDANCE
# ==================================================

elif page == "Farmer Guidance":

    st.title("👨‍🌾 Farmer Guidance")

    st.write("Important agricultural guidance for farmers.")

    guidance = {
        "Soil Preparation":
            "Prepare the field properly, remove weeds and conduct soil testing before planting.",

        "Fertilizer Management":
            "Use fertilizers based on soil test results and the nutrient requirements of the crop.",

        "Irrigation Management":
            "Use suitable irrigation methods and avoid unnecessary water usage.",

        "Pest Management":
            "Monitor crops regularly and follow integrated pest management practices.",

        "Disease Management":
            "Identify disease symptoms early and obtain advice from agricultural experts.",

        "Organic Farming":
            "Use compost, organic matter and appropriate biological farming practices."
    }

    for topic, details in guidance.items():

        with st.expander(topic):
            st.write(details)


# ==================================================
# 8. WEATHER INFORMATION
# ==================================================

elif page == "Weather Information":

    st.title("🌦️ Weather Information")

    st.write("""
    Check current weather information for your farming location.
    Enter the latitude and longitude of your area.
    """)

    c1, c2 = st.columns(2)

    with c1:
        latitude = st.number_input(
            "Latitude",
            value=13.0033,
            format="%.4f"
        )

    with c2:
        longitude = st.number_input(
            "Longitude",
            value=76.1004,
            format="%.4f"
        )

    if st.button("Get Live Weather", use_container_width=True):

        try:

            url = "https://api.open-meteo.com/v1/forecast"

            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "precipitation,"
                    "wind_speed_10m"
                ),
                "timezone": "Asia/Kolkata"
            }

            response = requests.get(
                url,
                params=params,
                timeout=20
            )

            response.raise_for_status()

            weather = response.json()["current"]

            st.success("Live Weather Information")

            a, b, c, d = st.columns(4)

            a.metric(
                "Temperature",
                f"{weather['temperature_2m']} °C"
            )

            b.metric(
                "Humidity",
                f"{weather['relative_humidity_2m']}%"
            )

            c.metric(
                "Rainfall",
                f"{weather['precipitation']} mm"
            )

            d.metric(
                "Wind Speed",
                f"{weather['wind_speed_10m']} km/h"
            )

        except requests.RequestException as e:

            st.error(f"Weather service error: {e}")

        except (KeyError, ValueError):

            st.error("Weather information is currently unavailable.")


# ==================================================
# 9. GOVERNMENT SCHEMES
# ==================================================

elif page == "Government Schemes":

    st.title("🏛️ Government Agricultural Schemes")

    st.write("""
    Explore government programmes and official agricultural services
    that may help farmers.
    """)

    schemes = {
        "PM-KISAN": "https://pmkisan.gov.in/",

        "FRUITS Karnataka":
            "https://fruits.karnataka.gov.in/",

        "Samrakshane Crop Insurance":
            "https://samrakshane.karnataka.gov.in/",

        "Karnataka Agriculture Department":
            "https://raitamitra.karnataka.gov.in/",

        "e-NAM Agricultural Market":
            "https://enam.gov.in/"
    }

    for name, link in schemes.items():

        st.subheader(name)

        st.markdown(f"[Visit Official Website]({link})")

        st.divider()


# ==================================================
# 10. FARMER CONTACT SUPPORT
# ==================================================

elif page == "Farmer Contact Support":

    st.title("☎️ Farmer Contact Support")

    st.write("""
    Find agricultural assistance and official farmer support services.
    """)

    st.info("""
    **Kisan Call Centre**

    Toll-free number: 1800-180-1551

    Agricultural advice and farmer assistance.
    """)

    st.subheader("Official Agricultural Support")

    st.markdown(
        "[Karnataka Agriculture Department](https://raitamitra.karnataka.gov.in/)"
    )

    st.markdown(
        "[Kisan Call Centre Website](https://mkisan.gov.in/)"
    )

    st.divider()

    st.subheader("Send Your Agricultural Query")

    with st.form("farmer_query_form"):

        name = st.text_input("Farmer Name")

        district = st.selectbox(
            "Select District",
            [
                "Hassan",
                "Bengaluru Urban",
                "Bengaluru Rural",
                "Mysuru",
                "Mandya",
                "Tumakuru",
                "Belagavi",
                "Other"
            ]
        )

        email = st.text_input("Email Address")

        message = st.text_area(
            "Describe Your Agricultural Problem"
        )

        submitted = st.form_submit_button("Submit Query")

        if submitted:

            if name and email and message:

                st.success(
                    "Your query details have been entered successfully."
                )

                st.info(
                    "Connect a database or email service to store "
                    "and forward this query."
                )

            else:

                st.warning("Please fill in all required fields.")


# ==================================================
# END OF APPLICATION
# ==================================================
