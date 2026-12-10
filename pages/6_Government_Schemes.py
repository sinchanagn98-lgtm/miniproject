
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
                """)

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

st.html("""
<div class="scheme-footer">
    🌱 AgriSmart Karnataka | Helping Farmers Access Government Information
</div>
""", unsafe_allow_html=True)
