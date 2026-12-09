import streamlit as st
import pandas as pd
from pathlib import Path
import re

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Farmer Support",
    page_icon="👨‍🌾",
    layout="wide"
)

# --------------------------------
# FILE PATH
# --------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "farmer_contacts.csv"

# --------------------------------
# LOAD CONTACT DATABASE
# --------------------------------

@st.cache_data
def load_contacts():
    if not DATA_PATH.exists():
        return pd.DataFrame()

    df = pd.read_csv(DATA_PATH, dtype=str).fillna("")

    for column in df.columns:
        df[column] = df[column].str.strip()

    return df


data = load_contacts()

# --------------------------------
# PAGE TITLE
# --------------------------------

st.title("👨‍🌾 Farmer Support & Local Guidance")

st.write(
    "Find local agricultural offices, soil testing "
    "laboratories and farming support services."
)

st.info(
    "Select your district and taluk to find "
    "agricultural support services near you."
)

# --------------------------------
# CHECK DATABASE
# --------------------------------

required_columns = [
    "district",
    "taluk",
    "service",
    "office_name",
    "contact_person",
    "phone",
    "whatsapp",
    "address",
    "working_hours",
    "source_url"
]

if data.empty:
    st.warning(
        "No contact records found. Please add contact "
        "details to data/farmer_contacts.csv."
    )
    st.stop()

missing_columns = [
    col for col in required_columns
    if col not in data.columns
]

if missing_columns:
    st.error(
        f"Missing CSV columns: {', '.join(missing_columns)}"
    )
    st.stop()

# --------------------------------
# SEARCH AND FILTER
# --------------------------------

st.subheader("🔍 Find Local Support")

col1, col2 = st.columns(2)

districts = sorted(
    data["district"].replace("", pd.NA).dropna().unique()
)

with col1:
    selected_district = st.selectbox(
        "Select District",
        ["All Districts"] + districts
    )

filtered_data = data.copy()

if selected_district != "All Districts":
    filtered_data = filtered_data[
        filtered_data["district"] == selected_district
    ]

taluks = sorted(
    filtered_data["taluk"].replace("", pd.NA).dropna().unique()
)

with col2:
    selected_taluk = st.selectbox(
        "Select Taluk",
        ["All Taluks"] + taluks
    )

if selected_taluk != "All Taluks":
    filtered_data = filtered_data[
        filtered_data["taluk"] == selected_taluk
    ]

service_types = sorted(
    filtered_data["service"].replace("", pd.NA).dropna().unique()
)

selected_service = st.selectbox(
    "Select Service",
    ["All Services"] + service_types
)

if selected_service != "All Services":
    filtered_data = filtered_data[
        filtered_data["service"] == selected_service
    ]

search = st.text_input(
    "Search office or location",
    placeholder="Enter office name or address..."
)

if search:
    mask = (
        filtered_data["office_name"].str.contains(
            search, case=False, na=False
        )
        |
        filtered_data["address"].str.contains(
            search, case=False, na=False
        )
    )

    filtered_data = filtered_data[mask]

# --------------------------------
# DISPLAY CONTACT DETAILS
# --------------------------------

st.divider()

st.subheader("📞 Available Farmer Support Services")

st.caption(
    f"{len(filtered_data)} contact record(s) found"
)


def get_phone_link(phone):
    digits = re.sub(r"\D", "", str(phone))

    if len(digits) >= 10:
        return f"tel:{digits}"

    return None


def get_whatsapp_link(number):
    digits = re.sub(r"\D", "", str(number))

    if len(digits) >= 10:
        return f"https://wa.me/{digits}"

    return None


if filtered_data.empty:

    st.warning(
        "No matching contacts found. "
        "Try selecting another district or taluk."
    )

else:

    for _, row in filtered_data.iterrows():

        with st.container(border=True):

            st.markdown(
                f"### 🏢 {row['office_name']}"
            )

            st.write(
                f"**Service:** {row['service']}"
            )

            st.write(
                f"**District:** {row['district']}"
            )

            st.write(
                f"**Taluk:** {row['taluk']}"
            )

            if row["contact_person"]:
                st.write(
                    f"**Contact Person:** {row['contact_person']}"
                )

            if row["address"]:
                st.write(
                    f"📍 **Address:** {row['address']}"
                )

            if row["working_hours"]:
                st.write(
                    f"🕒 **Working Hours:** {row['working_hours']}"
                )

            phone_link = get_phone_link(row["phone"])

            whatsapp_link = get_whatsapp_link(
                row["whatsapp"]
            )

            col1, col2 = st.columns(2)

            with col1:
                if phone_link:
                    st.markdown(
                        f"[📞 Call Now]({phone_link})"
                    )
                else:
                    st.caption("Phone number not available")

            with col2:
                if whatsapp_link:
                    st.markdown(
                        f"[💬 WhatsApp Contact]({whatsapp_link})"
                    )
                else:
                    st.caption("WhatsApp not available")

            if row["source_url"]:
                st.markdown(
                    f"[Verify official contact details]({row['source_url']})"
                )

# --------------------------------
# GOVERNMENT SUPPORT INFORMATION
# --------------------------------

st.divider()

st.subheader("🌾 Government & Agricultural Support")

st.write(
    """
    Farmers can also use this page to find verified
    government agriculture offices and official
    agricultural support services.
    """
)

st.warning(
    "Always verify phone numbers, office addresses "
    "and working hours before contacting an office."
)

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Smart Agriculture AI | Farmer Support & Local Guidance"
)
