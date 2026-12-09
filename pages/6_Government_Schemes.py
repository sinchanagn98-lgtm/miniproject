
import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Government Schemes | AgriSmart Karnataka",
    page_icon="🏛️",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F2F7F2;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Page Header */

.scheme-header {
    background: linear-gradient(120deg, #075E36, #159957);
    padding: 30px;
    border-radius: 16px;
    text-align: center;
    margin-bottom: 25px;
}

.scheme-header h1 {
    color: white;
    font-size: 32px;
}

.scheme-header p {
    color: #E9FFF0;
    font-size: 16px;
}

/* Scheme Cards */

.scheme-card {
    background: #FFFFFF;
    border: 1px solid #D7E9DA;
    border-top: 5px solid #159957;
    border-radius: 15px;
    padding: 20px;
    min-height: 340px;
    margin-bottom: 18px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.07);
}

.scheme-card h3 {
    color: #087443;
    font-size: 19px;
    min-height: 48px;
    margin-bottom: 10px;
}

.scheme-card p {
    color: #333333;
    font-size: 13px;
    line-height: 1.5;
}

.scheme-card .category {
    display: inline-block;
    background: #E1F3E5;
    color: #087443;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: bold;
    margin-bottom: 12px;
}

.scheme-card .scheme-link {
    display: inline-block;
    margin-top: 8px;
    color: #087443;
    font-weight: bold;
    text-decoration: none;
}

.scheme-card .scheme-link:hover {
    color: #05552F;
    text-decoration: underline;
}

/* Search and Filters */

div.stButton > button {
    background-color: #087443;
    color: white;
    border-radius: 8px;
}

