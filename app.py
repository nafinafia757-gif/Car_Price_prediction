import streamlit as st
import pandas as pd
import joblib
import os
from PIL import Image

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Used Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)

# -----------------------------
# DARK THEME CSS
# -----------------------------
st.markdown("""
<style>

.stApp{
    background:#0f172a;
    color:white;
}

h1,h2,h3,h4{
color:white;
}

[data-testid="stSidebar"]{
background:#111827;
}

div.stButton > button{
    background:#60A5FA;
    color:white;
    border-radius:12px;
    height:55px;
    font-size:18px;
    font-weight:bold;
    width:100%;
    border:none;
}

div.stButton > button:hover{
    background:#3B82F6;
    color:white;
}

.block-container{
padding-top:1rem;
padding-bottom:2rem;
}

</style>
""",unsafe_allow_html=True)

# -----------------------------
# LOAD FILES
# -----------------------------
@st.cache_resource
def load_model():
    model=joblib.load("final_car_price_model_compressed.pkl")
    return model
@st.cache_data
def load_data():
    df=pd.read_csv("car_data.csv")
    return df

model=load_model()
df=load_data()

# -----------------------------
# HEADER
# -----------------------------
st.title("🚗 Used Car Price Prediction")
st.write("Predict the resale price of your used car using Machine Learning.")

st.sidebar.title("Car Selection")

# -----------------------------
# BRAND
# -----------------------------
brands=sorted(df["oem"].dropna().unique())

brand=st.sidebar.selectbox(
    "Select Brand",
    brands
)

# -----------------------------
# MODEL
# -----------------------------
brand_df=df[df["oem"]==brand]

models=sorted(
    brand_df["model"].dropna().unique()
)

model_name=st.sidebar.selectbox(
    "Select Model",
    models
)

# -----------------------------
# MODEL DATA
# -----------------------------
model_df=brand_df[
    brand_df["model"]==model_name
]

# -----------------------------
# ENGINE TYPE
# -----------------------------
engine_types=sorted(
    model_df["Engine Type"].dropna().unique()
)

engine=st.sidebar.selectbox(
    "Engine Type",
    engine_types
)

# -----------------------------
# FUEL
# -----------------------------
fuel_options=sorted(
    model_df["fuel"].dropna().unique()
)

fuel=st.sidebar.selectbox(
    "Fuel",
    fuel_options
)

# -----------------------------
# TRANSMISSION
# -----------------------------
trans_options=sorted(
    model_df["transmission"].dropna().unique()
)

transmission=st.sidebar.selectbox(
    "Transmission",
    trans_options
)

# -----------------------------
# OWNER
# -----------------------------
owner_options=sorted(
    model_df["owner_type"].dropna().unique()
)

owner=st.sidebar.selectbox(
    "Owner Type",
    owner_options
)

# -----------------------------
# BODY
# -----------------------------
body_options=sorted(
    model_df["body"].dropna().unique()
)

body=st.sidebar.selectbox(
    "Body Type",
    body_options
)

# -----------------------------
# CAR TYPE
# -----------------------------
cartype_options=sorted(
    model_df["carType"].dropna().unique()
)

cartype=st.sidebar.selectbox(
    "Car Type",
    cartype_options
)

# -----------------------------
# YEAR
# -----------------------------
years=sorted(
    model_df["myear"].unique(),
    reverse=True
)

year=st.sidebar.selectbox(
    "Manufacturing Year",
    years
)

# -----------------------------
# KM
# -----------------------------
km=st.sidebar.number_input(
    "Kilometers Driven",
    min_value=0,
    value=int(model_df["km"].median())
)

st.divider()


# -------------------------------
# SELECTED CAR (Exact Row)
# -------------------------------

engine_matches = model_df[
    model_df["Engine Type"].astype(str).str.strip()
    == str(engine).strip()
]

if engine_matches.empty:
    st.warning("Selected Engine Type is not available for this model.")
    st.stop()

selected_car = engine_matches.iloc[0]

no_cylinder = selected_car["No of Cylinder"]
wheel_base = selected_car["Wheel Base"]
kerb_weight = selected_car["Kerb Weight"]
max_power = selected_car["Max Power Delivered"]
max_torque = selected_car["Max Torque Delivered"]

st.markdown("### Specifications")

    
c1,c2 = st.columns(2)

with c1:

        no_cylinder = st.selectbox(
            "No of Cylinder",
            sorted(model_df["No of Cylinder"].unique()),
            index=0
        )

        wheel_base = st.number_input(
            "Wheel Base",
            value=wheel_base
        )

        kerb_weight = st.number_input(
            "Kerb Weight",
            value=kerb_weight
        )

with c2:

        max_power = st.number_input(
            "Max Power Delivered",
            value=max_power
        )

        max_torque = st.number_input(
            "Max Torque Delivered",
            value=max_torque
        )


# -----------------------------
# INPUT DATAFRAME
# -----------------------------
input_df = pd.DataFrame({

    "myear":[year],

    "km":[km],

    "fuel":[fuel],

    "oem":[brand],

    "model":[model],

    "transmission":[transmission],

    "owner_type":[owner],

    "body":[body],

    "carType":[cartype],

    "Engine Type":[engine],

    "No of Cylinder":[no_cylinder],

    "Wheel Base":[wheel_base],

    "Kerb Weight":[kerb_weight],

    "Max Power Delivered":[max_power],

    "Max Torque Delivered":[max_torque]

})
# Check what data is being sent to the model
st.write("Input sent to model:")
st.dataframe(input_df)

# -----------------------------
# PREDICT
# -----------------------------
st.divider()

if st.button(" Predict Price", key="predict_btn"):

    with st.spinner("Predicting Car Price..."):
        prediction = model.predict(input_df)[0]

    st.snow()

    st.markdown("""
    <div style="
    background:#BFDBFE;
    padding:12px;
    border-radius:10px;
    text-align:center;
    margin-bottom:15px;
    ">
    <h3 style="color:#0F172A;margin:0;">
     Prediction Completed
    </h3>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
    f"""
    <div style="
    background:#60A5FA;
    padding:25px;
    border-radius:15px;
    text-align:center;
    box-shadow:0px 0px 20px rgba(96,165,250,0.4);
    ">
    <h2 style="color:#0F172A;">
    Estimated Price
    </h2>

    <h1 style="color:#0F172A;">
    ₹ {prediction:,.0f}
    </h1>

    </div>
    """,
    unsafe_allow_html=True
)