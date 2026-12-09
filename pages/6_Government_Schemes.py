import streamlit as st

# Search input
search_text = st.text_input(
    "Search Government Schemes",
    placeholder="Search for a government scheme..."
).strip().lower()

if search_text:
    matching_districts = []
    for district, details in DISTRICTS.items():
        all_names = [district.lower()] + [t.lower() for t in details["taluks"]]
        if any(search_text in name for name in all_names):
            matching_districts.append(district)
else:
    matching_districts = district_names

if not matching_districts:
    st.warning("No matching district or taluk found. Please check the spelling.")
else:
    selected_district = st.selectbox(
        "Select District",
        matching_districts,
        help="Search for a district or one of its taluks above, then select the district."
    )

    details = DISTRICTS[selected_district]

    st.markdown(f"### 📍 {selected_district} District")
    st.caption(f"Taluks listed: {len(details['taluks'])}")

    # District office details
    st.markdown(f"""
    <div class="info-card">
        <h3>🏛️ District Agriculture Office</h3>
        <p><b>Office:</b> Joint Director of Agriculture (JDA)</p>
        <p><b>Phone:</b> {phone_link(details['district_phone'])}</p>
        <p><b>Email:</b> {email_links(details['district_email'])}</p>
    </div>
    """, unsafe_allow_html=True)

    # Taluk office contact as recorded in supplied directory
    taluk_email_html = email_links(details.get("taluk_email", ""))
    st.markdown(f"""
    <div class="info-card">
        <h3>📞 Taluk Agriculture Office Contact Listed</h3>
        <p><b>Office:</b> {details['taluk_office']}</p>
        <p><b>Phone:</b> {phone_link(details['taluk_phone'])}</p>
        <p><b>Email:</b> {taluk_email_html}</p>
        <p class="small-note">This is the taluk-level contact recorded for this district
        in the supplied directory. It is not a separate verified number for every taluk.</p>
    </div>
    """, unsafe_allow_html=True)

    # Taluk selection
    st.markdown("#### 🗺️ Taluks in this District")
    selected_taluk = st.selectbox(
        "Choose your taluk",
        details["taluks"],
        key=f"taluk_{selected_district}"
    )

    st.success(f"Selected location: {selected_taluk}, {selected_district}")

    st.info(
        "For assistance specific to your selected taluk, contact the listed "
        "taluk Agriculture office or the district Joint Director of Agriculture."
    )


# -------------------- ALL DISTRICTS AND TALUKS --------------------

st.divider()
st.subheader("📋 Karnataka – All 31 Districts and Taluks")

with st.expander("View complete district and taluk list"):
    for district in district_names:
        district_taluks = DISTRICTS[district]["taluks"]
        st.markdown(f"**{district}**")
        st.write(", ".join(district_taluks))


# -------------------- IMPORTANT NOTE --------------------

st.divider()
st.markdown("""
<div class="info-card">
    <h3>ℹ️ Important Information</h3>
    <p>• Contact details displayed here are transcribed from the
    Karnataka Agriculture Department District & Taluk Directory supplied
    for this project.</p>
    <p>• The directory provides one taluk-level office contact for each
    district; it does not list an individual phone number for every taluk.</p>
    <p>• The directory notes that some taluk ADA numbers may not have been
    individually verified for recent changes. Please confirm the number
    before relying on it for urgent or official work.</p>
    <p>• If a local office number is unavailable or not reachable, try the
    Kisan Call Center or Karnataka Agriculture Department helpline listed above.</p>
</div>
""", unsafe_allow_html=True)

st.caption("AgriSmart Karnataka | Farmer Support | Supporting farmers with useful information 🌱")
