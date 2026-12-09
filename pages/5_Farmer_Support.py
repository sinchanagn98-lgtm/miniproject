
# ==========================================
# DISTRICT & TALUK WISE CROP INFORMATION
# ==========================================

import streamlit as st

st.markdown("""
<h2 style="text-align:center; color:#087E8B;">
🌾 District & Taluk Wise Crop Information
</h2>
<p style="text-align:center;">
Get crop information based on your district and taluk.
</p>
""", unsafe_allow_html=True)

# District and Taluk Crop Database

crop_data = {
    "Hassan": {
        "Hassan": ["Ragi", "Paddy", "Maize", "Coconut"],
        "Arasikere": ["Coconut", "Ragi", "Maize"],
        "Belur": ["Coffee", "Paddy", "Arecanut"],
        "Channarayapatna": ["Ragi", "Maize", "Pulses"],
        "Sakleshpur": ["Coffee", "Pepper", "Cardamom"],
        "Alur": ["Coffee", "Paddy", "Arecanut"],
        "Arkalgud": ["Paddy", "Coconut", "Ragi"],
        "Holenarasipura": ["Paddy", "Ragi", "Sugarcane"],
    },

    "Mysuru": {
        "Mysuru": ["Ragi", "Paddy", "Maize"],
        "Nanjangud": ["Cotton", "Paddy", "Sugarcane"],
        "Hunsur": ["Maize", "Ragi", "Tobacco"],
        "T Narasipura": ["Paddy", "Sugarcane", "Banana"],
    },

    "Bengaluru Urban": {
        "Bengaluru North": ["Ragi", "Vegetables", "Maize"],
        "Bengaluru South": ["Ragi", "Vegetables", "Flowers"],
        "Bengaluru East": ["Vegetables", "Ragi", "Maize"],
    },

    "Mandya": {
        "Mandya": ["Sugarcane", "Paddy", "Ragi"],
        "Maddur": ["Paddy", "Sugarcane", "Coconut"],
        "Malavalli": ["Ragi", "Paddy", "Sugarcane"],
        "Pandavapura": ["Paddy", "Sugarcane", "Maize"],
    },

    "Belagavi": {
        "Belagavi": ["Sugarcane", "Maize", "Soybean"],
        "Athani": ["Sugarcane", "Jowar", "Grapes"],
        "Gokak": ["Sugarcane", "Cotton", "Maize"],
        "Bailhongal": ["Maize", "Jowar", "Pulses"],
    }
}

# District Selection

district = st.selectbox(
    "📍 Select Your District",
    list(crop_data.keys())
)

# Taluk Selection

taluk = st.selectbox(
    "🏡 Select Your Taluk",
    list(crop_data[district].keys())
)

# Display Crop Information

st.markdown("---")

st.subheader("🌱 Crop Information")

st.write("**District:**", district)
st.write("**Taluk:**", taluk)

crops = crop_data[district][taluk]

st.success("Crops commonly grown in this area:")

for crop in crops:
    st.markdown(f"🌾 **{crop}**")

# Government Agriculture Helpdesk

st.markdown("---")

st.markdown("""
<h2 style="text-align:center; color:#087E8B;">
📞 Government Agriculture Helpdesk
</h2>
""", unsafe_allow_html=True)

st.info("""
Farmers can contact the Karnataka Government Agriculture
Department to get information about:

- Crop cultivation
- Crop diseases and pest control
- Fertilizers and seeds
- Government agriculture schemes
- Farmer subsidies
- Agricultural problems and guidance
""")

st.markdown("""
<div style="
    background-color:#E1F5E8;
    padding:20px;
    border-radius:12px;
    text-align:center;
">
    <h3 style="color:#176B3A;">
        🌿 Raitha Sahayavani Kendra
    </h3>
    <h2 style="color:#087E8B;">
        1800-425-3553
    </h2>
    <p style="color:#176B3A;">
        Karnataka Government Agriculture Helpline
    </p>
    <a href="tel:18004253553"
       style="
       background-color:#087E8B;
       color:white;
       padding:10px 20px;
       border-radius:8px;
       text-decoration:none;
       font-weight:bold;">
       📞 Call Agriculture Helpline
    </a>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Note: Crop lists are sample information for the mini project. "
    "Actual crop suitability depends on soil, rainfall, season and irrigation."
)
