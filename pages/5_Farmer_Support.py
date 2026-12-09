
import streamlit as st
import pandas as pd
from pathlib import Path
import re

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Farmer Support",
    page_icon="👨‍🌾",
    layout="wide"
)

# =====================================
# CREATE DATA FOLDER
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FOLDER = BASE_DIR / "data"
DATA_FOLDER.mkdir(parents=True, exist_ok=True)

DATA_PATH = DATA_FOLDER / "farmer_contacts.csv"

# =====================================
# SAMPLE CONTACT DATABASE
# =====================================

COLUMNS = [
    "district",
    "taluk",
    "service",
    "office_name",
    "contact_person",
    "phone",
    "whatsapp",
    "address",
    "working_hours"
]

SAMPLE_DATA = [
    {
        "district": "Hassan",
        "taluk": "Hassan",
        "service": "Agriculture Office",
        "office_name": "District Agriculture Office",
        "contact_person": "",
        "phone": "",
        "whatsapp": "",
        "address": "Hassan, Karnataka",
        "working_hours": "Monday-Friday"
    },
    {
        "district": "Hassan",
        "taluk": "Arsikere",
        "service": "Soil Testing",
        "office_name": "Soil Testing Support",
        "contact_person": "",
        "phone": "",
        "whatsapp": "",
        "address": "Arsikere, Hassan",
        "working_hours": "Office hours"
    },
    {
        "district": "Bengaluru Urban",
        "taluk": "Bengaluru North",
        "service": "Agriculture Office",
        "office_name": "Local Agriculture Support",
        "contact_person": "",
        "phone": "",
        "whatsapp": "",
        "address": "Bengaluru, Karnataka",
        "working_hours": "Office hours"
    }
]

# Create CSV automatically if missing
if not DATA_PATH.exists():
    pd.DataFrame(SAMPLE_DATA, columns=COLUMNS).to_csv(
        DATA_PATH,
        index=False
    )

# =====================================
# LOAD DATABASE
# =====================================

@st.cache_data
def load_contacts(file_path, modified_time):
    return pd.read_csv(
        file_path,
        dtype=str,
        encoding="utf-8-sig"
    ).fillna("")


try:
    data = load_contacts(
        str(DATA_PATH),
        DATA_PATH.stat().st_mtime
    )
except Exception as error:
    st.error(f"Unable to load contact database: {error}")
    st.stop()

# =====================================
# PAGE HEADER
# =====================================

st.title("👨‍🌾 Farmer Support & Local Guidance")

st.write(
    "Find agricultural offices, soil testing services "
    "and local farming guidance."
)

st.info(
    "Select your district and taluk to find "
    "available agricultural support services."
)

# =====================================
# VALIDATE DATABASE
# =====================================

missing = [
    column for column in COLUMNS
    if column not in data.columns
]

if missing:
    st.error(
        "Missing CSV columns: " + ", ".join(missing)
    )
    st.stop()

if data.empty:
    st.warning("No contact records available.")
    st.stop()

# =====================================
# SEARCH AND FILTER
# =====================================

st.subheader("🔍 Search Local Support")

col1, col2 = st.columns(2)

districts = sorted(
    data["district"].dropna().unique().tolist()
)

with col1:
    district = st.selectbox(
        "Select District",
        ["All Districts"] + districts
    )

filtered = data.copy()

if district != "All Districts":
    filtered = filtered[
        filtered["district"] == district
    ]

taluks = sorted(
    filtered["taluk"].dropna().unique().tolist()
)

with col2:
    taluk = st.selectbox(
        "Select Taluk",
        ["All Taluks"] + taluks
    )

if taluk != "All Taluks":
    filtered = filtered[
        filtered["taluk"] == taluk
    ]

services = sorted(
    filtered["service"].dropna().unique().tolist()
)

service = st.selectbox(
    "Select Service",
    ["All Services"] + services
)

if service != "All Services":
    filtered = filtered[
        filtered["service"] == service
    ]

search = st.text_input(
    "Search by office name",
    placeholder="Enter office name..."
)

if search:
    filtered = filtered[
        filtered["office_name"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# =====================================
# CONTACT DISPLAY
# =====================================

st.divider()

st.subheader("📞 Available Support Contacts")

st.write(
    f"Total contacts found: {len(filtered)}"
)


def clean_number(number):
    return re.sub(r"\D", "", str(number))


if filtered.empty:

    st.warning(
        "No matching support services found. "
        "Try another district or taluk."
    )

else:

    for _, row in filtered.iterrows():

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
                    f"**Officer:** {row['contact_person']}"
                )

            if row["address"]:
                st.write(
                    f"📍 **Address:** {row['address']}"
                )

            if row["working_hours"]:
                st.write(
                    f"🕒 **Working Hours:** {row['working_hours']}"
                )

            phone = clean_number(row["phone"])
            whatsapp = clean_number(row["whatsapp"])

            c1, c2 = st.columns(2)

            with c1:
                if len(phone) == 10:
                    st.link_button(
                        "📞 Call Now",
                        f"tel:+91{phone}"
                    )
                else:
                    st.caption("Phone number unavailable")

            with c2:
                if len(whatsapp) == 12 and whatsapp.startswith("91"):
                    st.link_button(
                        "💬 WhatsApp",
                        f"https://wa.me/{whatsapp}"
                    )
                else:
                    st.caption("WhatsApp unavailable")

# =====================================
# FARMER HELP SECTION
# =====================================

st.divider()

st.subheader("🌱 How Can We Help You?")

st.write(
    "Contact your local agricultural support office "
    "for assistance with:"
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    - Soil testing
    - Crop selection
    - Fertilizer guidance
    - Pest management
    """)

with col2:
    st.markdown("""
    - Irrigation guidance
    - Government schemes
    - Crop disease support
    - Farming techniques
    """)

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Smart Agriculture AI | Farmer Support System"
)

st.caption(
    "Contact information should be verified "
    "before farmers rely on it."
)
