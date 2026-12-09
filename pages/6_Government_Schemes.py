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
    background: #F5F7F2;
}

.main .block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

.scheme-header {
    background: linear-gradient(120deg, #164B35, #278653);
    padding: 32px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 28px;
}

.scheme-header h1 {
    color: white;
    font-size: 32px;
}

.scheme-header p {
    color: #E7F5EA;
    font-size: 16px;
}

.scheme-card {
    background: white;
    border: 1px solid #DDE8DD;
    border-left: 5px solid #38875B;
    border-radius: 15px;
    padding: 21px;
    min-height: 340px;
    margin-bottom: 20px;
    box-shadow: 0 4px 14px rgba(30,65,40,0.07);
}

.scheme-card:hover {
    border-left: 5px solid #176B3A;
    box-shadow: 0 7px 20px rgba(30,65,40,0.13);
}

.scheme-card h3 {
    color: #176B3A;
    font-size: 19px;
    min-height: 48px;
}

.scheme-card p {
    color: #38483D;
    font-size: 13px;
    line-height: 1.6;
}

.category {
    display: inline-block;
    background: #E8F2E8;
    color: #176B3A;
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: bold;
    margin-bottom: 12px;
}

.scheme-link {
    display: inline-block;
    margin-top: 8px;
    color: #176B3A;
    font-weight: bold;
    text-decoration: none;
}

.scheme-link:hover {
    color: #0B4928;
    text-decoration: underline;
}

h2, h3 {
    color: #245C3B;
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background-color: white;
    border-color: #D5E2D5;
    border-radius: 9px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 17px;
    border-radius: 13px;
    border: 1px solid #DDE8DD;
}

.scheme-footer {
    color: #647568;
    text-align: center;
    padding: 18px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# GOVERNMENT SCHEMES DATABASE
# ==========================================

schemes = [

    {
        "name": "PM-KISAN Samman Nidhi",
        "category": "Financial Assistance",
        "government": "Central Government",
        "icon": "💰",
        "info": "Provides eligible farmer families with financial assistance of ₹6,000 per year.",
        "purpose": "Helps farmers meet agricultural and household expenses.",
        "who": "Eligible landholding farmer families, subject to scheme exclusions.",
        "website": "https://pmkisan.gov.in/"
    },

    {
        "name": "Pradhan Mantri Fasal Bima Yojana",
        "category": "Crop Insurance",
        "government": "Central Government",
        "icon": "🌾",
        "info": "Provides crop insurance against specified natural risks and crop losses.",
        "purpose": "Reduces farmers' financial loss due to insured crop damage.",
        "who": "Eligible farmers growing notified crops in notified areas.",
        "website": "https://pmfby.gov.in/"
    },

    {
        "name": "Kisan Credit Card",
        "category": "Agricultural Loan",
        "government": "Central Government",
        "icon": "💳",
        "info": "Provides access to short-term credit for agricultural and allied activities.",
        "purpose": "Helps farmers purchase seeds, fertilizers and other farm requirements.",
        "who": "Eligible farmers, tenant farmers and other qualifying cultivators.",
        "website": "https://www.myscheme.gov.in/"
    },

    {
        "name": "PM Krishi Sinchayee Yojana",
        "category": "Irrigation",
        "government": "Central Government",
        "icon": "💧",
        "info": "Supports improved irrigation facilities and efficient water use.",
        "purpose": "Encourages water conservation and better irrigation methods.",
        "who": "Eligible farmers and agricultural beneficiaries under applicable components.",
        "website": "https://pmksy.gov.in/"
    },

    {
        "name": "Soil Health Card Scheme",
        "category": "Soil Management",
        "government": "Central Government",
        "icon": "🌱",
        "info": "Provides information about soil nutrients and fertilizer recommendations.",
        "purpose": "Helps farmers understand soil conditions and improve soil health.",
        "who": "Farmers who want soil testing and recommendations.",
        "website": "https://soilhealth.dac.gov.in/"
    },

    {
        "name": "PM Kisan Maan-Dhan Yojana",
        "category": "Pension",
        "government": "Central Government",
        "icon": "👨‍🌾",
        "info": "A voluntary pension scheme for eligible small and marginal farmers.",
        "purpose": "Provides pension support after reaching the specified age.",
        "who": "Eligible small and marginal farmers aged 18–40 years, subject to conditions.",
        "website": "https://maandhan.in/"
    },

    {
        "name": "Paramparagat Krishi Vikas Yojana",
        "category": "Organic Farming",
        "government": "Central Government",
        "icon": "🍃",
        "info": "Promotes organic farming practices and cluster-based cultivation.",
        "purpose": "Encourages sustainable farming and organic produce.",
        "who": "Eligible farmer groups and clusters under scheme guidelines.",
        "website": "https://pgsindia-ncof.gov.in/"
    },

    {
        "name": "Sub-Mission on Agricultural Mechanization",
        "category": "Farm Equipment",
        "government": "Central Government",
        "icon": "🚜",
        "info": "Supports access to modern agricultural machinery and equipment.",
        "purpose": "Reduces manual work and improves farming efficiency.",
        "who": "Eligible individual farmers and farmer groups under applicable guidelines.",
        "website": "https://agrimachinery.nic.in/"
    },

    {
        "name": "Agriculture Infrastructure Fund",
        "category": "Agricultural Infrastructure",
        "government": "Central Government",
        "icon": "🏗️",
        "info": "Supports financing for eligible agricultural infrastructure projects.",
        "purpose": "Improves storage, post-harvest management and farm infrastructure.",
        "who": "Eligible farmers, agri-entrepreneurs, FPOs and other permitted entities.",
        "website": "https://agriinfra.dac.gov.in/"
    },

    {
        "name": "e-NAM",
        "category": "Market Access",
        "government": "Central Government",
        "icon": "🛒",
        "info": "An online platform connecting agricultural markets across India.",
        "purpose": "Helps improve market access and transparent agricultural trading.",
        "who": "Eligible farmers, traders and other registered market participants.",
        "website": "https://www.enam.gov.in/"
    },

    {
        "name": "Krishi Bhagya Scheme",
        "category": "Irrigation",
        "government": "Karnataka Government",
        "icon": "🌧️",
        "info": "Supports rainwater harvesting and water-use facilities for agriculture.",
        "purpose": "Helps farmers improve water availability, especially in rainfed areas.",
        "who": "Eligible farmers in Karnataka under current scheme guidelines.",
        "website": "https://raitamitra.karnataka.gov.in/"
    },

    {
        "name": "FRUITS Farmer Registration",
        "category": "Farmer Registration",
        "government": "Karnataka Government",
        "icon": "📝",
        "info": "A digital platform for farmer registration and agricultural land details.",
        "purpose": "Helps connect registered farmers with eligible government services.",
        "who": "Farmers in Karnataka who need registration in the FRUITS system.",
        "website": "https://fruits.karnataka.gov.in/"
    },

    {
        "name": "Raitha Siri Scheme",
        "category": "Farmer Support",
        "government": "Karnataka Government",
        "icon": "🌿",
        "info": "A Karnataka farmer-support initiative associated with millet cultivation.",
        "purpose": "Promotes millet cultivation and supports eligible farming activities.",
        "who": "Eligible farmers as specified in current Karnataka government guidelines.",
        "website": "https://raitamitra.karnataka.gov.in/"
    },

    {
        "name": "Karnataka Raitha Suraksha - PMFBY",
        "category": "Crop Insurance",
        "government": "Karnataka Government",
        "icon": "🛡️",
        "info": "Karnataka's implementation of crop insurance under PMFBY.",
        "purpose": "Provides eligible farmers protection against specified crop losses.",
        "who": "Farmers growing notified crops in notified areas, subject to conditions.",
        "website": "https://samrakshane.karnataka.gov.in/"
    }

]


# ==========================================
# PAGE HEADER
# ==========================================

st.markdown("""
<div class="scheme-header">
    <h1>🏛️ Government Schemes for Farmers</h1>
    <p>Explore government schemes and benefits available for farmers in Karnataka.</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# SEARCH AND FILTER
# ==========================================

st.subheader("🔍 Find Farmer Schemes")

col1, col2, col3 = st.columns(3)

with col1:
    search = st.text_input(
        "Search scheme",
        placeholder="Enter scheme name..."
    )

with col2:
    categories = ["All"] + sorted(set(s["category"] for s in schemes))
    selected_category = st.selectbox(
        "Select Category",
        categories
    )

with col3:
    governments = ["All"] + sorted(set(s["government"] for s in schemes))
    selected_government = st.selectbox(
        "Select Government",
        governments
    )


# ==========================================
# FILTER SCHEMES
# ==========================================

filtered_schemes = []

for scheme in schemes:

    matches_search = (
        search.lower() in (
            scheme["name"] + " " +
            scheme["info"] + " " +
            scheme["purpose"] + " " +
            scheme["who"] + " " +
            scheme["category"]
        ).lower()
    )

    matches_category = (
        selected_category == "All"
        or scheme["category"] == selected_category
    )

    matches_government = (
        selected_government == "All"
        or scheme["government"] == selected_government
    )

    if matches_search and matches_category and matches_government:
        filtered_schemes.append(scheme)


# ==========================================
# SCHEME COUNT
# ==========================================

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Available Schemes", len(schemes))

with col2:
    st.metric("Matching Schemes", len(filtered_schemes))

st.markdown("---")


# ==========================================
# DISPLAY SCHEME CARDS
# ==========================================

st.subheader("🌱 Available Government Schemes")

if filtered_schemes:

    for i in range(0, len(filtered_schemes), 2):

        col1, col2 = st.columns(2)

        for column, scheme in zip(
            [col1, col2],
            filtered_schemes[i:i + 2]
        ):

            with column:

                st.markdown(f"""
                <div class="scheme-card">

                    <h3>{scheme['icon']} {scheme['name']}</h3>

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

    st.warning("No schemes found. Try changing your search or filters.")


# ==========================================
# FARMER REGISTRATION PORTALS
# ==========================================

st.markdown("---")

st.subheader("🌐 Important Farmer Portals")

portal_col1, portal_col2, portal_col3 = st.columns(3)

with portal_col1:
    st.markdown("### 🌾 PM-KISAN")
    st.write("Farmer financial assistance registration and status.")
    st.link_button(
        "Visit PM-KISAN",
        "https://pmkisan.gov.in/"
    )

with portal_col2:
    st.markdown("### 📝 FRUITS Karnataka")
    st.write("Farmer registration and land-related information.")
    st.link_button(
        "Visit FRUITS",
        "https://fruits.karnataka.gov.in/"
    )

with portal_col3:
    st.markdown("### 🛡️ Samrakshane")
    st.write("Karnataka crop insurance services.")
    st.link_button(
        "Visit Samrakshane",
        "https://samrakshane.karnataka.gov.in/"
    )


# ==========================================
# IMPORTANT INFORMATION
# ==========================================

st.markdown("---")

st.subheader("📢 Important Information")

st.info("""
• Scheme eligibility and benefits depend on the latest government guidelines.

• Some schemes require farmer registration and supporting documents.

• Always verify application dates, eligibility and benefits on the official website.

• AgriSmart Karnataka provides scheme information for guidance.
It is not an official government application portal.
""")


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="scheme-footer">
    🌱 AgriSmart Karnataka | Helping Farmers Access Government Information
</div>
""", unsafe_allow_html=True)
