
import streamlit as st
import pandas as pd
import requests
import re
from io import StringIO
from datetime import datetime

st.set_page_config(
    page_title="Live Farmer Support",
    page_icon="🌾",
    layout="wide"
)

# =====================================
# OFFICIAL GOVERNMENT SOURCES
# =====================================

DISTRICT_SOURCES = {
    "Hassan": (
        "https://hassan.nic.in/en/agriculture/"
    ),
    "Kodagu": (
        "https://kodagu.nic.in/en/department-of-agriculture/"
    ),
    "Chitradurga": (
        "https://chitradurga.nic.in/en/agriculture/"
    ),
    "Bengaluru Urban": (
        "https://bengaluruurban.nic.in/en/departments/agriculture-department/"
    ),
    "Bengaluru South": (
        "https://bengalurusouth.nic.in/en/agriculture-department/"
    )
}

# =====================================
# FETCH LIVE DATA
# =====================================

@st.cache_data(ttl=3600, show_spinner=False)
def fetch_live_data(url):

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (compatible; FarmerSupportApp/1.0)"
        )
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()

    # Extract HTML tables
    tables = pd.read_html(
        StringIO(response.text)
    )

    return tables


# =====================================
# HEADER
# =====================================

st.title("🌾 Live Farmer Support & Guidance")

st.write(
    "Find agriculture department contacts "
    "published on official Karnataka district websites."
)

st.info(
    "Information is fetched from government websites. "
    "Availability depends on the district website."
)

# =====================================
# DISTRICT SELECTION
# =====================================

st.subheader("📍 Select Your District")

district = st.selectbox(
    "Choose Karnataka District",
    ["Select District"] + sorted(DISTRICT_SOURCES.keys())
)

# =====================================
# FETCH AND DISPLAY
# =====================================

if district != "Select District":

    url = DISTRICT_SOURCES[district]

    st.divider()

    st.subheader(
        f"🏢 Agriculture Department - {district}"
    )

    st.markdown(
        f"[Open Official Government Website]({url})"
    )

    try:

        with st.spinner(
            "Fetching latest published information..."
        ):

            tables = fetch_live_data(url)

        if not tables:

            st.warning(
                "No contact tables were found. "
                "Please visit the official website."
            )

        else:

            st.success(
                "Government website accessed successfully!"
            )

            st.caption(
                "Last fetched: " +
                datetime.now().strftime("%d-%m-%Y %I:%M %p")
            )

            displayed = 0

            for index, table in enumerate(tables):

                table = table.fillna("")

                table.columns = [
                    str(col) for col in table.columns
                ]

                # Check whether the table appears
                # to contain contact information

                combined = " ".join(
                    table.columns.tolist()
                ).lower()

                values = " ".join(
                    table.astype(str).values.flatten()
                ).lower()

                contact_keywords = [
                    "phone",
                    "mobile",
                    "contact",
                    "number",
                    "officer",
                    "designation",
                    "email"
                ]

                if (
                    any(word in combined for word in contact_keywords)
                    or re.search(r"\b\d{10}\b", values)
                ):

                    st.markdown(
                        f"### 📞 Government Contact Table {index + 1}"
                    )

                    st.dataframe(
                        table,
                        use_container_width=True,
                        hide_index=True
                    )

                    displayed += 1

            if displayed == 0:

                st.warning(
                    "The website loaded, but no recognizable "
                    "contact table was detected automatically."
                )

                st.write(
                    "Open the official government website "
                    "to view its published information."
                )

    except requests.exceptions.Timeout:

        st.error(
            "Government website took too long to respond."
        )

    except requests.exceptions.RequestException as error:

        st.error(
            f"Unable to connect to government website: {error}"
        )

    except ValueError:

        st.warning(
            "The website did not provide readable HTML tables."
        )

    except Exception as error:

        st.error(
            f"Unable to process government information: {error}"
        )

# =====================================
# ALL AVAILABLE SOURCES
# =====================================

st.divider()

st.subheader("🌐 Official District Agriculture Websites")

for name, website in DISTRICT_SOURCES.items():

    st.markdown(
        f"- **{name}:** [View official information]({website})"
    )

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Smart Agriculture AI | Live Farmer Support"
)

st.caption(
    "Government website information may change. "
    "Please verify contact details before calling."
)
