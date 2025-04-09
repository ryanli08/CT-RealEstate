import streamlit as st
import pickle
import numpy as np
import pandas as pd


# Load the model
def load_model():
    with open('ML/address_model.pkl', 'rb') as file:
        address_model = pickle.load(file)
    return address_model

def load_encoded_columns():
    with open('ML/address_model_predictors.pkl', 'rb') as file:
        X_encoded_columns = pickle.load(file)
    return X_encoded_columns

def load_address_records():
    address_records = pd.read_csv('ML/latest_records_by_address.csv')
    return address_records

def predict_price(address_model, address, target_year, address_records, X_encoded_columns):
    df = address_records
    property_sales = df[(df['Address'] == address)]
    if property_sales.empty:
        return (-1, None, None)

    latest = property_sales.iloc[0]
    sale_year = latest['Year']
    sale_price = latest['Sale Amount']
    years_ahead = target_year - sale_year

    input_dict = {
        'Sale Amount': sale_price,
        'Year': sale_year,
        'Years Ahead': years_ahead,
        'Property Type': latest['Property Type'],
        'Residential Type': latest['Residential Type'],
        'Town': latest['Town']
    }

    X_new = pd.DataFrame([input_dict])
    X_new_encoded = pd.get_dummies(X_new, columns=['Property Type', 'Residential Type', 'Town'])
    X_new_encoded = X_new_encoded.reindex(columns=X_encoded_columns, fill_value=0)
    return (address_model.predict(X_new_encoded)[0], sale_year, sale_price)

def show_ml_page():
    st.title("Connecticut Housing Price Prediction")
    st.write("This page allows you to make predictions using the ML model.")

    address_model = load_model()
    address_records = load_address_records()
    X_encoded_columns = load_encoded_columns()
    address = st.text_input("Enter the address:")
    eligible_years = [2024+i for i in range(5)]
    target_year = st.selectbox("Select the year:", list(eligible_years))
    (predicted_price, last_sale_year, last_sale_price) = predict_price(address_model, address, target_year, address_records, X_encoded_columns)

    if st.button("Predict"):
        if predicted_price == -1:
            st.error(f"No records found for address: {address}")
        else:
            st.subheader(f"The predicted price for {address} in {target_year} is: ${predicted_price:,.2f}")
            st.write(f"Last sale year: {last_sale_year} at price: ${last_sale_price:,.2f}")
            st.write("This prediction is based on the latest available data and the ML model.")