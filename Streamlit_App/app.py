import streamlit as st
import joblib
from pathlib import Path
import pandas as pd
st.set_page_config(
    page_title="AI House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# Load Model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR.parent / "Model" / "house_price_model_8features.pkl"
model = joblib.load(MODEL_PATH)

# Sidebar
# Sidebar
st.sidebar.markdown("""
# 🏠 House Price Prediction
#### AI Powered ML App
""")
st.sidebar.markdown("""
<div style="
background:#EEF7FF;
padding:15px;
border-radius:12px;
border-left:5px solid #00C853;
">

### 🏡 About Project

📌 Machine Learning Model

🤖 Linear Regression

📊 8 Input Features

⚡ Real-Time Prediction

</div>
""", unsafe_allow_html=True)

# -------------------------
# Model Performance
# -------------------------

st.sidebar.markdown("---")

st.sidebar.subheader("📊 Model Performance")

st.sidebar.write("**Algorithm:** Linear Regression")


col1, col2 = st.sidebar.columns(2)

with col1:
    st.metric("R²", "0.796")

with col2:
    st.metric("RMSE", "39.5K")
st.markdown("""
<style>
.main-title{
    font-size:55px;
    font-weight:800;
    background: linear-gradient(90deg,#00FF99,#00BFFF);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}
.subtitle{
    font-size:20px;
    color:#CFCFCF;
}

/* Sidebar Cards */
[data-testid="stSidebar"] hr{
    margin-top:20px;
    margin-bottom:20px;
    background-color: #F7F9FC;
}

[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3{
    color:#00C853;
}

[data-testid="stSidebar"]{
    border-right:1px solid rgba(255,255,255,0.1);
}

/* Sidebar Metric Card */
section[data-testid="stSidebar"] div[data-testid="stMetric"]{
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(0,255,150,0.25);
    border-radius: 12px;
    padding: 12px;
    margin-bottom: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}

/* Metric Value */
section[data-testid="stSidebar"] div[data-testid="stMetricValue"]{
    font-size: 26px;
    font-weight: 700;
}

/* Metric Label */
section[data-testid="stSidebar"] div[data-testid="stMetricLabel"]{
    font-size: 14px;
    color: #888;
}
/* Sidebar Cards Hover */
section[data-testid="stSidebar"] div[data-testid="stMetric"]{
    transition:0.3s;
}

section[data-testid="stSidebar"] div[data-testid="stMetric"]:hover{
    transform:translateY(-3px);
    box-shadow:0 8px 20px rgba(0,0,0,.15);
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🏠 AI Powered House Price Prediction</p>', unsafe_allow_html=True)

st.markdown('<p class="subtitle">Predict house prices instantly using Machine Learning.</p>', unsafe_allow_html=True)

# Title
st.title("🏠 AI Powered House Price Prediction")

st.image(
    "https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=1200",
    use_container_width=True
)

st.caption("Powered by Scikit-Learn • Linear Regression • Streamlit")

st.markdown(
    "Predict house prices instantly using a Machine Learning model."
)

st.success("✅ Model Loaded Successfully")

st.header("Enter House Details")

col1, col2 = st.columns(2)

with col1:

    overall_qual = st.slider(
        "Overall Quality",
        1, 10, 5
    )

    garage_cars = st.number_input(
        "Garage Capacity",
        min_value=0,
        value=2
    )

    total_bsmt_sf = st.number_input(
        "Basement Area (sq ft)",
        min_value=0,
        value=800
    )

    full_bath = st.number_input(
        "Full Bathrooms",
        min_value=0,
        value=2
    )


with col2:

    gr_liv_area = st.number_input(
        "Ground Living Area (sq ft)",
        min_value=500,
        value=1500
    )

    garage_area = st.number_input(
        "Garage Area (sq ft)",
        min_value=0,
        value=500
    )

    first_flr_sf = st.number_input(
        "First Floor Area (sq ft)",
        min_value=500,
        value=1200
    )

    year_built = st.number_input(
        "Year Built",
        min_value=1900,
        max_value=2025,
        value=2005
    )
# ---------- Button Style ----------
st.markdown("""
<style>
div.stButton > button:first-child{
    width:100%;
    height:60px;
    border:none;
    border-radius:12px;
    font-size:22px;
    font-weight:bold;
    color:white;
    background:linear-gradient(90deg,#00c853,#00bcd4);
    transition:0.3s;
}

div.stButton > button:first-child:hover{
    transform:scale(1.02);
    box-shadow:0px 0px 20px #00c853;
}
</style>
""", unsafe_allow_html=True)

from datetime import datetime

if "history" not in st.session_state:
    st.session_state.history = []


if st.button("🚀 Predict Price",use_container_width=True):

    input_data = pd.DataFrame({
        "OverallQual": [overall_qual],
        "GrLivArea": [gr_liv_area],
        "GarageCars": [garage_cars],
        "GarageArea": [garage_area],
        "TotalBsmtSF": [total_bsmt_sf],
        "1stFlrSF": [first_flr_sf],
        "FullBath": [full_bath],
        "YearBuilt": [year_built]
    })

    prediction = model.predict(input_data)

    price = prediction[0] * 83

    price_in_crore = price / 10000000

    st.session_state.history.append({
    "Time": datetime.now().strftime("%I:%M:%S %p"),
    "Price": f"₹ {price_in_crore:.2f} Crore",
    "Quality": overall_qual,
    "Area": gr_liv_area,
    "Garage": garage_cars
    })

    st.balloons()
    st.toast("🎉 Prediction Completed Successfully!")
    

    st.success("🎉 Prediction Completed Successfully")

    st.markdown(f"""
    <div style="
    padding:35px;
    border-radius:18px;
    background:linear-gradient(135deg,#0f2027,#203a43,#2c5364);
    text-align:center;
    border:2px solid #00ff99;
    box-shadow:0px 0px 25px rgba(0,255,153,0.4);
    margin-top:20px;
    ">

    <h2 style="color:white;">🏡 Predicted House Price</h2>

    <h1 style="color:#00ff99;font-size:62px;
    font-weight:bold;">
    ₹ {price_in_crore:.2f} Crore
    </h1>

    <p style="color:#d3d3d3;">
    Estimated using Linear Regression Model
    </p>

    </div>
    """, unsafe_allow_html=True)
    st.caption("⚠️ This prediction is an estimate generated by a Machine Learning model and may differ from actual market prices.")
    st.progress(0.796)

    st.caption("Prediction Confidence : 79.6%")

    if st.session_state.history:

        st.markdown("## 📜 Prediction History")

        history_df = pd.DataFrame(st.session_state.history)

        st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
        )

        result = f"""
    House Price Prediction

    Predicted Price : ₹ {price_in_crore:.2f} Crore

    Overall Quality : {overall_qual}

    Ground Living Area : {gr_liv_area}

    Garage Capacity : {garage_cars}

    Developer : Hariom Shukla
    """

    st.download_button(
    "⬇ Download Prediction",
    result,
    file_name="Prediction_Result.txt"
    )
    if st.button("🗑 Clear Prediction History"):
        st.session_state.history = []
        st.rerun()
st.markdown("---")

st.markdown("""
<div style="text-align:center;color:gray;padding-top:20px;">
Developed by <b>Hariom Shukla</b><br>
AI • Machine Learning • Streamlit
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

st.sidebar.markdown("---")

st.sidebar.metric(
    "📊 Total Predictions",
    len(st.session_state.history)
)
if st.session_state.history:
    st.sidebar.metric(
        "🏠 Last Prediction",
        st.session_state.history[-1]["Price"]
    )

st.sidebar.markdown("---")

st.sidebar.subheader("👨‍💻 Developer")

st.sidebar.markdown("**Hariom Shukla**")

st.sidebar.markdown("[🌐 GitHub](https://github.com/hariom7223)")
st.sidebar.markdown("[💼 LinkedIn](https://www.linkedin.com/in/shuklahariom9621/)")
st.sidebar.markdown("---")

st.sidebar.caption("Version 1.0")

st.sidebar.caption("Built with ❤️ using Python • Streamlit • Scikit-Learn")