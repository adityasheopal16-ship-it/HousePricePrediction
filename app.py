import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="AI House Price Dashboard",
    page_icon="🏠",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp{
background: linear-gradient(
135deg,
#0f172a,
#1e293b,
#020617
);
}

.main-title{
font-size:50px;
font-weight:bold;
text-align:center;
color:white;
}

.sub-title{
text-align:center;
color:#94a3b8;
font-size:18px;
}

.card{
background:rgba(255,255,255,0.08);
padding:25px;
border-radius:20px;
backdrop-filter: blur(12px);
box-shadow:0px 8px 25px rgba(0,0,0,.3);
}

.price-card{
background:linear-gradient(
135deg,
#059669,
#10b981
);
padding:25px;
border-radius:25px;
text-align:center;
color:white;
font-size:40px;
font-weight:bold;
}

.metric-container{
background:rgba(255,255,255,.08);
padding:15px;
border-radius:15px;
text-align:center;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# LOAD MODEL
# ==========================================

try:
    model = joblib.load("house_price_model.pkl")
except:
    st.error("house_price_model.pkl not found")
    st.stop()

# ==========================================
# HEADER
# ==========================================

st.markdown(
    "<h1 class='main-title'>🏠 AI House Price Prediction Dashboard</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='sub-title'>Professional Real Estate Analytics Platform</p>",
    unsafe_allow_html=True
)

st.markdown("---")

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🏡 Property Details")

area = st.sidebar.number_input(
    "Area (sq ft)",
    min_value=500,
    max_value=50000,
    value=7420
)

bedrooms = st.sidebar.slider(
    "Bedrooms",
    1,
    10,
    4
)

bathrooms = st.sidebar.slider(
    "Bathrooms",
    1,
    10,
    2
)

stories = st.sidebar.slider(
    "Stories",
    1,
    5,
    3
)

parking = st.sidebar.slider(
    "Parking",
    0,
    5,
    2
)

mainroad = st.sidebar.selectbox(
    "Main Road",
    [0,1]
)

guestroom = st.sidebar.selectbox(
    "Guest Room",
    [0,1]
)

basement = st.sidebar.selectbox(
    "Basement",
    [0,1]
)

hotwaterheating = st.sidebar.selectbox(
    "Hot Water Heating",
    [0,1]
)

airconditioning = st.sidebar.selectbox(
    "Air Conditioning",
    [0,1]
)

prefarea = st.sidebar.selectbox(
    "Preferred Area",
    [0,1]
)

furnishingstatus = st.sidebar.selectbox(
    "Furnishing Status",
    [0,1,2]
)

# ==========================================
# FEATURE ENGINEERING
# ==========================================

total_rooms = bedrooms + bathrooms

area_per_bedroom = area / (bedrooms + 1)

area_per_bathroom = area / (bathrooms + 1)

area_per_parking = area / (parking + 1)

bed_bath_ratio = bedrooms / (bathrooms + 1)

luxury_score = (
    airconditioning +
    guestroom +
    hotwaterheating +
    prefarea
)

facility_score = (
    guestroom +
    basement +
    airconditioning +
    hotwaterheating +
    prefarea +
    mainroad
)

area_bedrooms = area * bedrooms

area_bathrooms = area * bathrooms

area_stories = area * stories

bed_bath_interaction = bedrooms * bathrooms

story_parking_interaction = stories * parking

premium_house = int(
    airconditioning == 1 and
    prefarea == 1
)

# ==========================================
# INPUT DATA
# ==========================================

input_data = pd.DataFrame([[
    area,
    bedrooms,
    bathrooms,
    stories,
    mainroad,
    guestroom,
    basement,
    hotwaterheating,
    airconditioning,
    parking,
    prefarea,
    furnishingstatus,
    total_rooms,
    area_per_bedroom,
    area_per_bathroom,
    area_per_parking,
    bed_bath_ratio,
    luxury_score,
    facility_score,
    area_bedrooms,
    area_bathrooms,
    area_stories,
    bed_bath_interaction,
    story_parking_interaction,
    premium_house
]], columns=[
    'area',
    'bedrooms',
    'bathrooms',
    'stories',
    'mainroad',
    'guestroom',
    'basement',
    'hotwaterheating',
    'airconditioning',
    'parking',
    'prefarea',
    'furnishingstatus',
    'total_rooms',
    'area_per_bedroom',
    'area_per_bathroom',
    'area_per_parking',
    'bed_bath_ratio',
    'luxury_score',
    'facility_score',
    'area_bedrooms',
    'area_bathrooms',
    'area_stories',
    'bed_bath_interaction',
    'story_parking_interaction',
    'premium_house'
])

# ==========================================
# PREDICT
# ==========================================

if st.sidebar.button("🚀 Predict Price"):

    try:

        prediction = model.predict(input_data)[0]

        st.markdown(
            f"""
            <div class="price-card">
            Estimated Price<br>
            ₹ {prediction:,.0f}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        c1,c2,c3,c4 = st.columns(4)

        c1.metric(
            "📐 Area",
            f"{area}"
        )

        c2.metric(
            "🛏 Rooms",
            total_rooms
        )

        c3.metric(
            "💎 Luxury",
            luxury_score
        )

        c4.metric(
            "🏆 Facility",
            facility_score
        )

        st.markdown("---")

        col1,col2 = st.columns(2)

        # ==================================
        # PROPERTY FEATURES CHART
        # ==================================

        with col1:

            chart_df = pd.DataFrame({
                "Feature":[
                    "Bedrooms",
                    "Bathrooms",
                    "Stories",
                    "Parking"
                ],
                "Value":[
                    bedrooms,
                    bathrooms,
                    stories,
                    parking
                ]
            })

            fig = px.bar(
                chart_df,
                x="Feature",
                y="Value",
                title="Property Features"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # ==================================
        # LUXURY GAUGE
        # ==================================

        with col2:

            fig2 = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=luxury_score,
                    title={
                        'text':
                        "Luxury Score"
                    },
                    gauge={
                        'axis':{
                            'range':[0,4]
                        }
                    }
                )
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        st.markdown("---")

        # ==================================
        # PROPERTY SUMMARY
        # ==================================

        st.subheader("🏡 Property Summary")

        st.dataframe(
            input_data,
            use_container_width=True
        )

        # ==================================
        # ANALYTICS PIE CHART
        # ==================================

        pie_df = pd.DataFrame({
            "Category":[
                "Luxury",
                "Remaining"
            ],
            "Value":[
                luxury_score,
                4-luxury_score
            ]
        })

        pie = px.pie(
            pie_df,
            names="Category",
            values="Value",
            title="Luxury Distribution"
        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )

        # ==================================
        # PROPERTY TYPE
        # ==================================

        if prediction > 10000000:

            st.success(
                "🌟 Premium Luxury Property"
            )

        elif prediction > 5000000:

            st.info(
                "🏠 Mid Range Property"
            )

        else:

            st.warning(
                "💰 Budget Friendly Property"
            )

    except Exception as e:

        st.error(
            f"Prediction Error: {e}"
        )

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
"""
<center>
<h4 style='color:white'>
AI House Price Prediction Dashboard
</h4>
<p style='color:gray'>
Built with Streamlit • Machine Learning • Plotly
</p>
</center>
""",
unsafe_allow_html=True
)