
import streamlit as st

# ==========================================
# KARNATAKA DISTRICT AND TALUK DATABASE
# ==========================================

DISTRICT_TALUKS = {
    "Bagalkote": [
        "Bagalkote", "Badami", "Bilagi", "Hungund",
        "Jamkhandi", "Mudhol", "Rabkavi Banhatti",
        "Guledagudda", "Ilkal"
    ],
    "Ballari": [
        "Ballari", "Kurugodu", "Kampli", "Sandur", "Siruguppa"
    ],
    "Belagavi": [
        "Athani", "Bailhongal", "Belagavi", "Chikodi",
        "Gokak", "Hukkeri", "Kagwad", "Khanapur",
        "Kittur", "Mudalgi", "Nippani", "Ramdurg",
        "Raybag", "Savadatti", "Yaragatti"
    ],
    "Bengaluru Rural": [
        "Devanahalli", "Doddaballapura",
        "Hoskote", "Nelamangala"
    ],
    "Bengaluru South": [
        "Channapatna", "Harohalli",
        "Kanakapura", "Magadi", "Ramanagara"
    ],
    "Bengaluru Urban": [
        "Anekal", "Bengaluru East", "Bengaluru North",
        "Bengaluru South", "Yelahanka"
    ],
    "Bidar": [
        "Aurad", "Basavakalyan", "Bhalki",
        "Bidar", "Chitgoppa", "Hulsoor", "Humnabad"
    ],
    "Chamarajanagar": [
        "Chamarajanagar", "Gundlupet",
        "Hanur", "Kollegal", "Yelandur"
    ],
    "Chikkaballapura": [
        "Bagepalli", "Chelur", "Chikkaballapura",
        "Chintamani", "Gauribidanur", "Gudibanda",
        "Manchenahalli", "Sidlaghatta"
    ],
    "Chikkamagaluru": [
        "Ajjampura", "Chikkamagaluru", "Kadur",
        "Kalasa", "Koppa", "Mudigere",
        "Narasimharajapura", "Sringeri", "Tarikere"
    ],
    "Chitradurga": [
        "Challakere", "Chitradurga", "Hiriyur",
        "Holalkere", "Hosadurga", "Molakalmuru"
    ],
    "Dakshina Kannada": [
        "Bantwal", "Belthangady", "Kadaba",
        "Mangaluru", "Moodbidri", "Mulki",
        "Puttur", "Sullia", "Ullal"
    ],
    "Davanagere": [
        "Channagiri", "Davanagere", "Harihar",
        "Honnali", "Jagalur", "Nyamathi"
    ],
    "Dharwad": [
        "Alnavar", "Annigeri", "Dharwad",
        "Hubballi", "Kalghatgi", "Kundgol",
        "Navalgund"
    ],
    "Gadag": [
        "Gadag", "Gajendragad", "Lakshmeshwar",
        "Mundargi", "Nargund", "Ron", "Shirahatti"
    ],
    "Hassan": [
        "Alur", "Arkalgud", "Arsikere",
        "Belur", "Channarayapatna",
        "Hassan", "Holenarasipura", "Sakleshpur"
    ],
    "Haveri": [
        "Byadgi", "Hangal", "Haveri",
        "Hirekerur", "Ranebennur",
        "Rattihalli", "Savanur", "Shiggaon"
    ],
    "Kalaburagi": [
        "Afzalpur", "Aland", "Chincholi",
        "Chittapur", "Jevargi", "Kalaburagi",
        "Kamalapur", "Kalgi", "Sedam",
        "Shahabad", "Yedrami"
    ],
    "Kodagu": [
        "Madikeri", "Somwarpet", "Virajpet",
        "Kushalnagar", "Ponnampet"
    ],
    "Kolar": [
        "Bangarapet", "Kolar", "Malur",
        "Mulbagal", "Srinivaspur", "Kyasamballi"
    ],
    "Koppal": [
        "Gangavathi", "Kanakagiri", "Karatagi",
        "Koppal", "Kukanoor", "Kushtagi", "Yelburga"
    ],
    "Mandya": [
        "Krishnarajpet", "Maddur", "Malavalli",
        "Mandya", "Nagamangala", "Pandavapura",
        "Srirangapatna"
    ],
    "Mysuru": [
        "Heggadadevankote", "Hunsur",
        "Krishnarajanagara", "Mysuru",
        "Nanjangud", "Piriyapatna",
        "Saligrama", "Saraguru",
        "Tirumakudal-Narsipur"
    ],
    "Raichur": [
        "Arakera", "Devadurga", "Lingsugur",
        "Manvi", "Maski", "Raichur",
        "Sindhanur", "Sirwar"
    ],
    "Shivamogga": [
        "Bhadravati", "Hosanagara", "Sagar",
        "Shikaripura", "Shivamogga",
        "Sorab", "Thirthahalli"
    ],
    "Tumakuru": [
        "Chikkanayakanahalli", "Gubbi", "Koratagere",
        "Kunigal", "Madhugiri", "Pavagada",
        "Sira", "Tiptur", "Tumakuru", "Turuvekere"
    ],
    "Udupi": [
        "Brahmavara", "Byndoor", "Hebri",
        "Karkala", "Kaup", "Kundapura", "Udupi"
    ],
    "Uttara Kannada": [
        "Ankola", "Bhatkal", "Dandeli",
        "Haliyal", "Honnavar", "Joida",
        "Karwar", "Kumta", "Mundgod",
        "Siddapur", "Sirsi", "Yellapur"
    ],
    "Vijayanagara": [
        "Harapanahalli", "Hagaribommanahalli",
        "Hoovina Hadagali", "Kotturu",
        "Kudligi", "Hosapete"
    ],
    "Vijayapura": [
        "Babaleshwar", "Basavana Bagewadi",
        "Chadchan", "Devara Hipparagi",
        "Indi", "Kolhar", "Muddebihal",
        "Nidagundi", "Sindagi", "Tikota",
        "Talikoti", "Vijayapura", "Bableshwar"
    ],
    "Yadgir": [
        "Gurmitkal", "Hunasagi", "Shahapur",
        "Shorapur", "Wadagera", "Yadgir"
    ]
}

