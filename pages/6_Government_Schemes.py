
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
</style>
""", unsafe_allow_html=True)

# ==========================================
# NEW GOVERNMENT SCHEMES FRONTEND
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
    text-align: center;
    margin-bottom: 25px;
}

.scheme-header h1 {
    color: white;
    font-size: 32px;
}

.scheme-header p {
    color: white;
}

.scheme-card {
    background: #FFFFFF;
    border: 1px solid #DCE9DE;
    border-top: 5px solid #159957;
    border-radius: 14px;
    padding: 20px;
    min-height: 330px;
    margin-bottom: 15px;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.06);
}

.scheme-card h3 {
    color: #087443;
    font-size: 19px;
    min-height: 48px;
}

.scheme-card p {
    color: #333333;
    font-size: 14px;
    line-height: 1.5;
}

.scheme-category {
    background: #E2F3E6;
    color: #087443;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: bold;
}

.scheme-link a {
    color: #087443 !important;
    font-weight: bold;
    text-decoration: none;
}

div.stButton > button {
    background: #087443;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# PAGE HEADING
# ==========================================

st.markdown("""
<div class="scheme-header">
    <h1>🏛️ Government Schemes for Farmers</h1>
    <p>Explore government benefits, agricultural support
    and financial assistance for farmers.</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# SEARCH AND FILTER
# ==========================================

st.subheader("🔍 Find Your Scheme")

col1, col2 = st.columns(2)

with col1:
    search = st.text_input(
        "Search Scheme",
        placeholder="Search by scheme name..."
    )

with col2:
    categories = ["All"] + sorted(
        list(set(s["category"] for s in schemes))
    )

    selected_category = st.selectbox(
        "Scheme Category",
        categories
    )

government = st.selectbox(
    "Government",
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
        or search_text in scheme["benefit"].lower()
        or search_text in scheme["category"].lower()
        or search_text in scheme["eligibility"].lower()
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

col1.metric("Total Schemes", len(schemes))
col2.metric("Schemes Found", len(filtered_schemes))


# ==========================================
# DISPLAY SCHEME SQUARE BOXES
# ==========================================

st.subheader("🌱 Explore Available Schemes")

if filtered_schemes:

    for i in range(0, len(filtered_schemes), 2):

        cols = st.columns(2)

        for j in range(2):

            if i + j < len(filtered_schemes):

                scheme = filtered_schemes[i + j]

                with cols[j]:

                    # Short information
                    st.markdown(f"""
                    <div class="scheme-card">

                        <h3>
                        {scheme['icon']} {scheme['name']}
                        </h3>

                        <span class="scheme-category">
                        {scheme['category']}
                        </span>

                        <p>
                        <b>Government:</b>
                        {scheme['government']}
                        </p>

                        <p>
                        <b>Information:</b>
                        {scheme['benefit']}
                        </p>

                        <p>
                        <b>Purpose:</b>
                        {scheme['note']}
                        </p>

                        <p>
                        <b>Who can apply:</b>
                        {scheme['eligibility']}
                        </p>

                        <p class="scheme-link">
                        🌐 <a href="{scheme['website']}"
                        target="_blank">
                        Visit Official Website ↗
                        </a>
                        </p>

                    </div>
                    """, unsafe_allow_html=True)

else:

    st.warning(
        "No schemes found. Try another search or category."
    )


# ==========================================
# IMPORTANT FARMER REGISTRATION PORTALS
# ==========================================

st.markdown("---")

st.subheader("🪪 Farmer Registration Portals")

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
    st.write("Access Karnataka Agriculture services.")
    st.link_button(
        "Visit Portal",
        "https://raitamitra.karnataka.gov.in",
        use_container_width=True
    )

with col3:
    st.markdown("### PM-KISAN")
    st.write("Check registration and payment status.")
    st.link_button(
        "Visit Portal",
        "https://pmkisan.gov.in",
        use_container_width=True
    )


# ==========================================
# FARMER HELP
# ==========================================

st.markdown("---")

st.subheader("📞 Farmer Help and Guidance")

st.info("""
**Village Agriculture Office:** Get information about
local agricultural schemes and eligibility.

**Taluk Agriculture Office:** Get help with applications,
farmer registration and subsidies.

**District Agriculture Office:** Get official scheme
guidelines and grievance assistance.

**Common Service Centre:** Get assistance with online
government scheme applications.
""")


# ==========================================
# IMPORTANT NOTICE
# ==========================================

st.markdown("---")

st.warning("""
**Important Notice**

- Scheme availability depends on current government notifications.
- Eligibility and benefits are subject to official rules.
- Verify the latest information through official websites.
- Never share OTP, bank PIN or passwords.
- AgriSmart Karnataka provides information and guidance
  and does not guarantee government benefits.
""")

st.markdown("""
<p style="text-align:center;color:#777;">
🌾 AgriSmart Karnataka | Empowering Farmers Through Technology
</p>
""", unsafe_allow_html=True)
