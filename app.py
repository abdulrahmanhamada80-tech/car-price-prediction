import streamlit as st
from model.predict import predict_price, load_options, load_metrics

st.set_page_config(page_title="Used Car Price Predictor", page_icon="🚗")

options = load_options()
metrics = load_metrics()

ACCIDENT_CHOICES = {
    "No accident reported": "None reported",
    "At least 1 accident or damage reported": "At least 1 accident or damage reported",
    "Not sure": "Unknown",
}

TITLE_CHOICES = {
    "Clean title": "Yes",
    "Not stated / not sure": "Unknown",
}

with st.sidebar:
    st.header("About")
    st.write(
        "This app predicts the price of a used car using Machine Learning. "
        "It was trained on about 4,000 car listings from cars.com (USA, prices in USD)."
    )
    st.subheader("Model Performance (Test Set)")
    st.write(f"**MAE:** ${metrics['MAE']:,.0f}")
    st.write(f"**RMSE:** ${metrics['RMSE']:,.0f}")
    st.write(f"**R² Score:** {metrics['R2']:.2f}")
    st.caption(
        "Note: The model works best for normal used cars. "
        "For very expensive luxury/exotic cars (above $200,000), it is less accurate."
    )

st.title("🚗 Used Car Price Predictor")
st.write("Enter the car details below and click **Predict Price**.")

brands = sorted(options["brands"])
col1, col2 = st.columns(2)
brand = col1.selectbox(
    "Brand",
    brands,
    index=brands.index("Toyota") if "Toyota" in brands else 0,
)
model_year = col2.number_input(
    "Model Year",
    min_value=options["year_min"],
    max_value=options["year_max"],
    value=min(2018, options["year_max"]),
    step=1,
)

col1, col2 = st.columns(2)
mileage = col1.number_input("Mileage (miles)", min_value=0, max_value=500_000, value=60_000, step=1_000)
fuel_type = col2.selectbox("Fuel Type", options["fuel_types"])

col1, col2 = st.columns(2)
accident_label = col1.selectbox("Accident History", list(ACCIDENT_CHOICES.keys()))
title_label = col2.selectbox("Title", list(TITLE_CHOICES.keys()))

if st.button("Predict Price", type="primary"):
    car_data = {
        "brand": brand,
        "model_year": model_year,
        "mileage": mileage,
        "fuel_type": fuel_type,
        "accident": ACCIDENT_CHOICES[accident_label],
        "clean_title": TITLE_CHOICES[title_label],
    }

    price = predict_price(car_data)

    st.divider()
    st.metric("Estimated Price", f"${price:,.0f}")
    if price > 150_000:
        st.warning("This is a very expensive car. The model has few examples like this, so take the estimate with caution.")
