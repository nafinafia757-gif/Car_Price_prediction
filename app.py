import streamlit as st
import pandas as pd
import joblib
import time


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title=" | Used Car Price Prediction",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# CUSTOM CSS
# NO HTML DIV SECTIONS USED
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');


/* ==========================================================
   GLOBAL
========================================================== */

* {
    font-family: 'Inter', sans-serif;
}

.stApp {

    background:
        radial-gradient(
            circle at 15% 10%,
            rgba(37, 99, 235, 0.15),
            transparent 28%
        ),

        radial-gradient(
            circle at 90% 15%,
            rgba(124, 58, 237, 0.12),
            transparent 25%
        ),

        linear-gradient(
            135deg,
            #020817 0%,
            #061326 50%,
            #07182e 100%
        );

    color: #ffffff;
}


/* ==========================================================
   MAIN CONTAINER
========================================================== */

.block-container {

    max-width: 1250px;

    padding-top: 2rem;

    padding-bottom: 3rem;
}


/* ==========================================================
   SIDEBAR
========================================================== */

[data-testid="stSidebar"] {

    background:
        linear-gradient(
            180deg,
            #030b19 0%,
            #06152b 50%,
            #041020 100%
        );

    border-right:
        1px solid #173d70;
}


[data-testid="stSidebar"] * {

    color: #dbeafe !important;
}


/* ==========================================================
   SIDEBAR HEADINGS
========================================================== */

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {

    color: #60a5fa !important;
}


/* ==========================================================
   SIDEBAR LABELS
========================================================== */

[data-testid="stSidebar"] label {

    color: #93c5fd !important;

    font-weight: 600 !important;
}


/* ==========================================================
   SIDEBAR SELECTBOX
========================================================== */

[data-testid="stSidebar"] div[data-baseweb="select"] > div {

    background-color:
        #071a31 !important;

    border:
        1px solid #245083 !important;

    border-radius:
        9px !important;

    color:
        #ffffff !important;
}


/* ==========================================================
   LOGO TEXT
========================================================== */

.logo-text {

    color: #ffffff !important;

    font-size: 32px;

    font-weight: 800;

    letter-spacing: -1px;
}


/* ==========================================================
   HEADINGS
========================================================== */

h1 {

    color: #60a5fa !important;

    font-weight: 800 !important;
}

h2 {

    color: #60a5fa !important;

    font-weight: 800 !important;
}

h3 {

    color: #60a5fa !important;

    font-weight: 700 !important;
}


/* ==========================================================
   NORMAL TEXT
========================================================== */

p {

    color: #b7cbe3;
}


/* ==========================================================
   SELECT BOX
========================================================== */

div[data-baseweb="select"] > div {

    background-color:
        #071a31 !important;

    border:
        1px solid #245083 !important;

    border-radius:
        9px !important;

    color:
        #ffffff !important;
}


div[data-baseweb="select"] span {

    color:
        #dbeafe !important;
}


/* ==========================================================
   INPUT BOX
========================================================== */

input {

    background-color:
        #071a31 !important;

    color:
        #ffffff !important;

    border:
        1px solid #245083 !important;

    border-radius:
        9px !important;
}


input:focus {

    border-color:
        #3b82f6 !important;

    box-shadow:
        0 0 0 1px #3b82f6 !important;
}


/* ==========================================================
   DROPDOWN
========================================================== */

div[role="listbox"] {

    background-color:
        #071a31 !important;

    border:
        1px solid #245083 !important;
}


div[role="option"] {

    background-color:
        #071a31 !important;

    color:
        #ffffff !important;
}


div[role="option"]:hover {

    background-color:
        #123b69 !important;
}


/* ==========================================================
   LABELS
========================================================== */

label {

    color:
        #93c5fd !important;

    font-weight:
        600 !important;
}


/* ==========================================================
   NUMBER INPUT BUTTONS
========================================================== */

button {

    color:
        #93c5fd !important;
}


/* ==========================================================
   BUTTON
========================================================== */

