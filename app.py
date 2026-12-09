
if page == "Home":

    # Hero Section
    st.markdown("""
    <div style="
        background:linear-gradient(120deg,#102A43,#087E8B);
        padding:40px;
        border-radius:20px;
        text-align:center;
    ">
        <h1 style="color:white;font-size:44px;">
            🌾 AgriSmart Karnataka
        </h1>
        <h2 style="color:#B8F2E6;">
            Smart Farming, Better Future
        </h2>
        <p style="color:white;font-size:19px;">
            A Digital Agricultural Support System
            for Karnataka Farmers
        </p>
        <p style="color:#EAF6F6;">
            Empowering farmers with technology,
            information and intelligent farming solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # Project Image
    st.image(
        "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1400",
        use_container_width=True
    )

    # About Project
    st.markdown("""
    <h2 style="color:#17365D;">🌱 About Our Project</h2>
    <p style="color:#263445;font-size:17px;">
    AgriSmart Karnataka is a smart agricultural support
    platform developed to help farmers access important
    farming information through modern technology.
    </p>
    <p style="color:#263445;font-size:16px;">
    The platform provides crop details, crop prediction,
    farmer guidance, weather information, government schemes
    and farmer contact support in one place.
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    # Main Features
    st.markdown("""
    <h2 style="color:#087E8B;text-align:center;">
        🌿 Our Main Features
    </h2>
    """, unsafe_allow_html=True)

    st.markdown("""
    <style>
    .info-card {
        background:white;
        padding:24px;
        border-radius:15px;
        border:1px solid #C9DDEB;
        min-height:205px;
        margin-bottom:15px;
        box-shadow:0 3px 10px rgba(16,42,67,0.07);
    }
    .info-card h3 {
        color:#087E8B !important;
        font-size:21px;
    }
    .info-card p {
        color:#34495E !important;
        font-size:15px;
        line-height:1.6;
    }
    </style>
    """, unsafe_allow_html=True)

    # Crop Details
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
        <h3>🌾 Crop Details</h3>
        <p>
        Provides detailed information about different
        agricultural crops, including crop varieties,
        soil requirements, suitable seasons, cultivation
        methods, irrigation and harvesting information.
        </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
        <h3>🤖 Crop Prediction</h3>
        <p>
        Helps farmers identify suitable crops using
        soil nutrients such as Nitrogen, Phosphorus,
        Potassium, soil pH, temperature, humidity
        and rainfall through crop prediction technology.
        </p>
        </div>
        """, unsafe_allow_html=True)

    # Farmer Guidance
    col3, col4 = st.columns(2)

    with col3:
        st.markdown("""
        <div class="info-card">
        <h3>👨‍🌾 Farmer Guidance</h3>
        <p>
        Provides useful farming guidance about soil
        preparation, fertilizer management, irrigation,
        pest control, disease management and modern
        agricultural practices.
        </p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="info-card">
        <h3>🌦️ Weather Information</h3>
        <p>
        Provides weather information such as temperature,
        humidity, rainfall and wind speed. Helps farmers
        understand weather conditions and plan their
        agricultural activities.
        </p>
        </div>
        """, unsafe_allow_html=True)

    # Government Schemes
    col5, col6 = st.columns(2)

    with col5:
        st.markdown("""
        <div class="info-card">
        <h3>🏛️ Government Schemes</h3>
        <p>
        Provides information about agricultural
        government schemes, farmer subsidies,
        crop insurance, financial assistance
        and welfare programmes.
        </p>
        </div>
        """, unsafe_allow_html=True)

    with col6:
        st.markdown("""
        <div class="info-card">
        <h3>☎️ Farmer Contact Support</h3>
        <p>
        Helps farmers find agricultural department
        contacts, support services and assistance
        for farming-related problems and queries.
        </p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # Objectives
    st.markdown("""
    <h2 style="color:#17365D;">🎯 Project Objectives</h2>
    """, unsafe_allow_html=True)

    objectives = [
        "Provide useful agricultural information to farmers.",
        "Recommend suitable crops based on soil and climate conditions.",
        "Improve farming knowledge and decision-making.",
        "Provide weather information for agricultural planning.",
        "Create awareness about government agricultural schemes.",
        "Connect farmers with agricultural support services."
    ]

    for objective in objectives:
        st.markdown(
            f"<p style='color:#263445;font-size:16px;'>"
            f"✔️ {objective}</p>",
            unsafe_allow_html=True
        )

    st.divider()

    # Benefits
    st.markdown("""
    <h2 style="color:#087E8B;">🌱 Benefits of AgriSmart Karnataka</h2>
    """, unsafe_allow_html=True)

    b1, b2, b3 = st.columns(3)

    with b1:
        st.info("**Easy Access**\n\nAgricultural information in one platform.")

    with b2:
        st.info("**Smart Decisions**\n\nSupport for crop and farming decisions.")

    with b3:
        st.info("**Farmer Support**\n\nUseful resources and assistance.")

    st.write("")

    # Footer
    st.markdown("""
    <div style="
        background:#102A43;
        padding:25px;
        border-radius:15px;
        text-align:center;
    ">
        <h2 style="color:white;">🌾 AgriSmart Karnataka</h2>
        <p style="color:#B8F2E6;">
        Smart Farming | Better Agriculture | Better Future
        </p>
        <p style="color:white;">
        Empowering Farmers Through Technology
        </p>
    </div>
    """, unsafe_allow_html=True)
