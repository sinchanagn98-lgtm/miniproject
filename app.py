
# ==========================================
# PROJECT BENEFITS
# ==========================================
import streamlit as st

st.set_page_config(
    page_title="AgriSmart Karnataka",
    page_icon="🌾",
    layout="wide"
)
st.markdown("""
<h2 style="text-align:center; color:#087E8B;">
🌱 Benefits of AgriSmart Karnataka
</h2>
""", unsafe_allow_html=True)

# Benefits card styling
st.markdown("""
<style>

.benefit-box {
    background-color: #FFFFFF;
    padding: 28px 18px;
    border-radius: 16px;
    min-height: 190px;
    border: 1px solid #C9DDEB;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    text-align: center;
}

.benefit-title {
    color: #087E8B !important;
    font-size: 21px;
    font-weight: bold;
    margin-bottom: 20px;
}

.benefit-description {
    color: #263445 !important;
    font-size: 16px;
    line-height: 1.7;
}

</style>
""", unsafe_allow_html=True)


c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="benefit-box">
        <div class="benefit-title">
            🌾 Easy Access
        </div>
        <div class="benefit-description">
            Agricultural information available
            in one platform.
        </div>
    </div>
    """, unsafe_allow_html=True)


with c2:
    st.markdown("""
    <div class="benefit-box">
        <div class="benefit-title">
            🤖 Smart Decisions
        </div>
        <div class="benefit-description">
            Helps farmers make better crop
            and farming decisions.
        </div>
    </div>
    """, unsafe_allow_html=True)


with c3:
    st.markdown("""
    <div class="benefit-box">
        <div class="benefit-title">
            👨‍🌾 Farmer Support
        </div>
        <div class="benefit-description">
            Provides useful agricultural
            resources and assistance.
        </div>
    </div>
    """, unsafe_allow_html=True)


st.write("")
st.divider()
