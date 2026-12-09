
import streamlit as st
import requests
from datetime import datetime
# ==========================================
# OFFICIAL KARNATAKA DISTRICT DATABASE
# ==========================================

DISTRICTS = [
    "Bagalkote", "Ballari", "Belagavi", "Bengaluru Rural",
    "Bengaluru South", "Bengaluru Urban", "Bidar",
    "Chamarajanagar", "Chikkaballapura", "Chikkamagaluru",
    "Chitradurga", "Dakshina Kannada", "Davanagere",
    "Dharwad", "Gadag", "Hassan", "Haveri", "Kalaburagi",
    "Kodagu", "Kolar", "Koppal", "Mandya", "Mysuru",
    "Raichur", "Shivamogga", "Tumakuru", "Udupi",
    "Uttara Kannada", "Vijayanagara", "Vijayapura", "Yadgir"
]

# Taluks cross-checked against the Government
# Local Government Directory for these districts.

VERIFIED_TALUKS = {
    "Bengaluru Urban": [
        "Anekal", "Bengaluru East", "Bengaluru North",
        "Bengaluru South", "Yelahanka"
    ],
    "Bengaluru Rural": [
        "Devanahalli", "Doddaballapura",
        "Hosakote", "Nelamangala"
    ],
    "Bengaluru South": [
        "Channapatna", "Harohalli",
        "Kanakapura", "Magadi", "Ramanagara"
    ],
    "Dakshina Kannada": [
        "Bantval", "Beltangadi", "Kadaba",
        "Mangaluru", "Moodubidire", "Mulki",
        "Puttur", "Sulya", "Ullala"
    ],
    "Chikkamagaluru": [
        "Ajjampura", "Chikkamagaluru", "Kadur",
        "Kalasa", "Koppa", "Mudigere",
        "Narasimharajapura", "Sringeri", "Tarikere"
    ],
    "Chikkaballapura": [
        "Bagepalli", "Chelur", "Chikkaballapura",
        "Chintamani", "Gauribidanur", "Gudibanda",
        "Manchenahalli", "Sidlaghatta"
    ],
    "Belagavi": [
        "Athni", "Bailahongala", "Belagavi",
        "Chikodi", "Gokak", "Hukkeri",
        "Kagwad", "Khanapur", "Kittur",
        "Mudalgi", "Nippani", "Ramdurg",
        "Raybag", "Savadatti", "Yaragatti"
    ],
    "Mysuru": [
        "Heggadadevankote", "Hunsur",
        "Krishnarajanagara", "Mysuru",
        "Nanjangud", "Piriyapatna",
        "Saligrama", "Saraguru",
        "Tirumakudal-Narsipur"
    ]
}

# ==========================================
# OFFICIAL AGRICULTURE OFFICE CONTACTS
# ==========================================