DISTRICTS = sorted(DISTRICT_TALUKS.keys())


# ==========================================
# GOVERNMENT OFFICE CONTACT DATABASE
# Only published office landlines/emails
# ==========================================

CONTACTS = {
    "Hassan": {
        "office": "District Agriculture Office",
        "designation": "Joint Director of Agriculture",
        "phone": "08172-267158",
        "email": "jdahassan@yahoo.com",
        "source": "https://hassan.nic.in/en/agriculture/"
    },

    "Kodagu": {
        "office": "District Agriculture Office",
        "designation": "Joint Director of Agriculture",
        "phone": "08272-225732",
        "email": "jdagrimadikeri@gmail.com",
        "source": "https://kodagu.nic.in/en/department-of-agriculture/"
    },

    "Bengaluru Urban": {
        "office": "District Administration Office",
        "designation": "Deputy Commissioner Office",
        "phone": "080-22211292",
        "email": "dcurban@nic.in",
        "source": "https://bengaluruurban.nic.in/en/district-administration-contact-numbers/"
    }
}


# ==========================================
# TALUK OFFICE CONTACTS
# Published government office numbers
# ==========================================

TALUK_CONTACTS = {
    "Bengaluru Rural": {
        "Devanahalli": {
            "phone": "08027681992",
            "email": "eo-dvh.tp.karbng@nic.in"
        },
        "Doddaballapura": {
            "phone": "08027627287",
            "email": "eo-dbp.tp.karbng@nic.in"
        }
    },

    "Mysuru": {
        "Mysuru": {
            "phone": "0821-2414811",
            "email": "mysoretah@yahoo.com"
        },
        "Nanjangud": {
            "phone": "08221-223108",
            "email": "tahngud@yahoo.com"
        },
        "Tirumakudal-Narsipur": {
            "phone": "08227-261233",
            "email": "tahtnpura@gmail.com"
        },
        "Krishnarajanagara": {
            "phone": "08223-262234",
            "email": "tahkrn@yahoo.com"
        },
        "Hunsur": {
            "phone": "08222-252040",
            "email": "tahhun@yahoo.com"
        },
        "Heggadadevankote": {
            "phone": "08228-255325",
            "email": "tahhdk1234@gmail.com"
        },
        "Piriyapatna": {
            "phone": "08223-274175",
            "email": "tahppt@yahoo.com"
        }
    }
}


