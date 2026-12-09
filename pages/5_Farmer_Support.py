
import streamlit as st
import pandas as pd
import requests
import re
from io import StringIO
from datetime import datetime

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Farmer Contact Finder",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 Karnataka Farmer Support")
st.write(
    "Find agriculture officers and local farmer "
    "support contacts using district and taluk."
)

# =====================================
# DIRECTORY SOURCE
# =====================================

SOURCE_URL = (
    "https://www.indiacustomercare.com/"
    "karnataka-agriculture-department-contact-no"
)

# Karnataka's 31 districts
DISTRICTS = [
    "Bagalkote",
    "Ballari",
    "Belagavi",
    "Bengaluru Rural",
    "Bengaluru Urban",
    "Bengaluru South",
    "Bidar",
    "Chamarajanagar",
    "Chikkaballapur",
    "Chikkamagaluru",
    "Chitradurga",
    "Dakshina Kannada",
    "Davanagere",
    "Dharwad",
    "Gadag",
    "Hassan",
    "Haveri",
    "Kalaburagi",
    "Kodagu",
    "Kolar",
    "Koppal",
    "Mandya",
    "Mysuru",
    "Raichur",
    "Shivamogga",
    "Tumakuru",
    "Udupi",
    "Uttara Kannada",
    "Vijayapura",
    "Vijayanagara",
    "Yadgir"
]

# Alternative spellings used by older directories
ALIASES = {
    "Bengaluru Rural": ["Bangalore Rural", "Bangalore (Rural)"],
    "Bengaluru Urban": ["Bangalore Urban", "Bangalore (N)"],
    "Bengaluru South": ["Bangalore South", "Bangalore (S)", "Ramanagara"],
    "Belagavi": ["Belgaum"],
    "Vijayapura": ["Bijapur"],
    "Kalaburagi": ["Gulbarga"],
    "Shivamogga": ["Shimoga"],
    "Ballari": ["Bellary"],
    "Vijayanagara": ["Vijayanagar"]
}


def normalize(value):
    return re.sub(
        r"[^a-z0-9]",
        "",
        str(value).lower()
    )


# =====================================
# FETCH LIVE DIRECTORY
# =====================================

@st.cache_data(ttl=3600, show_spinner=False)
def fetch_directory():

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        SOURCE_URL,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    tables = pd.read_html(
        StringIO(response.text)
    )

    results = []

    # Search all tables for the contact directory
    for table in tables:

        table.columns = [
            str(c).strip().lower()
            for c in table.columns
        ]

        location_col = next(
            (
                c for c in table.columns
                if "location" in c
            ),
            None
        )

        designation_col = next(
            (
                c for c in table.columns
                if "designation" in c
            ),
            None
        )

        phone_col = next(
            (
                c for c in table.columns
                if "cug" in c or "mobile" in c
                or "contact" in c
            ),
            None
        )

        if not all(
            [location_col, designation_col, phone_col]
        ):
            continue

        current_district = ""

        for _, row in table.iterrows():

            location = str(row[location_col]).strip()
            designation = str(row[designation_col]).strip()
            phone = str(row[phone_col]).strip()

            if location.lower() in ["nan", "none"]:
                continue

            # Detect district heading rows
            empty_other = (
                designation.lower() in ["nan", "none", ""]
                and phone.lower() in ["nan", "none", ""]
            )

            if empty_other:

                for district_name in DISTRICTS:

                    possible_names = [
                        district_name
                    ] + ALIASES.get(
                        district_name, []
                    )

                    if any(
                        normalize(location) == normalize(name)
                        for name in possible_names
                    ):
                        current_district = district_name
                        break

                continue

            if phone.lower() in ["nan", "none", ""]:
                continue

            if not current_district:
                continue

            results.append({
                "district": current_district,
                "location": location,
                "designation": designation,
                "phone": phone
            })

    return pd.DataFrame(results)


