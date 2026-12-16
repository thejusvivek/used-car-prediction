import pickle
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Used Car Price Predictor",
    page_icon="🚗",
)

@st.cache_resource
def load_model():
    with open("model (1).pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# --- Sidebar: Project Details ---
with st.sidebar:
    st.header("📋 Project Details")
    st.subheader("About Project")
    st.write(
        "This project predicts the selling price of a used car based on its "
        "features using a Machine Learning model."
    )
    st.write(
        "The model was trained using historical used car data and the "
        "Linear Regression algorithm."
    )
    st.subheader("🛠️ Technologies Used")
    st.markdown(
        """
        * Python
        * Streamlit
        * Pandas & NumPy
        * Scikit-learn
        """
    )

# --- Main Area: Title, Inputs & Prediction ---
st.title("🚗 Used Car Price Prediction")
st.write("This application predicts used car selling price (in ₹ Lakhs) based on vehicle details.")

present_price = st.number_input(
    "Enter Present Showroom Price (₹ Lakhs)",
    min_value=0.1,
    max_value=100.0,
    value=5.5,
    step=0.1,
)
kms_driven = st.number_input(
    "Enter Kilometers Driven",
    min_value=0,
    max_value=1000000,
    value=35000,
    step=1000,
)
car_age = st.number_input(
    "Enter Car Age (Years)",
    min_value=0,
    max_value=30,
    value=5,
    step=1,
)
owner = st.selectbox("Select Number of Previous Owners", options=[0, 1, 3])
fuel_type = st.selectbox("Select Fuel Type", options=["Petrol", "Diesel", "CNG"])
seller_type = st.selectbox("Select Seller Type", options=["Dealer", "Individual"])
transmission = st.selectbox("Select Transmission", options=["Manual", "Automatic"])

if st.button("Predict Price"):
    input_df = pd.DataFrame([{
        "Present_Price": present_price,
        "Kms_Driven": kms_driven,
        "Owner": owner,
        "Car_Age": car_age,
        "Fuel_Type_Diesel": 1 if fuel_type == "Diesel" else 0,
        "Fuel_Type_Petrol": 1 if fuel_type == "Petrol" else 0,
        "Seller_Type_Individual": 1 if seller_type == "Individual" else 0,
        "Transmission_Manual": 1 if transmission == "Manual" else 0,
    }])

    if hasattr(model, "feature_names_in_"):
        input_df = input_df.reindex(columns=model.feature_names_in_, fill_value=0)

    prediction = max(0.0, float(model.predict(input_df)[0]))
    st.success(f"Predicted Selling Price: ₹ {prediction:.2f} Lakhs")