CONTACTS = {
    "Chitradurga": {
        "District Officer": {
            "designation": "Joint Director of Agriculture",
            "phone": "8277930950",
            "source": "https://chitradurga.nic.in/en/agriculture/"
        },
        "Taluks": {
            "Chitradurga": "8277930980",
            "Challakere": "8277930961",
            "Hiriyur": "8277930996",
            "Holalkere": "8277931025",
            "Hosadurga": "8277931038",
            "Molakalmuru": "8277931049"
        }
    },

    "Chikkaballapura": {
        "District Officer": {
            "designation": "Joint Director of Agriculture",
            "phone": "7259004828",
            "source": "https://chikkaballapur.nic.in/en/agriculture/"
        },
        "Taluks": {
            "Bagepalli": "7259004832",
            "Chikkaballapura": "7259004831",
            "Chintamani": "7259004833",
            "Gauribidanur": "7259004835",
            "Gudibanda": "7259004834",
            "Sidlaghatta": "7259004836"
        }
    },

    "Hassan": {
        "District Officer": {
            "designation": "Joint Director of Agriculture",
            "phone": "8884009697",
            "landline": "08172-267158",
            "email": "jdahassan@yahoo.com",
            "source": "https://hassan.nic.in/en/agriculture/"
        },
        "Taluks": {
            "Alur": "8884010177"
        }
    },

    "Kodagu": {
        "District Officer": {
            "designation": "Joint Director of Agriculture",
            "phone": "8277931900",
            "landline": "08272-225732",
            "email": "jdagrimadikeri@gmail.com",
            "source": "https://kodagu.nic.in/en/department-of-agriculture/"
        },
        "Taluks": {
            "Madikeri": "8277931904"
        }
    },

    "Bengaluru Urban": {
        "District Officer": {
            "designation": "Joint Director of Agriculture",
            "phone": "080-26711594",
            "source": "https://bengaluruurban.nic.in/en/departments/agriculture-department/"
        },
        "Taluks": {}
    },

    "Bengaluru South": {
        "District Officer": {
            "designation": "Joint Director of Agriculture",
            "phone": "8277932400",
            "email": "jdarmgm@gmail.com",
            "source": "https://bengalurusouth.nic.in/en/agriculture-department/"
        },
        "Taluks": {
            "Ramanagara": "8277932404",
            "Channapatna": "9964347819",
            "Magadi": "9916464148"
        }
    }
}
# ==========================================
# VERIFIED FARMER HELPLINE NUMBERS
# ==========================================

FARMER_HELP_LINES = {
    "Karnataka Agriculture Helpline": {
        "phone": "18004253553",
        "purpose": "Agriculture problems, farmer schemes and field guidance"
    },
    "Government of India Kisan Call Centre": {
        "phone": "18001801551",
        "purpose": "Crop advice, pest problems, weather and farming guidance"
    }
}

# ==========================================
# DISPLAY CONTACT DETAILS
# ==========================================

st.subheader("📍 Karnataka Agriculture Office Finder")

district = st.selectbox(
    "Select District",
    ["Select District"] + DISTRICTS
)

if district != "Select District":

    st.success(f"Selected District: {district}")

    district_info = CONTACTS.get(district)

    if district_info:

        st.markdown("### 🏛️ District Agriculture Office")

        officer = district_info["District Officer"]

        st.write("**Designation:**", officer["designation"])
        st.write("**Phone:**", officer["phone"])

        if "landline" in officer:
            st.write("**Office Landline:**", officer["landline"])

        if "email" in officer:
            st.write("**Email:**", officer["email"])

        st.markdown(
            f"[View Official Contact Source]({officer['source']})"
        )

    else:
        st.warning(
            "District-specific agriculture officer contact "
            "has not yet been verified."
        )

    st.markdown("---")

    st.markdown("### 📞 Taluk Agriculture Office")

    taluk_list = VERIFIED_TALUKS.get(district)

    if taluk_list:

        taluk = st.selectbox(
            "Select Taluk",
            ["Select Taluk"] + taluk_list
        )

        if taluk != "Select Taluk":

            taluk_contacts = (
                district_info.get("Taluks", {})
                if district_info else {}
            )

            phone = taluk_contacts.get(taluk)

            if phone:
                st.success(f"Verified contact for {taluk}")
                st.markdown(
                    f"**Phone:** [{phone}](tel:{phone})"
                )
            else:
                st.warning(
                    f"No verified direct officer number "
                    f"is currently available for {taluk}."
                )

    else:
        st.info(
            "Taluk list needs to be loaded from the latest "
            "official Local Government Directory."
        )

    st.markdown("---")

    st.markdown("### 🌐 Official Government Directories")

    st.markdown(
        "[Karnataka District Directory](https://karnataka.s3waas.gov.in/)"
    )

    st.markdown(
        "[Government Taluk Directory](https://igod.gov.in/sg/KA/E042/organizations)"
    )

    st.markdown(
        "[Panchatantra Employee Contact Directory](https://panchatantra.karnataka.gov.in/USER_MODULE/userLogin/loadContactUs)"
    )

    st.markdown(
        "[Karnataka Agriculture Department](https://raitamitra.karnataka.gov.in/)"
    )
