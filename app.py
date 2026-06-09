import streamlit as st
import joblib
import numpy as np

# Load the trained model
model = joblib.load('life_expectancy_model.pkl')
scaler = joblib.load('scaler.pkl')

st.title('Life Expectancy Prediction')
st.write('Enter the following details to predict life expectancy:')

# Input fields for user
adult_mortality = st.radio('Adult Mortality', options=["Low (100)", "Medium (200)", "High (400)"])
adult_mortality = 100 if adult_mortality == "Low (100)" else 200 if adult_mortality == "Medium (200)" else 400
infant_deaths = st.radio('Infant Deaths', options=["Low (10)", "Medium (50)", "High (100)"])
infant_deaths = 10 if infant_deaths == "Low (10)" else 50 if infant_deaths == "Medium (50)" else 100
alchol = st.number_input('Alcohol Consumption (liters per capita)', 0.0, 20.0, step=4.0)
percentage_expenditure = st.number_input('Percentage Expenditure on Health', 0.0, 20000.0, step=100.0)
hepatitis_b = st.radio('Hepatitis B Immunization', options=["Low (50%)", "Medium (75%)", "High (100%)"])
hepatitis_b = 50 if hepatitis_b == "Low (50%)" else 75 if hepatitis_b == "Medium (75%)" else 100
measles = st.number_input('Measles Cases', 0, 100000, step=1000)
bmi = st.number_input('Body Mass Index (BMI)', 0.0, 50.0, step=25.0)
under_five_deaths = st.radio('Under-Five Deaths', options=["Low (10)", "Medium (50)", "High (200)"])
under_five_deaths = 10 if under_five_deaths == "Low (10)" else 50 if under_five_deaths == "Medium (50)" else 200
polio = st.radio('Polio Immunization', options=["Low (50%)", "Medium (75%)", "High (100%)"])
polio = 50 if polio == "Low (50%)" else 75 if polio == "Medium (75%)" else 100
total_expenditure = st.number_input('Total Expenditure on Health', 0.0, 20000.0, step=100.0)
diptheria = st.radio('Diphtheria Immunization', options=["Low (50%)", "Medium (75%)", "High (100%)"])
diptheria = 50 if diptheria == "Low (50%)" else 75 if diptheria == "Medium (75%)" else 100
hiv_aids = st.number_input('HIV/AIDS Cases', 0.0, 100.0, step=10.0)
gdp = st.number_input('GDP per Capita', 0.0, 100000.0, step=1000.0)
population = st.number_input('Population', 0, 1000000000, step=1000000)
thinness_1_19_years = st.number_input('Thinness (1-19 years)', 0.0, 50.0, step=25.0)
thinness_5_9_years = st.number_input('Thinness (5-9 years)', 0.0, 50.0, step=25.0)
income_composition_of_resources = st.number_input('Income Composition of Resources', 0.0, 1.0, step=0.5)
schooling = st.number_input('Schooling (years)', 0.0, 20.0, step=10.0)
status = st.selectbox("Country Status", options=["Developing", "Developed"])
status_val = 0 if status == "Developing" else 1

# Predict button
if st.button('Predict Life Expectancy'):
    # Prepare the input data
    input_data = np.array([[adult_mortality, infant_deaths, alchol, percentage_expenditure, hepatitis_b,
                            measles, bmi, under_five_deaths, polio, total_expenditure,
                            diptheria, hiv_aids, gdp, population, thinness_1_19_years,
                            thinness_5_9_years, income_composition_of_resources,
                            schooling, status_val]])
    
    # Scale the input data
    input_data_scaled = scaler.transform(input_data)
    
    # Make prediction
    prediction = model.predict(input_data_scaled)
    
    st.write(f'Predicted Life Expectancy: {prediction[0]:.2f} years')