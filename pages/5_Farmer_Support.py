import streamlit as st
import requests
from datetime import datetime

# ==========================================
# KARNATAKA DISTRICT & TALUK HELP DESK
# ==========================================

# District and Taluk Database

DISTRICT_TALUKS = {
    "Bagalkote": ["Bagalkote", "Badami", "Bilagi", "Guledgudda",
                  "Hungund", "Ilkal", "Jamkhandi", "Mudhol", "Rabkavi-Banhatti"],
    "Ballari": ["Ballari", "Kurugodu", "Kampli", "Sandur", "Siruguppa"],
    "Belagavi": ["Belagavi", "Athani", "Bailhongal", "Chikkodi",
                 "Gokak", "Hukkeri", "Khanapur", "Kagawad",
                 "Mudalagi", "Nippani", "Parasgad", "Ramdurg",
                 "Raybag", "Savadatti", "Kittur"],
    "Bengaluru Rural": ["Devanahalli", "Doddaballapura",
                        "Hoskote", "Nelamangala"],
    "Bengaluru Urban": ["Bengaluru North", "Bengaluru South",
                        "Bengaluru East", "Anekal", "Yelahanka"],
    "Bidar": ["Bidar", "Aurad", "Basavakalyan", "Bhalki",
              "Chitgoppa", "Humnabad", "Kamalnagar"],
    "Chamarajanagar": ["Chamarajanagar", "Gundlupet",
                       "Kollegal", "Yelandur"],
    "Chikkaballapura": ["Chikkaballapura", "Bagepalli",
                        "Chintamani", "Gauribidanur",
                        "Gudibanda", "Sidlaghatta"],
    "Chikkamagaluru": ["Chikkamagaluru", "Kadur", "Koppa",
                       "Mudigere", "Narasimharajapura",
                       "Sringeri", "Tarikere", "Ajjampura", "Kalasa"],
    "Chitradurga": ["Chitradurga", "Challakere", "Hiriyur",
                    "Holalkere", "Hosadurga", "Molakalmuru"],
    "Dakshina Kannada": ["Mangaluru", "Bantwal", "Belthangady",
                         "Kadaba", "Puttur", "Sullia", "Moodabidri",
                         "Mulki", "Ullal"],
    "Davanagere": ["Davanagere", "Channagiri", "Harihar",
                   "Honnali", "Jagalur", "Nyamathi"],
    "Dharwad": ["Dharwad", "Hubballi", "Kalghatgi",
                "Kundgol", "Navalgund", "Alnavar", "Annigeri", "Hubballi Rural"],
    "Gadag": ["Gadag", "Mundargi", "Nargund", "Ron",
              "Shirahatti", "Gajendragad", "Lakshmeshwar"],
    "Hassan": ["Hassan", "Alur", "Arkalgud", "Arsikere",
               "Belur", "Channarayapatna", "Holenarasipura",
               "Sakleshpur"],
    "Haveri": ["Haveri", "Byadgi", "Hanagal", "Hirekerur",
               "Ranebennur", "Savanur", "Shiggaon", "Rattihalli"],
    "Kalaburagi": ["Kalaburagi", "Afzalpur", "Aland",
                   "Chincholi", "Chittapur", "Jevargi",
                   "Sedam", "Kamalapur", "Kalagi",
                   "Shahabad", "Yedrami"],
    "Kodagu": ["Madikeri", "Somwarpet", "Virajpet",
               "Kushalnagar", "Ponnampet"],
    "Kolar": ["Kolar", "Bangarpet", "Malur",
              "Mulbagal", "Srinivaspur", "Kolar Gold Fields"],
    "Koppal": ["Koppal", "Gangavathi", "Kushtagi",
               "Yelburga", "Kanakagiri", "Karatagi", "Kukanoor"],
    "Mandya": ["Mandya", "Maddur", "Malavalli",
               "Nagamangala", "Pandavapura", "Srirangapatna", "Krishnarajpet"],
    "Mysuru": ["Mysuru", "Hunsur", "Nanjangud",
               "T Narasipura", "Heggadadevankote",
               "Periyapatna", "Krishnarajanagara", "Saragur"],
    "Raichur": ["Raichur", "Devadurga", "Lingsugur",
                "Manvi", "Sindhanur", "Maski", "Sirwar", "Kavital"],
    "Ramanagara": ["Ramanagara", "Channapatna",
                   "Kanakapura", "Magadi"],
    "Shivamogga": ["Shivamogga", "Bhadravati", "Hosanagara",
                   "Sagar", "Shikaripura", "Soraba", "Thirthahalli"],
    "Tumakuru": ["Tumakuru", "Chikkanayakanahalli", "Gubbi",
                 "Koratagere", "Kunigal", "Madhugiri",
                 "Pavagada", "Sira", "Tiptur", "Turuvekere"],
    "Udupi": ["Udupi", "Karkala", "Kundapura",
              "Byndoor", "Hebri", "Kapoor", "Brahmavara"],
    "Uttara Kannada": ["Karwar", "Ankola", "Bhatkal",
                       "Dandeli", "Haliyal", "Honnavar",
                       "Joida", "Kumta", "Mundgod",
                       "Siddapur", "Sirsi", "Yellapur"],
    "Vijayapura": ["Vijayapura", "Basavana Bagewadi",
                   "Indi", "Muddebihal", "Sindagi",
                   "Tikota", "Devar Hipparagi",
                   "Chadchan", "Babaleshwar",
                   "Talak", "Kolhar", "Nidagundi", "Almel"],
    "Vijayanagara": ["Hosapete", "Harapanahalli",
                    "Hagaribommanahalli", "Kotturu",
                    "Kudligi", "Hoovina Hadagali"],
    "Yadgir": ["Yadgir", "Shahapur", "Shorapur",
               "Gurmitkal", "Hunasagi", "Vadagera"]
}