# ==========================================
# GOVERNMENT FARMER HELPLINES
# Statewide alternative support
# ==========================================

FARMER_HELP_LINES = {
    "Karnataka Raitha Sahayavani": {
        "phone": "18004253553",
        "purpose": "Agriculture guidance and farmer assistance"
    },

    "Government of India Kisan Call Centre": {
        "phone": "18001801551",
        "purpose": "Crop problems, pest control and farming advice"
    }
}


# ==========================================
# GOVERNMENT DIRECTORY LINKS
# ==========================================

GOVERNMENT_LINKS = {
    "Karnataka District Directory":
        "https://karnataka.s3waas.gov.in/",

    "Government Taluk Directory":
        "https://igod.gov.in/sg/KA/E042/organizations",

    "Panchatantra Employee Directory":
        "https://panchatantra.karnataka.gov.in/USER_MODULE/userLogin/loadContactUs",

    "Karnataka Agriculture Department":
        "https://raitamitra.karnataka.gov.in/"
}


# ==========================================
# DISPLAY CONTACT INFORMATION
# ==========================================

st.subheader("📍 Karnataka Agriculture Office Finder")

st.write(
    "Find government agriculture offices, taluk offices "
    "and farmer helpline contacts across Karnataka."
)

district = st.selectbox(
    "Select District",
    ["Select District"] + DISTRICTS,
    key="farmer_district"
)


if district != "Select District":

    st.success(f"Selected District: {district}")

    # --------------------------------------
    # DISTRICT OFFICE
    # --------------------------------------

    st.markdown("### 🏛️ District Government Office")

    district_info = CONTACTS.get(district)

    if district_info:

        st.write("**Office:**", district_info["office"])
        st.write("**Designation:**", district_info["designation"])

        st.markdown(
            f"**Office Phone:** "
            f"[{district_info['phone']}](tel:{district_info['phone']})"
        )

        st.markdown(
            f"**Office Email:** "
            f"[{district_info['email']}](mailto:{district_info['email']})"
        )

        st.markdown(
            f"[View Official Contact Source]({district_info['source']})"
        )

    else:

        st.info(
            "A verified district agriculture office landline "
            "and email are not currently available in this database."
        )

        st.markdown(
            "[Find District Government Office](https://karnataka.s3waas.gov.in/)"
        )

    st.divider()

    # --------------------------------------
    # TALUK SELECTION
    # --------------------------------------

    st.markdown("### 📞 Taluk Government Office")

    taluk_list = DISTRICT_TALUKS[district]

    taluk = st.selectbox(
        "Select Taluk",
        ["Select Taluk"] + taluk_list,
        key="farmer_taluk"
    )

    if taluk != "Select Taluk":

        taluk_info = TALUK_CONTACTS.get(
            district, {}
        ).get(taluk)

        if taluk_info:

            st.success(f"Office contact available for {taluk}")

            st.markdown(
                f"**Government Office Phone:** "
                f"[{taluk_info['phone']}](tel:{taluk_info['phone']})"
            )

            st.markdown(
                f"**Office Email:** "
                f"[{taluk_info['email']}](mailto:{taluk_info['email']})"
            )

        else:

            st.warning(
                f"Direct government office contact for {taluk} "
                "is not yet verified."
            )

            st.info(
                "Use the alternative government farmer helplines below."
            )

    st.divider()

    # --------------------------------------
    # FARMER HELPLINE NUMBERS
    # --------------------------------------

    st.markdown("### 🌾 Government Farmer Helpline")

    for name, details in FARMER_HELP_LINES.items():

        with st.container(border=True):

            st.markdown(f"**{name}**")

            st.markdown(
                f"📞 **Phone:** "
                f"[{details['phone']}](tel:{details['phone']})"
            )

            st.caption(details["purpose"])

    st.divider()

    # --------------------------------------
    # OFFICIAL GOVERNMENT DIRECTORIES
    # --------------------------------------

    st.markdown("### 🌐 Official Government Directories")

    for name, link in GOVERNMENT_LINKS.items():

        st.markdown(f"🔗 [{name}]({link})")

    st.caption(
        "Note: Office contact details should be checked against "
        "the latest official government directory before calling. "
        "Statewide helplines are alternatives and are not local "
        "taluk office numbers."
    )