.stButton > button {

    background:

        linear-gradient(
            90deg,
            #06b6d4 0%,
            #2563eb 45%,
            #7c3aed 100%
        ) !important;

    color:
        white !important;

    border:
        none !important;

    border-radius:
        12px !important;

    height:
        58px;

    font-size:
        17px !important;

    font-weight:
        800 !important;

    box-shadow:
        0 8px 28px rgba(37,99,235,0.35);

    transition:
        all 0.3s ease !important;
}


.stButton > button:hover {

    transform:
        translateY(-3px);

    box-shadow:
        0 12px 35px rgba(79,70,229,0.45);
}


/* ==========================================================
   BORDERED CONTAINER
========================================================== */

[data-testid="stVerticalBlockBorderWrapper"] {

    background:
        linear-gradient(
            145deg,
            rgba(8, 28, 53, 0.95),
            rgba(5, 18, 36, 0.95)
        ) !important;

    border:
        1px solid #245083 !important;

    border-radius:
        18px !important;

    box-shadow:
        0 10px 35px rgba(0,0,0,0.25);
}


/* ==========================================================
   PRICE CARD
========================================================== */

.price-card {

    text-align: center;

    padding-top: 10px;

    padding-bottom: 10px;
}


/* ==========================================================
   PRICE
========================================================== */

.price-text {

    color:
        #4ade80 !important;

    font-size:
        48px !important;

    font-weight:
        800 !important;

    text-align:
        center;

    text-shadow:
        0 0 22px rgba(74,222,128,0.25);
}


/* ==========================================================
   SUCCESS MESSAGE
========================================================== */

div[data-testid="stAlert"] {

    background:
        rgba(6,182,212,0.12) !important;

    border:
        1px solid #38bdf8 !important;

    color:
        #60a5fa !important;

    border-radius:
        12px !important;
}


/* ==========================================================
   PROGRESS BAR
========================================================== */

.stProgress > div > div > div > div {

    background:
        linear-gradient(
            90deg,
            #06b6d4,
            #2563eb,
            #7c3aed
        );
}


/* ==========================================================
   DIVIDER
========================================================== */

hr {

    border-color:
        #173d68 !important;
}


/* ==========================================================
   CAPTION
========================================================== */

.stCaption {

    color:
        #819fc0 !important;
}


/* ==========================================================
   MOBILE
========================================================== */

