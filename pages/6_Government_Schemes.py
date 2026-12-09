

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

.scheme-header {
    background: linear-gradient(120deg, #075E36, #159957);
    padding: 28px;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 22px;
}

.scheme-header h1 {
    color: white;
    font-size: 34px;
}

.scheme-header p {
    color: #F0FFF4;
    font-size: 16px;
}

.scheme-card {
    background: white;
    padding: 20px;
    border-radius: 13px;
    border-left: 5px solid #159957;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.07);
    margin-bottom: 15px;
    min-height: 180px;
}

.scheme-card h3 {
    color: #087443;
    font-size: 20px;
}

.scheme-card p {
    color: #333333;
    font-size: 15px;
}

.info-box {
    background: #E5F4E9;
    padding: 15px;
    border-radius: 10px;
    color: #164B2D;
    margin-bottom: 12px;
}

div.stButton > button {
    background-color: #087443;
    color: white;
    border-radius: 8px;
    border: none;
}

div.stButton > button:hover {
    background-color: #05552F;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# PAGE HEADING
# ==========================================

st.markdown("""
<div class="scheme-header">
    <h1>🏛️ Government Schemes for Farmers</h1>
    <p>
    Explore Central and Karnataka Government schemes,
    subsidies, crop insurance and financial assistance.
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
        "benefit": "Eligible farmer families receive ₹6,000 per year in three equal instalments of ₹2,000 through Direct Benefit Transfer.",
        "eligibility": "Eligible landholding farmer families, subject to government exclusion criteria.",
        "documents": [
            "Aadhaar Card",
            "Land ownership records",
            "Bank account details",
            "Mobile number"
        ],
        "process": [
            "Visit the PM-KISAN official website.",
            "Complete farmer registration.",
            "Provide Aadhaar and land details.",
            "Complete e-KYC.",
            "Check beneficiary status online."
        ],
        "website": "https://pmkisan.gov.in",
        "note": "Eligibility and payment depend on verification and scheme rules."
    },

    {
        "name": "Pradhan Mantri Fasal Bima Yojana",
        "category": "Crop Insurance",
        "government": "Central Government",
        "icon": "🌾",
        "benefit": "Provides insurance protection against notified crop losses caused by specified natural calamities, pests and diseases.",
        "eligibility": "Farmers growing notified crops in notified insurance areas. Both landowners and eligible tenant farmers may apply according to state rules.",
        "documents": [
            "Aadhaar Card",
            "Bank passbook",
            "Land records or cultivation proof",
            "Sowing details",
            "Mobile number"
        ],
        "process": [
            "Visit the PMFBY portal.",
            "Check notified crops and insurance dates.",
            "Register with required details.",
            "Provide crop and land information.",
            "Pay the applicable farmer premium.",
            "Keep the insurance application receipt."
        ],
        "website": "https://pmfby.gov.in",
        "note": "Premium rates, notified crops and deadlines depend on the season and location."
    },

    {
        "name": "Kisan Credit Card (KCC)",
        "category": "Agricultural Loan",
        "government": "Central Government",
        "icon": "🏦",
        "benefit": "Provides access to institutional agricultural credit for crop cultivation and eligible allied agricultural activities.",
        "eligibility": "Eligible farmers, tenant farmers, sharecroppers and qualifying joint liability groups, subject to bank rules.",
        "documents": [
            "Aadhaar Card",
            "Address proof",
            "Land or cultivation documents",
            "Bank account details",
            "Passport-size photograph"
        ],
        "process": [
            "Contact a participating bank or cooperative bank.",
            "Request a Kisan Credit Card application.",
            "Submit the required documents.",
            "The bank verifies eligibility and credit requirements.",
            "After approval, receive the KCC facility."
        ],
        "website": "https://www.jansamarth.in",
        "note": "Credit limits, interest concessions and repayment conditions are subject to applicable rules and bank approval."
    },

    {
        "name": "Pradhan Mantri Krishi Sinchayee Yojana",
        "category": "Irrigation Subsidy",
        "government": "Central Government",
        "icon": "💧",
        "benefit": "Supports improved irrigation, water-use efficiency and micro-irrigation systems such as drip and sprinkler irrigation through applicable components.",
        "eligibility": "Farmers meeting the requirements of the relevant irrigation component and state implementation guidelines.",
        "documents": [
            "Aadhaar Card",
            "Land records",
            "Bank details",
            "Farmer registration",
            "Irrigation project details"
        ],
        "process": [
            "Contact the Agriculture or Horticulture Department.",
            "Check the available irrigation subsidy component.",
            "Submit the application and documents.",
            "Complete the required field verification.",
            "Follow the department's approval and installation procedure."
        ],
        "website": "https://pmksy.gov.in",
        "note": "Subsidy percentage and availability vary by component, farmer category and state guidelines."
    },

    {
        "name": "Soil Health Card Scheme",
        "category": "Soil and Crop Development",
        "government": "Central Government",
        "icon": "🌱",
        "benefit": "Helps farmers understand soil nutrient conditions and receive recommendations for appropriate fertiliser and nutrient management.",
        "eligibility": "Farmers can access soil testing and soil health information through participating government services.",
        "documents": [
            "Aadhaar Card",
            "Land details",
            "Farmer contact information"
        ],
        "process": [
            "Contact the nearest Agriculture Department office.",
            "Request soil sample collection or testing.",
            "Submit the soil sample as instructed.",
            "Receive soil test results and recommendations."
        ],
        "website": "https://soilhealth.dac.gov.in",
        "note": "Testing and card services are subject to local department arrangements."
    },

    {
        "name": "Pradhan Mantri Kisan Maan-Dhan Yojana",
        "category": "Pension Scheme",
        "government": "Central Government",
        "icon": "👴",
        "benefit": "Provides eligible small and marginal farmers with a monthly pension of ₹3,000 after reaching 60 years of age.",
        "eligibility": "Eligible small and marginal farmers aged 18–40 years, subject to landholding, exclusion and contribution rules.",
        "documents": [
            "Aadhaar Card",
            "Bank account details",
            "Land records",
            "Mobile number"
        ],
        "process": [
            "Visit an authorised Common Service Centre.",
            "Provide Aadhaar and bank details.",
            "Complete enrolment.",
            "Pay the applicable monthly contribution.",
            "Receive pension benefits after meeting scheme conditions."
        ],
        "website": "https://maandhan.in",
        "note": "Monthly contribution depends on the farmer's age at enrolment."
    },

    {
        "name": "Paramparagat Krishi Vikas Yojana",
        "category": "Organic Farming",
        "government": "Central Government",
        "icon": "🍀",
        "benefit": "Promotes organic farming through cluster-based approaches, organic inputs, certification support and marketing assistance under applicable guidelines.",
        "eligibility": "Farmers participating in eligible organic farming clusters and meeting programme conditions.",
        "documents": [
            "Aadhaar Card",
            "Land details",
            "Bank account details",
            "Farmer group or cluster information"
        ],
        "process": [
            "Contact the local Agriculture Department.",
            "Check the availability of organic farming clusters.",
            "Register through the authorised programme.",
            "Participate in organic farming activities.",
            "Follow certification and verification requirements."
        ],
        "website": "https://pgsindia-ncof.gov.in",
        "note": "Assistance depends on approved clusters and current programme guidelines."
    },

    {
        "name": "Sub-Mission on Agricultural Mechanization",
        "category": "Machinery Subsidy",
        "government": "Central Government",
        "icon": "🚜",
        "benefit": "Promotes access to agricultural machinery and equipment, including support for eligible farm mechanization activities and custom hiring centres.",
        "eligibility": "Eligible individual farmers, groups, cooperatives and other approved organisations according to scheme guidelines.",
        "documents": [
            "Aadhaar Card",
            "Land records",
            "Bank details",
            "Quotation for machinery",
            "Farmer registration"
        ],
        "process": [
            "Contact the Agriculture Department.",
            "Check eligible machinery and subsidy availability.",
            "Submit the application.",
            "Complete document and field verification.",
            "Purchase machinery only after following the approved procedure."
        ],
        "website": "https://agrimachinery.nic.in",
        "note": "Machinery eligibility and subsidy rates vary by category and state."
    },

    {
        "name": "Agriculture Infrastructure Fund",
        "category": "Agricultural Loan",
        "government": "Central Government",
        "icon": "🏗️",
        "benefit": "Provides financing support for eligible post-harvest infrastructure and community farming assets, including warehouses, cold storage and processing facilities.",
        "eligibility": "Eligible farmers, Farmer Producer Organizations, cooperatives, agri-entrepreneurs and other approved beneficiaries.",
        "documents": [
            "Aadhaar or organisation identity proof",
            "Bank details",
            "Project report",
            "Land or asset documents",
            "Business or organisation registration, where applicable"
        ],
        "process": [
            "Prepare an eligible agricultural infrastructure project.",
            "Visit the Agriculture Infrastructure Fund portal.",
            "Register and submit project details.",
            "Apply through a participating lending institution.",
            "Complete financial and technical assessment."
        ],
        "website": "https://agriinfra.dac.gov.in",
        "note": "Financing and interest support are subject to current scheme rules and lender approval."
    },

    {
        "name": "e-NAM (National Agriculture Market)",
        "category": "Market and Selling",
        "government": "Central Government",
        "icon": "📊",
        "benefit": "Provides an online trading platform connecting agricultural markets to help farmers access transparent trading and wider market opportunities.",
        "eligibility": "Farmers and other eligible market participants registered through participating mandis.",
        "documents": [
            "Aadhaar Card or valid identity proof",
            "Bank details",
            "Mobile number",
            "Farmer registration details"
        ],
        "process": [
            "Visit the e-NAM website.",
            "Register as a farmer.",
            "Complete the required verification.",
            "Connect with a participating mandi.",
            "Follow the mandi's trading and sale process."
        ],
        "website": "https://www.enam.gov.in",
        "note": "Trading facilities depend on the participating mandi and applicable market regulations."
    },

    {
        "name": "Krishi Bhagya Scheme",
        "category": "Karnataka Government",
        "government": "Karnataka State Government",
        "icon": "🌧️",
        "benefit": "Supports rainfed agriculture through water conservation measures such as farm ponds, water storage and eligible irrigation facilities.",
        "eligibility": "Eligible rainfed farmers in areas covered by the scheme and current Karnataka Government guidelines.",
        "documents": [
            "Aadhaar Card",
            "FRUITS Farmer ID",
            "RTC or land records",
            "Bank account details",
            "Land and farm details"
        ],
        "process": [
            "Contact the local Agriculture Department office.",
            "Check whether the scheme is available in your area.",
            "Submit the required application.",
            "Complete field inspection and verification.",
            "Wait for official approval before starting eligible work."
        ],
        "website": "https://raitamitra.karnataka.gov.in",
        "note": "Availability, approved components and subsidy amounts depend on current government notifications."
    },

    {
        "name": "FRUITS Farmer Registration",
        "category": "Karnataka Government",
        "government": "Karnataka State Government",
        "icon": "🪪",
        "benefit": "Provides a Farmer ID and a unified farmer database used by Karnataka departments for accessing eligible agriculture and allied department services.",
        "eligibility": "Farmers eligible for registration under Karnataka's FRUITS system.",
        "documents": [
            "Aadhaar Card",
            "RTC or land records",
            "Bank account details",
            "Mobile number"
        ],
        "process": [
            "Visit the Karnataka FRUITS portal.",
            "Complete farmer registration.",
            "Enter personal and land details.",
            "Complete verification.",
            "Obtain your Farmer ID (FID)."
        ],
        "website": "https://fruits.karnataka.gov.in",
        "note": "FRUITS is a farmer registration and beneficiary information system, not a direct cash subsidy."
    },

    {
        "name": "Raitha Siri Scheme",
        "category": "Karnataka Government",
        "government": "Karnataka State Government",
        "icon": "🌾",
        "benefit": "A Karnataka farmer welfare initiative associated with support for eligible millet-growing farmers under notified programme conditions.",
        "eligibility": "Farmers meeting the crop, area and other eligibility conditions in the applicable government guidelines.",
        "documents": [
            "Aadhaar Card",
            "FRUITS Farmer ID",
            "Land records",
            "Bank details",
            "Crop information"
        ],
        "process": [
            "Contact the local Agriculture Department.",
            "Check the current scheme notification.",
            "Verify eligible crops and farmer conditions.",
            "Submit the required application.",
            "Check beneficiary status with the department."
        ],
        "website": "https://raitamitra.karnataka.gov.in",
        "note": "Do not assume that applications or financial assistance are currently open. Confirm the latest notification."
    },

    {
        "name": "Karnataka Raitha Suraksha - PMFBY",
        "category": "Crop Insurance",
        "government": "Karnataka and Central Government",
        "icon": "🛡️",
        "benefit": "Implements crop insurance services in Karnataka for eligible notified crops and farmers against covered crop losses.",
        "eligibility": "Farmers growing notified crops in notified areas and meeting insurance enrolment requirements.",
        "documents": [
            "Aadhaar Card",
            "FRUITS Farmer ID",
            "Bank details",
            "Land or cultivation proof",
            "Crop sowing information"
        ],
        "process": [
            "Visit the Samrakshane portal.",
            "Select the applicable season and district.",
            "Check crop notification and enrolment dates.",
            "Complete insurance enrolment.",
            "Track policy and claim status."
        ],
        "website": "https://samrakshane.karnataka.gov.in",
        "note": "Insurance availability and claim conditions depend on the notified season and crop."
    }

]


# ==========================================
# SEARCH AND FILTER
# ==========================================

st.subheader("🔍 Find Government Schemes")

col1, col2 = st.columns(2)

with col1:
    search = st.text_input(
        "Search schemes",
        placeholder="Enter scheme name or keyword..."
    )

with col2:
    categories = ["All"] + sorted(
        list(set(s["category"] for s in schemes))
    )

    selected_category = st.selectbox(
        "Select scheme category",
        categories
    )


# ==========================================
# GOVERNMENT FILTER
# ==========================================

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

    search_match = (
        search.lower() in scheme["name"].lower()
        or search.lower() in scheme["benefit"].lower()
        or search.lower() in scheme["category"].lower()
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
# DISPLAY SCHEME COUNT
# ==========================================

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Schemes Available", len(schemes))

with col2:
    st.metric("Schemes Found", len(filtered_schemes))


# ==========================================
# DISPLAY SCHEME CARDS
# ==========================================

st.subheader("📋 Available Government Schemes")

if filtered_schemes:

    for i in range(0, len(filtered_schemes), 2):

        cols = st.columns(2)

        for j in range(2):

            if i + j < len(filtered_schemes):

                scheme = filtered_schemes[i + j]

                with cols[j]:

                    st.markdown(f"""
                    <div class="scheme-card">
                        <h3>{scheme['icon']} {scheme['name']}</h3>
                        <p><b>Government:</b> {scheme['government']}</p>
                        <p><b>Category:</b> {scheme['category']}</p>
                        <p>{scheme['benefit']}</p>
                    </div>
                    """, unsafe_allow_html=True)

                    with st.expander("View Complete Scheme Details"):

                        st.markdown("### 🎁 Scheme Benefits")
                        st.write(scheme["benefit"])

                        st.markdown("### 👨‍🌾 Eligibility")
                        st.write(scheme["eligibility"])

                        st.markdown("### 📄 Required Documents")

                        for document in scheme["documents"]:
                            st.markdown(f"- {document}")

                        st.markdown("### 📝 How to Apply")

                        for step in scheme["process"]:
                            st.markdown(f"- {step}")

                        st.info(scheme["note"])

                        st.link_button(
                            "🌐 Visit Official Government Website",
                            scheme["website"],
                            use_container_width=True
                        )

else:
    st.warning("No schemes found. Try another search or category.")


# ==========================================
# IMPORTANT FARMER REGISTRATION
# ==========================================

st.markdown("---")

st.subheader("🪪 Important Farmer Registration Portals")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### Karnataka FRUITS")
    st.write("Register and obtain your Farmer ID.")
    st.link_button(
        "Register Here",
        "https://fruits.karnataka.gov.in",
        use_container_width=True
    )

with col2:
    st.markdown("### Raitha Mitra")
    st.write("Access Karnataka Agriculture Department services.")
    st.link_button(
        "Visit Portal",
        "https://raitamitra.karnataka.gov.in",
        use_container_width=True
    )

with col3:
    st.markdown("### PM-KISAN")
    st.write("Check registration, e-KYC and payment status.")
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

st.markdown("""
<div class="info-box">
<b>1. Village Agriculture Office</b><br>
Contact the local agriculture officer for scheme eligibility,
subsidy information and application assistance.
</div>

<div class="info-box">
<b>2. Taluk Agriculture Office</b><br>
Visit the taluk agriculture office for farmer registration,
scheme applications and document verification.
</div>

<div class="info-box">
<b>3. District Agriculture Department</b><br>
Contact the district agriculture office for scheme guidelines,
farmer welfare information and grievance support.
</div>

<div class="info-box">
<b>4. Common Service Centre (CSC)</b><br>
Visit an authorised CSC for assistance with online registration
and government applications.
</div>
""", unsafe_allow_html=True)


# ==========================================
# IMPORTANT NOTICE
# ==========================================

st.markdown("---")

st.warning("""
**Important Notice for Farmers**

- Scheme availability may change according to government notifications.
- Subsidy amounts and eligibility conditions are subject to official guidelines.
- Required documents may differ between schemes.
- Always verify application dates and beneficiary conditions on official portals.
- Never share your OTP, bank PIN or password with anyone.
- AgriSmart Karnataka provides information and guidance. It does not approve government subsidies or guarantee benefits.
""")

st.markdown("""
<p style="text-align:center;color:gray;">
🌾 AgriSmart Karnataka | Empowering Farmers Through Technology
</p>
""", unsafe_allow_html=True)