# =====================================
# DISTRICT AND TALUK INPUT
# =====================================

st.subheader("📍 Enter Your Location")

col1, col2 = st.columns(2)

with col1:

    selected_district = st.selectbox(
        "Select District",
        ["Select District"] + DISTRICTS
    )

with col2:

    selected_taluk = st.text_input(
        "Enter Taluk Name",
        placeholder="Example: Arsikere"
    )

st.caption(
    "Enter your taluk name in English for best matching."
)

# =====================================
# SEARCH BUTTON
# =====================================

if st.button(
    "🔍 Find Agriculture Officer",
    type="primary",
    use_container_width=True
):

    if selected_district == "Select District":

        st.warning("Please select your district.")

    elif not selected_taluk.strip():

        st.warning("Please enter your taluk name.")

    else:

        try:

            with st.spinner(
                "Fetching Karnataka agriculture contacts..."
            ):

                contacts = fetch_directory()

            if contacts.empty:

                st.error(
                    "The directory could not be extracted. "
                    "Please open the source website below."
                )

            else:

                # Match selected district
                district_results = contacts[
                    contacts["district"] == selected_district
                ]

                # Match taluk against location and designation
                search_text = normalize(selected_taluk)

                matches = district_results[
                    district_results.apply(
                        lambda row: (
                            search_text in normalize(
                                row["location"]
                            )
                            or search_text in normalize(
                                row["designation"]
                            )
                        ),
                        axis=1
                    )
                ]

                st.divider()

                st.subheader(
                    f"Results: {selected_taluk}, "
                    f"{selected_district}"
                )

                if matches.empty:

                    st.warning(
                        "No exact matching taluk contact was found "
                        "in the directory. Try checking the spelling "
                        "or contact the state helpline."
                    )

                else:

                    st.success(
                        f"{len(matches)} matching contact(s) found."
                    )

                    for _, item in matches.iterrows():

                        with st.container(border=True):

                            st.markdown(
                                f"### 🏢 {item['location']}"
                            )

                            st.write(
                                "**Officer designation:** "
                                + item["designation"]
                            )

                            st.write(
                                "**Published phone number:** "
                                + item["phone"]
                            )

                            # Extract valid Indian phone numbers
                            numbers = re.findall(
                                r"(?<!\d)(?:\+91[\s-]?)?"
                                r"[6-9]\d{9}(?!\d)",
                                item["phone"]
                            )

                            if numbers:

                                phone = re.sub(
                                    r"\D", "", numbers[0]
                                )

                                if len(phone) == 10:

                                    st.link_button(
                                        "📞 Call Agriculture Officer",
                                        f"tel:+91{phone}"
                                    )

                            st.caption(
                                "Source: Karnataka Agriculture "
                                "Department contact directory"
                            )

            st.caption(
                "Fetched on: "
                + datetime.now().strftime(
                    "%d-%m-%Y %I:%M %p"
                )
            )

        except Exception as error:

            st.error(
                f"Unable to fetch contacts: {error}"
            )

# =====================================
# GOVERNMENT HELPLINE
# =====================================

st.divider()

st.subheader("☎️ Karnataka Farmer Helpline")

st.markdown(
    """
    **Raitha Call Center**

    Toll-free number: **1800 425 3553**
    """
)

st.link_button(
    "📞 Call Farmer Helpline",
    "tel:18004253553"
)

# =====================================
# SOURCE
# =====================================

st.divider()

st.subheader("Official Government Information")

st.write(
    "For verification, also consult the "
    "Karnataka Agriculture Department."
)

st.markdown(
    "[Karnataka RaithaMitra Official Website]"
    "(https://raitamitra.karnataka.gov.in)"
)

st.markdown(
    f"[View Contact Directory Source]({SOURCE_URL})"
)

st.caption(
    "Contact numbers are reproduced from a published "
    "directory, not independently verified in real time. "
    "Please confirm with the relevant government office."
)