# ==========================================
# VERIFIED AGRICULTURE CONTACTS
# ==========================================

CONTACTS = {
    "Chitradurga": {
        "District Agriculture Officer": "8277930950",
        "Chitradurga": "8277930980",
        "Challakere": "8277930961",
        "Hiriyur": "8277930996",
        "Holalkere": "8277931025",
        "Hosadurga": "8277931038",
        "Molakalmuru": "8277931049"
    },

    "Chikkaballapura": {
        "District Agriculture Officer": "7259004828",
        "Bagepalli": "7259004832",
        "Chikkaballapura": "7259004831",
        "Chintamani": "7259004833",
        "Gauribidanur": "7259004835",
        "Gudibanda": "7259004834",
        "Sidlaghatta": "7259004836"
    },

    "Hassan": {
        "District Agriculture Officer": "8884009697",
        "Hassan Office": "08172-267158",
        "Alur": "8884010177",
        "Alur Office": "08170-218255"
    },

    "Uttara Kannada": {
        "District Agriculture Office": "08382-227377",
        "Additional District Contact": "08382-226367"
    },

    "Kodagu": {
        "District Agriculture Officer": "8277931900",
        "Madikeri": "8277931904",
        "Somwarpet": "8277931907",
        "Virajpet": "8277929456"
    }
}


# ==========================================
# DISTRICT AND TALUK SELECTION
# ==========================================

st.subheader("📍 Find Your Agriculture Office")

col1, col2 = st.columns(2)

with col1:
    district = st.selectbox(
        "Select Your District",
        ["Select District"] + list(DISTRICT_TALUKS.keys())
    )

with col2:
    if district != "Select District":
        taluk = st.selectbox(
            "Select Your Taluk",
            ["Select Taluk"] + DISTRICT_TALUKS[district]
        )
    else:
        taluk = "Select Taluk"
        st.selectbox(
            "Select Your Taluk",
            ["Select District First"],
            disabled=True
        )


# ==========================================
# SHOW GOVERNMENT OFFICE DETAILS
# ==========================================

if district != "Select District" and taluk != "Select Taluk":

    st.divider()

    st.subheader("🏛️ Government Agriculture Office Details")

    st.success(
        f"Selected Location: {district} District / {taluk} Taluk"
    )

    district_contacts = CONTACTS.get(district, {})

    # District office contact

    st.markdown("### 📞 District Agriculture Office")

    district_number = district_contacts.get(
        "District Agriculture Officer"
    ) or district_contacts.get("District Agriculture Office")

    if district_number:
        st.write("District Agriculture Officer")
        st.markdown(
            f"**Contact Number:** [{district_number}]"
            f"(tel:{district_number})"
        )
    else:
        st.warning(
            "District officer's direct number is not yet "
            "verified in our database."
        )

    # Taluk office contact

    st.markdown("### 📱 Taluk Agriculture Office")

    taluk_number = district_contacts.get(taluk)

    if taluk_number:
        st.write(f"**{taluk} Agriculture Office**")
        st.markdown(
            f"**Contact Number:** [{taluk_number}]"
            f"(tel:{taluk_number})"
        )
    else:
        st.info(
            f"Direct verified contact number for {taluk} "
            "Taluk is not yet available."
        )

    # Statewide helpdesk

    st.markdown("---")

    st.markdown("### ☎️ Karnataka Farmer Helpline")

    st.markdown("""
    **1800-425-3553**

    Raitha Sahayavani – Karnataka Agriculture Department.

    [📞 Call Farmer Helpline](tel:18004253553)
    """)

    # More information

    st.markdown("---")

    st.markdown("### 🌱 More Government Agriculture Information")

    st.markdown("""
    - [Karnataka Raita Mitra Portal](https://raitamitra.karnataka.gov.in/)
    - [FRUITS Farmer Registration](https://fruits.karnataka.gov.in/)
    - [Crop Insurance – Samrakshane](https://samrakshane.karnataka.gov.in/)
    - [Karnataka Government District Directory](https://karnataka.s3waas.gov.in/)
    - [eNAM Agricultural Market](https://enam.gov.in/)
    """)

    st.caption(
        "Contact details are shown only where verified records "
        "are available. Please confirm numbers with the official "
        "department before visiting."
    )
