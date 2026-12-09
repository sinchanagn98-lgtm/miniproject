
import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="Karnataka Agriculture Support",
    page_icon="🌾",
    layout="wide"
)

# Karnataka district list
DISTRICTS = [
    "Bagalkote", "Ballari", "Belagavi", "Bengaluru Rural",
    "Bengaluru Urban", "Bidar", "Chamarajanagar",
    "Chikkaballapura", "Chikkamagaluru", "Chitradurga",
    "Dakshina Kannada", "Davanagere", "Dharwad", "Gadag",
    "Hassan", "Haveri", "Kalaburagi", "Kodagu", "Kolar",
    "Koppal", "Mandya", "Mysuru", "Raichur", "Ramanagara",
    "Shivamogga", "Tumakuru", "Udupi", "Uttara Kannada",
    "Vijayapura", "Vijayanagara", "Yadgir"
]

# Verified contact records available initially
CONTACTS = {
    "Chitradurga": {
        "District Agriculture Officer": "8277930950",
        "Chitradurga Taluk Officer": "8277930980",
        "Challakere Officer": "8277930961",
        "Hiriyur Officer": "8277930996",
        "Holalkere Officer": "8277931025",
        "Hosadurga Officer": "8277931038",
        "Molakalmuru Officer": "8277931049"
    },
    "Uttara Kannada": {
        "District Agriculture Office": "08382-227377",
        "Additional Contact": "08382-226367"
    },
    "Bengaluru Urban": {
        "Joint Director of Agriculture": "080-26711594"
    }
}

# Header
st.title("🌾 Karnataka Agricultural Support Services")
st.write(
    "Find agricultural assistance, government schemes, "
    "weather information and farmer support contacts."
)

st.divider()

# Farmer details
st.subheader("📍 Select Your Location")

col1, col2 = st.columns(2)

with col1:
    district = st.selectbox(
        "Select District",
        ["Select District"] + DISTRICTS
    )

with col2:
    taluk = st.text_input(
        "Enter Your Taluk",
        placeholder="Example: Hassan, Belur, Arsikere"
    )

if district != "Select District":
    st.success(f"Selected District: {district}")

    st.subheader("📞 Agricultural Support Contacts")

    district_contacts = CONTACTS.get(district, {})

    if district_contacts:
        for designation, number in district_contacts.items():
            st.write(f"**{designation}:** {number}")
    else:
        st.info(
            "District-specific verified officer numbers "
            "are not available in this initial database."
        )

    st.markdown(
        "[Find official district agriculture information]"
        "(https://raitamitra.karnataka.gov.in/)"
    )

    st.markdown(
        "[Karnataka Panchatantra employee/contact directory]"
        "(https://panchatantra.karnataka.gov.in/USER_MODULE/userLogin/loadContactUs)"
    )

    st.divider()

    # Weather
    st.subheader("🌦️ Live Weather Information")

    st.write("Enter the latitude and longitude of your area.")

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

    if st.button("Get Live Weather"):
        try:
            url = "https://api.open-meteo.com/v1/forecast"

            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,"
                           "precipitation,wind_speed_10m",
                "timezone": "Asia/Kolkata"
            }

            response = requests.get(
                url,
                params=params,
                timeout=15
            )
            response.raise_for_status()

            weather = response.json()["current"]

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

        except Exception as e:
            st.error(f"Unable to fetch weather: {e}")

    st.divider()

# Farmer helpline
st.subheader("☎️ Karnataka Farmer Helpline")

st.markdown("""
### 1800-425-3553

Agriculture Department – Raitha Sahayavani Kendra.

Contact the helpline for agricultural problems and scheme-related information.
""")

st.divider()

# Government schemes
st.subheader("🏛️ Government Agricultural Services")

services = {
    "Farmer Registration – FRUITS":
        "https://fruits.karnataka.gov.in/",
    "Crop Insurance – Samrakshane":
        "https://samrakshane.karnataka.gov.in/",
    "Agriculture Services – K-KISAN":
        "https://kkisan.karnataka.gov.in/",
    "Agriculture Department – Raita Mitra":
        "https://raitamitra.karnataka.gov.in/",
    "Agricultural Market Prices – eNAM":
        "https://enam.gov.in/",
    "PM-KISAN":
        "https://pmkisan.gov.in/"
}

for name, link in services.items():
    st.markdown(f"- [{name}]({link})")

st.divider()

# Current date
st.caption(
    f"Last page update: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
)

st.caption(
    "Information should be verified with the relevant government department."
)