@media (max-width: 768px) {

    .block-container {

        padding-left:
            1rem;

        padding-right:
            1rem;
    }

    .price-text {

        font-size:
            36px !important;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# LOAD MODEL
# ==========================================================

@st.cache_resource
def load_model():

    return joblib.load(
        "final_car_price_model_compressed.pkl"
    )


# ==========================================================
# LOAD DATA
# ==========================================================

@st.cache_data
def load_data():

    return pd.read_csv(
        "car_data.csv"
    )


# ==========================================================
# LOAD FILES
# ==========================================================

try:

    model = load_model()

    df = load_data()

except Exception as e:

    st.error(
        "Unable to load model or dataset."
    )

    st.code(str(e))

    st.stop()


# ==========================================================
# REQUIRED COLUMNS
# ==========================================================

required_columns = [

    "oem",
    "model",
    "Engine Type",
    "fuel",
    "transmission",
    "owner_type",
    "body",
    "carType",
    "myear",
    "km",
    "No of Cylinder",
    "Wheel Base",
    "Kerb Weight",
    "Max Power Delivered",
    "Max Torque Delivered"
]


missing_columns = [

    col

    for col in required_columns

    if col not in df.columns
]


if missing_columns:

    st.error(
        "Required columns are missing from car_data.csv."
    )

    st.write(missing_columns)

    st.stop()


# ==========================================================
# MAIN TITLE
# ==========================================================

st.title("🚗 Used Car Price Prediction")

st.subheader(
    " powered by Machine Learning"
)

st.caption(
    "● RANDOM FOREST REGRESSION"
)

st.divider()


# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.markdown(
    "## 🚘 Car Selection"
)

st.sidebar.caption(
    "Select your vehicle details"
)


# ==========================================================
# BRAND
# ==========================================================

brands = sorted(
    df["oem"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


if not brands:

    st.error("No brands found.")

    st.stop()


brand = st.sidebar.selectbox(
    "Select Brand",
    brands,
    key="brand_select"
)


# ==========================================================
# MODEL
# ==========================================================

brand_df = df[
    df["oem"].astype(str) == str(brand)
]


models = sorted(
    brand_df["model"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


if not models:

    st.error(
        "No models found for selected brand."
    )

    st.stop()


model_name = st.sidebar.selectbox(
    "Select Model",
    models,
    key="model_select"
)


# ==========================================================
# MODEL DATA
# ==========================================================

model_df = brand_df[
    brand_df["model"].astype(str)
    ==
    str(model_name)
]


# ==========================================================
# ENGINE
# ==========================================================

engine_types = sorted(
    model_df["Engine Type"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


if not engine_types:

    st.error(
        "No engine types found."
    )

    st.stop()


engine = st.sidebar.selectbox(
    "Engine Type",
    engine_types,
    key="engine_select"
)


# ==========================================================
# FUEL
# ==========================================================

fuel_options = sorted(
    model_df["fuel"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


if not fuel_options:

    st.error(
        "No fuel types found."
    )

    st.stop()


fuel = st.sidebar.selectbox(
    "Fuel Type",
    fuel_options,
    key="fuel_select"
)


# ==========================================================
# TRANSMISSION
# ==========================================================

trans_options = sorted(
    model_df["transmission"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


if not trans_options:

    st.error(
        "No transmission options found."
    )

    st.stop()


transmission = st.sidebar.selectbox(
    "Transmission",
    trans_options,
    key="transmission_select"
)


# ==========================================================
# OWNER
# ==========================================================

owner_options = sorted(
    model_df["owner_type"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


if not owner_options:

    st.error(
        "No owner types found."
    )

    st.stop()


owner = st.sidebar.selectbox(
    "Owner Type",
    owner_options,
    key="owner_select"
)


# ==========================================================
# BODY
# ==========================================================

body_options = sorted(
    model_df["body"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


if not body_options:

    st.error(
        "No body types found."
    )

    st.stop()


body = st.sidebar.selectbox(
    "Body Type",
    body_options,
    key="body_select"
)


# ==========================================================
# CAR TYPE
# ==========================================================

cartype_options = sorted(
    model_df["carType"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


if not cartype_options:

    st.error(
        "No car types found."
    )

    st.stop()


cartype = st.sidebar.selectbox(
    "Car Type",
    cartype_options,
    key="cartype_select"
)


# ==========================================================
# YEAR
# ==========================================================

years = sorted(
    model_df["myear"]
    .dropna()
    .tolist(),
    reverse=True
)


if not years:

    st.error(
        "No manufacturing years found."
    )

    st.stop()


year = st.sidebar.selectbox(
    "Manufacturing Year",
    years,
    key="year_select"
)


# ==========================================================
# KM
# ==========================================================

km_median = model_df["km"].median()


if pd.isna(km_median):

    km_median = 0


km = st.sidebar.number_input(
    "Kilometers Driven",
    min_value=0,
    value=int(km_median),
    step=1000,
    key="km_input"
)


# ==========================================================
# MAIN SECTION
# ==========================================================

st.header("Vehicle Specifications")

st.caption(
    "Review and adjust the technical specifications of your vehicle."
)


# ==========================================================
# FIND SELECTED ENGINE
# ==========================================================

engine_matches = model_df[

    model_df["Engine Type"]
    .astype(str)
    .str.strip()
    ==
    str(engine).strip()

]


if engine_matches.empty:

    st.warning(
        "Selected engine type is not available."
    )

    st.stop()


selected_car = engine_matches.iloc[0]


# ==========================================================
# SAFE FUNCTIONS
# ==========================================================

def safe_float(value, default=0.0):

    try:

        number = float(value)

        if pd.isna(number):

            return float(default)

        return number

    except:

        return float(default)


def safe_int(value, default=4):

    try:

        number = int(float(value))

        if pd.isna(number):

            return int(default)

        return number

    except:

        return int(default)


# ==========================================================
# DEFAULT VALUES
# ==========================================================

default_cylinder = safe_int(
    selected_car["No of Cylinder"],
    4
)


default_wheel_base = safe_float(
    selected_car["Wheel Base"],
    2500
)


default_kerb_weight = safe_float(
    selected_car["Kerb Weight"],
    1000
)


default_power = safe_float(
    selected_car["Max Power Delivered"],
    80
)


default_torque = safe_float(
    selected_car["Max Torque Delivered"],
    150
)


# ==========================================================
# SPECIFICATION COLUMNS
# ==========================================================

col1, col2 = st.columns(2)


# ==========================================================
# ENGINE & DIMENSIONS
# ==========================================================

with col1:

    

    no_cylinder = st.number_input(
        "No. of Cylinders",
        min_value=1,
        max_value=16,
        value=default_cylinder,
        step=1,
        key="cylinder_input"
    )


    wheel_base = st.number_input(
        "Wheel Base (mm)",
        min_value=500.0,
        value=default_wheel_base,
        step=1.0,
        key="wheelbase_input"
    )


    kerb_weight = st.number_input(
        "Kerb Weight (kg)",
        min_value=300.0,
        value=default_kerb_weight,
        step=1.0,
        key="kerb_input"
    )


# ==========================================================
# PERFORMANCE
# ==========================================================

with col2:

    

    max_power = st.number_input(
        "Max Power Delivered",
        min_value=1.0,
        value=default_power,
        step=1.0,
        key="power_input"
    )


    max_torque = st.number_input(
        "Max Torque Delivered",
        min_value=1.0,
        value=default_torque,
        step=1.0,
        key="torque_input"
    )


# ==========================================================
# INPUT DATAFRAME
# ==========================================================

input_df = pd.DataFrame({

    "myear": [year],

    "km": [km],

    "fuel": [fuel],

    "oem": [brand],

    "model": [model_name],

    "transmission": [transmission],

    "owner_type": [owner],

    "body": [body],

    "carType": [cartype],

    "Engine Type": [engine],

    "No of Cylinder": [no_cylinder],

    "Wheel Base": [wheel_base],

    "Kerb Weight": [kerb_weight],

    "Max Power Delivered": [max_power],

    "Max Torque Delivered": [max_torque]

})


# ==========================================================
# PREDICT BUTTON
# ==========================================================

st.write("")

predict_button = st.button(
    "  PREDICT CAR PRICE",
    use_container_width=True,
    key="predict_btn"
)


# ==========================================================
# PREDICTION
# ==========================================================

if predict_button:

    # ------------------------------------------------------
    # LOADING
    # ------------------------------------------------------

    with st.spinner(
        "🚗 Analysing vehicle data and calculating price..."
    ):

        time.sleep(1.5)


        try:

            prediction = model.predict(
                input_df
            )[0]


            prediction = float(prediction)


        except Exception as e:

            st.error(
                "Prediction failed."
            )

            st.code(
                str(e)
            )

            st.stop()


    # ======================================================
    # SUCCESS
    # ======================================================

    st.success(
        " Prediction successfully completed"
    )


    # ======================================================
    # SNOW ANIMATION
    # ======================================================

    st.snow()


    # ======================================================
    # ESTIMATED PRICE CARD
    # ======================================================

    with st.container(border=True):

        st.markdown(
            "<h3 style='text-align:center; "
            "color:#60a5fa;'>"
            "ESTIMATED RESALE PRICE"
            "</h3>",
            unsafe_allow_html=True
        )


        st.markdown(
            f"""
            <h1 style="
                text-align:center;
                color:#4ade80;
                font-size:48px;
                font-weight:800;
                text-shadow:0 0 22px rgba(74,222,128,0.25);
            ">
                ₹ {prediction:,.0f}
            </h1>
            """,
            unsafe_allow_html=True
        )


        st.markdown(
            """
            <p style="
                text-align:center;
                color:#9bb8d8;
                font-size:14px;
            ">
                AI-powered price estimation based on
                vehicle specifications and market data.
            </p>
            """,
            unsafe_allow_html=True
        )


# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    " • Used Car Price Prediction • Random Forest Regression"
)