div.stButton > button:hover {
    background-color: #05552F;
    color: white;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #D7E9DA;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# PAGE HEADER
# ==========================================

st.markdown("""
<div class="scheme-header">

    <h1>🏛️ Government Schemes for Farmers</h1>

    <p>
    Discover government schemes, financial assistance,
    crop insurance and agricultural support.
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# GOVERNMENT SCHEME DATABASE
# ==========================================

schemes = [

    {
        "name": "PM-KISAN Samman Nidhi",
        "category": "Financial Assistance",
        "government": "Central Government",
        "icon": "💰",
        "info": "Eligible farmer families receive ₹6,000 per year in three instalments.",
        "purpose": "Provides financial support for agricultural and household needs.",
        "who": "Eligible landholding farmer families meeting government conditions.",
        "website": "https://pmkisan.gov.in"
    },

    {
        "name": "Pradhan Mantri Fasal Bima Yojana",
        "category": "Crop Insurance",
        "government": "Central Government",
        "icon": "🌾",
        "info": "Provides insurance protection against specified crop losses.",
        "purpose": "Protects farmers financially against covered crop damage.",
        "who": "Farmers growing notified crops in notified insurance areas.",
        "website": "https://pmfby.gov.in"
    },

    {
        "name": "Kisan Credit Card (KCC)",
        "category": "Agricultural Loan",
        "government": "Central Government",
        "icon": "🏦",
        "info": "Provides access to agricultural credit for eligible farming activities.",
        "purpose": "Helps farmers purchase seeds, fertilisers and other farm inputs.",
        "who": "Eligible farmers, tenant farmers and sharecroppers, subject to bank rules.",
        "website": "https://www.jansamarth.in"
    },

    {
        "name": "Pradhan Mantri Krishi Sinchayee Yojana",
        "category": "Irrigation Support",
        "government": "Central Government",
        "icon": "💧",
        "info": "Supports improved irrigation and efficient water management.",
        "purpose": "Encourages drip irrigation, sprinkler systems and water conservation.",
        "who": "Farmers meeting the eligibility rules of the relevant irrigation component.",
        "website": "https://pmksy.gov.in"
    },

    {
        "name": "Soil Health Card Scheme",
        "category": "Soil Development",
        "government": "Central Government",
        "icon": "🌱",
        "info": "Provides soil testing information and nutrient recommendations.",
        "purpose": "Helps farmers understand soil quality and use suitable fertilisers.",
        "who": "Farmers accessing soil testing services through participating departments.",
        "website": "https://soilhealth.dac.gov.in"
    },

    {
        "name": "PM Kisan Maan-Dhan Yojana",
        "category": "Pension Scheme",
        "government": "Central Government",
        "icon": "👴",
        "info": "Provides eligible enrolled farmers a monthly pension of ₹3,000 after age 60.",
        "purpose": "Provides financial security during old age.",
        "who": "Eligible small and marginal farmers aged 18–40 years.",
        "website": "https://maandhan.in"
    },

    {
        "name": "Paramparagat Krishi Vikas Yojana",
        "category": "Organic Farming",
        "government": "Central Government",
        "icon": "🍀",
        "info": "Promotes organic farming through cluster-based agricultural programmes.",
        "purpose": "Encourages organic cultivation, certification and better farming practices.",
        "who": "Farmers participating in eligible organic farming clusters.",
        "website": "https://pgsindia-ncof.gov.in"
    },

    {
        "name": "Sub-Mission on Agricultural Mechanization",
        "category": "Machinery Subsidy",
        "government": "Central Government",
        "icon": "🚜",
        "info": "Supports access to eligible agricultural machinery and equipment.",
        "purpose": "Reduces manual farming work and encourages modern machinery.",
        "who": "Eligible individual farmers, farmer groups and approved organisations.",
        "website": "https://agrimachinery.nic.in"
    },

    {
        "name": "Agriculture Infrastructure Fund",
        "category": "Agricultural Loan",
        "government": "Central Government",
        "icon": "🏗️",
        "info": "Supports financing for eligible agricultural infrastructure projects.",
        "purpose": "Helps develop warehouses, cold storage and post-harvest facilities.",
        "who": "Eligible farmers, FPOs, cooperatives and agricultural entrepreneurs.",
        "website": "https://agriinfra.dac.gov.in"
    },

    {
        "name": "e-NAM National Agriculture Market",
        "category": "Market and Selling",
        "government": "Central Government",
        "icon": "📊",
        "info": "Connects participating agricultural markets through an online trading platform.",
        "purpose": "Helps farmers access wider agricultural markets and trading opportunities.",
        "who": "Farmers registering through participating mandis.",
        "website": "https://www.enam.gov.in"
    },

    {
        "name": "Krishi Bhagya Scheme",
        "category": "Karnataka Government",
        "government": "Karnataka State Government",
        "icon": "🌧️",
        "info": "Supports rainfed farmers through eligible water conservation facilities.",
        "purpose": "Helps store rainwater and improve water availability for farming.",
        "who": "Eligible rainfed farmers in areas covered by current scheme guidelines.",
        "website": "https://raitamitra.karnataka.gov.in"
    },

    {
        "name": "FRUITS Farmer Registration",
        "category": "Karnataka Government",
        "government": "Karnataka State Government",
        "icon": "🪪",
        "info": "Provides a unified farmer registration system and Farmer ID (FID).",
        "purpose": "Helps farmers access eligible Karnataka government agricultural services.",
        "who": "Farmers eligible for registration under Karnataka FRUITS rules.",
        "website": "https://fruits.karnataka.gov.in"
    },

    {
        "name": "Raitha Siri Scheme",
        "category": "Karnataka Government",
        "government": "Karnataka State Government",
        "icon": "🌾",
        "info": "A Karnataka farmer welfare initiative associated with millet cultivation support.",
        "purpose": "Promotes millet cultivation and supports eligible millet farmers.",
        "who": "Farmers meeting applicable crop and programme conditions.",
        "website": "https://raitamitra.karnataka.gov.in"
    },

    {
        "name": "Karnataka Raitha Suraksha - PMFBY",
        "category": "Crop Insurance",
        "government": "Karnataka and Central Government",
        "icon": "🛡️",
        "info": "Provides crop insurance services for eligible notified crops in Karnataka.",
        "purpose": "Helps protect farmers from financial losses due to covered crop damage.",
        "who": "Farmers growing notified crops in notified areas of Karnataka.",
        "website": "https://samrakshane.karnataka.gov.in"
    }

]


# ==========================================
# SEARCH AND FILTER
# ==========================================

st.subheader("🔍 Find Government Schemes")

col1, col2 = st.columns(2)

with col1:

    search = st.text_input(
        "Search Scheme",
        placeholder="Enter scheme name or keyword..."
    )

with col2:

    categories = ["All"] + sorted(
        list(set(s["category"] for s in schemes))
    )

    selected_category = st.selectbox(
        "Select Scheme Category",
        categories
    )


government = st.selectbox(
    "Select Government",
    [
        "All",
        "Central Government",
        "Karnataka State Government",
        "Karnataka and Central Government"
    ]
)


# ==========================================
# FILTER SCHEMES
# ==========================================

filtered_schemes = []

for scheme in schemes:

    search_text = search.lower()

    search_match = (
        search_text in scheme["name"].lower()
        or search_text in scheme["info"].lower()
        or search_text in scheme["purpose"].lower()
        or search_text in scheme["who"].lower()
        or search_text in scheme["category"].lower()
    )

    category_match = (
        selected_category == "All"
        or selected_category == scheme["category"]
    )

    government_match = (
        government == "All"
        or government == scheme["government"]
    )

    if search_match and category_match and government_match:
        filtered_schemes.append(scheme)


# ==========================================
# SCHEME COUNT
# ==========================================

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Government Schemes",
        len(schemes)
    )

with col2:
    st.metric(
        "Schemes Found",
        len(filtered_schemes)
    )


# ==========================================
# DISPLAY SCHEME SQUARE BOXES
# ==========================================

st.subheader("🌱 Available Government Schemes")

if filtered_schemes:

    for i in range(0, len(filtered_schemes), 2):

        cols = st.columns(2)

        for j in range(2):

            if i + j < len(filtered_schemes):

                scheme = filtered_schemes[i + j]

                with cols[j]:

                    st.markdown(f"""
                    <div class="scheme-card">

                        <h3>
                        {scheme['icon']} {scheme['name']}
                        </h3>

                        <span class="category">
                        {scheme['category']}
                        </span>

                        <p>
                        <b>Government:</b>
                        {scheme['government']}
                        </p>

                        <p>
                        <b>Information:</b>
                        {scheme['info']}
                        </p>

                        <p>
                        <b>Purpose:</b>
                        {scheme['purpose']}
                        </p>

                        <p>
                        <b>Who can apply:</b>
                        {scheme['who']}
                        </p>

                        <a class="scheme-link"
                        href="{scheme['website']}"
                        target="_blank">
                        🌐 Visit Official Website ↗
                        </a>

                    </div>
                    """, unsafe_allow_html=True)

else:

    st.warning(
        "No schemes found. Please try another search."
    )


# ==========================================
# FARMER REGISTRATION PORTALS
# ==========================================

st.markdown("---")

st.subheader("🪪 Important Farmer Registration Portals")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("### 🍎 Karnataka FRUITS")

    st.write("Register and obtain your Farmer ID.")

    st.link_button(
        "Register Here",
        "https://fruits.karnataka.gov.in",
        use_container_width=True
    )

with col2:

    st.markdown("### 🌾 Raitha Mitra")

    st.write("Access Karnataka Agriculture services.")

    st.link_button(
        "Visit Portal",
        "https://raitamitra.karnataka.gov.in",
        use_container_width=True
    )

with col3:

    st.markdown("### 💰 PM-KISAN")

    st.write("Check registration and payment status.")

    st.link_button(
        "Visit Portal",
        "https://pmkisan.gov.in",
        use_container_width=True
    )


# ==========================================
# FARMER HELP AND GUIDANCE
# ==========================================

st.markdown("---")

st.subheader("📞 Where Can Farmers Get Help?")

col1, col2 = st.columns(2)

with col1:

    st.info("""
    **🏡 Village Agriculture Office**

    Get information about local schemes,
    farmer eligibility and agricultural support.
    """)

    st.info("""
    **🏢 Taluk Agriculture Office**

    Get help with scheme applications,
    farmer registration and subsidies.
    """)

with col2:

    st.info("""
    **🏛️ District Agriculture Office**

    Get official scheme guidelines,
    farmer welfare information and assistance.
    """)

    st.info("""
    **💻 Common Service Centre**

    Get help with online registration
    and government applications.
    """)


# ==========================================
# IMPORTANT NOTICE
# ==========================================

st.markdown("---")

st.warning("""
**Important Notice for Farmers**

- Scheme availability may change according to government notifications.
- Eligibility and benefits are subject to official guidelines.
- Check the latest application dates on official government portals.
- Never share your OTP, bank PIN or password.
- AgriSmart Karnataka provides information and guidance.
  It does not approve subsidies or guarantee benefits.
""")

# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<p style="
    text-align:center;
    color:#777777;
    padding:15px;
">
🌾 AgriSmart Karnataka | Empowering Farmers Through Technology
</p>
""", unsafe_allow_html=True)
