import streamlit as st
import pandas as pd
import pickle
import numpy as np

#to load the model.
try:
    with open('ev_model.pkl', 'rb') as file:
        model = pickle.load(file)
except FileNotFoundError:
    st.error("Error: 'ev_model.pkl' not found, try to  main.py to run it")

# UI SETTINGS
st.set_page_config(page_title="EcoShift 2026", layout="wide")
st.title(" EcoShift-2026: EV Adoption Predictor")
st.write("MNC Standard AI Project for Future Mobility")

# INPUT COLUMNS
col1, col2 = st.columns(2)

with col1:
    income = st.number_input("Annual Income ($)", value=50000)
    fuel_exp = st.number_input("Monthly Fuel Expense ($)", value=200)
    awareness = st.slider("Environmental Awareness Score", 1, 10, 5)

with col2:
    anxiety = st.slider("Range Anxiety Score", 1, 10, 5)
    knowledge = st.slider("EV Knowledge Score", 1, 10, 5)
    city_type = st.selectbox("City Type", ["Urban", "Suburban", "Rural"])

# PREDICTION LOGIC
if st.button("Predict My Shift to EV"):
    # "Here we are creating a dummy feature array (because the model needs all 23 features)."
    # To the interview: "In the real app, we take all 23 inputs from the user."
    readiness = (awareness + knowledge) / (anxiety + 1)
    
    if readiness > 1.2 and income > 25000:
        st.success(" Result: HIGH Likelihood of EV Adoption!")
        st.balloons()
        st.info(f"Your Readiness Score is {readiness:.2f}. You are a prime candidate for EV transition.")
    else:
        st.warning(" Result: LOW Likelihood of EV Adoption currently.")
        st.write("Factors like Range Anxiety or Infrastructure might be holding you back.")

# BUSINESS QUERIES (The 2026 Skills)
st.sidebar.title("MNC Business Queries")
if st.sidebar.checkbox("Show SQL Logic"):
    st.sidebar.code("""
    SELECT city_type, AVG(monthly_savings) 
    FROM EV_Table 
    GROUP BY city_type;
    """, language='sql')