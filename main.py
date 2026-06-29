import streamlit as st
from streamlit_option_menu import option_menu
import pickle
import warnings
import pandas as pd
import plotly.express as px
from io import StringIO
import requests
import numpy as np
from sklearn.preprocessing import StandardScaler
from codebase.dashboard_graphs import MaternalHealthDashboard

maternal_model = pickle.load(open("model/finalized_maternal_model.sav", "rb"))
fetal_model = pickle.load(open("model/fetal_health_classifier.sav", "rb"))

with st.sidebar:
    st.title("EndMomMort")
    st.write("Choose an option from the menu below to get started.")

    selected = option_menu(
        "EndMomMort",
        [
            "About us",
            "Pregnancy Risk Prediction",
            "Fetal Health Prediction",
            "Dashboard",
        ],
        icons=[
            "chat-square-text",
            "hospital",
            "capsule-pill",
            "clipboard-data",
        ],
        default_index=0,
    )

# ---------------- ABOUT ---------------- #

if selected == "About us":

    st.title("Welcome to EndMomMort")

    st.write(
        "At **EndMomMort**, our mission is to support maternal and fetal healthcare through intelligent "
        "AI-driven risk prediction. Our platform analyzes key clinical parameters to assess pregnancy-related "
        "risks and fetal health, enabling early intervention and informed clinical decision-making."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.header("1. Pregnancy Risk Prediction")

        st.write(
        "Our Pregnancy Risk Prediction module analyzes maternal health parameters such as age, blood glucose level, "
        "blood pressure, heart rate, and body temperature. Based on these inputs, the system predicts pregnancy risk "
        "to support early detection and timely medical intervention. This helps healthcare professionals provide "
        "appropriate care and improve maternal health outcomes.")
        st.image(
            "graphics/pregnancy_risk_image.jpg",
            caption="Pregnancy Risk Prediction",
            use_column_width=True,
        )

    with col2:

        st.header("2. Fetal Health Prediction")

        st.write(
        "Our Fetal Health Prediction module evaluates fetal well-being using cardiotocography (CTG) measurements "
        "and key clinical indicators. Based on these inputs, the system classifies fetal health as **Normal**, "
        "**Suspect**, or **Pathological**, supporting early diagnosis and timely clinical decision-making. "
        "This enables healthcare professionals to take preventive action and improve pregnancy outcomes."
)
        st.image(
            "graphics/fetal_health_image.jpg",
            caption="Fetal Health Prediction",
            use_column_width=True,
        )

    st.header("3. Dashboard")

    st.write(
        "The dashboard provides interactive visualizations of maternal healthcare statistics, prediction outcomes, "
        "and health trends, helping healthcare professionals make informed decisions."
    )

    st.write(
        "Thank you for using **EndMomMort**. Our goal is to improve maternal and neonatal healthcare through "
        "AI-powered predictive analytics and early risk identification."
    )

# ---------------- MATERNAL ---------------- #

if selected == "Pregnancy Risk Prediction":

    st.title("Pregnancy Risk Prediction")

    st.caption(
        "Predict the likelihood of pregnancy-related complications using maternal health indicators."
    )

    st.write(
        "This module analyzes age, blood glucose level, blood pressure, body temperature, and heart rate "
        "to estimate pregnancy risk and support timely medical intervention."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.text_input("Age")

    with col2:
        diastolicBP = st.text_input("Diastolic Blood Pressure (mmHg)")

    with col3:
        BS = st.text_input("Blood Glucose (mmol/L)")

    with col1:
        bodyTemp = st.text_input("Body Temperature (°C)")

    with col2:
        heartRate = st.text_input("Heart Rate (bpm)")

    scale_X = pickle.load(open("model/scaler_maternal_model.sav", "rb"))

    with col1:

        if st.button("Predict Pregnancy Risk"):

            with warnings.catch_warnings():

                warnings.simplefilter("ignore")

                input_data = np.array([[
                    float(age),
                    float(diastolicBP),
                    float(BS),
                    float(bodyTemp),
                    float(heartRate)
                    ]])
                input_scaled = scale_X.transform(input_data)

                predicted_risk = maternal_model.predict(input_scaled)

            st.subheader("Prediction Result")

            if predicted_risk[0] == 0:
                st.success("Low Risk")

            elif predicted_risk[0] == 1:
                st.warning("Medium Risk")

            else:
                st.error("High Risk")

    with col2:
        if st.button("Clear"):
            st.rerun()

# ---------------- FETAL ---------------- #

if selected == "Fetal Health Prediction":

    st.title("Fetal Health Prediction")

    st.caption(
        "Assess fetal well-being using cardiotocography (CTG) measurements."
    )

    st.write(
        "This module analyzes cardiotocography (CTG) parameters to classify fetal health as "
        "**Normal**, **Suspect**, or **Pathological**."
    )

    col1, col2, col3 = st.columns(3) 
    with col1:
        BaselineValue = st.text_input("Baseline Value")

    with col2:
        Accelerations = st.text_input("Accelerations")

    with col3:
        fetal_movement = st.text_input("Fetal Movement")

    with col1:
        uterine_contractions = st.text_input("Uterine Contractions")

    with col2:
        light_decelerations = st.text_input("Light Decelerations")

    with col3:
        severe_decelerations = st.text_input("Severe Decelerations")

    with col1:
        prolonged_decelerations = st.text_input("Prolonged Decelerations")

    with col2:
        abnormal_short_term_variability = st.text_input(
            "Abnormal Short-Term Variability"
        )

    with col3:
        mean_value_of_short_term_variability = st.text_input(
            "Mean Short-Term Variability"
        )

    with col1:
        percentage_of_time_with_abnormal_long_term_variability = st.text_input(
            "Percentage of Time with ALTV"
        )

    with col2:
        mean_value_of_long_term_variability = st.text_input(
            "Mean Long-Term Variability"
        )

    with col3:
        histogram_width = st.text_input("Histogram Width")

    with col1:
        histogram_min = st.text_input("Histogram Minimum")

    with col2:
        histogram_max = st.text_input("Histogram Maximum")

    with col3:
        histogram_number_of_peaks = st.text_input("Histogram Number of Peaks")

    with col1:
        histogram_number_of_zeroes = st.text_input("Histogram Number of Zeroes")

    with col2:
        histogram_mode = st.text_input("Histogram Mode")

    with col3:
        histogram_mean = st.text_input("Histogram Mean")

    with col1:
        histogram_median = st.text_input("Histogram Median")

    with col2:
        histogram_variance = st.text_input("Histogram Variance")

    with col3:
        histogram_tendency = st.text_input("Histogram Tendency")

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Predict Fetal Health"):

            with warnings.catch_warnings():
                warnings.simplefilter("ignore")

                predicted_risk = fetal_model.predict([[
                    float(BaselineValue),
                    float(Accelerations),
                    float(fetal_movement),
                    float(uterine_contractions),
                    float(light_decelerations),
                    float(severe_decelerations),
                    float(prolonged_decelerations),
                    float(abnormal_short_term_variability),
                    float(mean_value_of_short_term_variability),
                    float(percentage_of_time_with_abnormal_long_term_variability),
                    float(mean_value_of_long_term_variability),
                    float(histogram_width),
                    float(histogram_min),
                    float(histogram_max),
                    float(histogram_number_of_peaks),
                    float(histogram_number_of_zeroes),
                    float(histogram_mode),
                    float(histogram_mean),
                    float(histogram_median),
                    float(histogram_variance),
                    float(histogram_tendency)
             ]])

            st.subheader("Prediction Result")

            if predicted_risk[0] == 0:
                st.success("Normal")

            elif predicted_risk[0] == 1:
                st.warning("Suspect")

            else:
                st.error("Pathological")

    with col2:
        if st.button("Clear Fetal Inputs"):
            st.rerun()

if selected == "Dashboard":

    api_key = "579b464db66ec23bdd00000139b0d95a6ee4441c5f37eeae13f3a0b2"

    api_endpoint = (
        f"https://api.data.gov.in/resource/"
        f"6d6a373a-4529-43e0-9cff-f39aa8aa5957"
        f"?api-key={api_key}&format=csv"
    )

    st.title("Maternal Health Dashboard")

    st.caption(
        "Visualize maternal healthcare statistics and institutional delivery trends."
    )

    st.write(
        "This dashboard presents interactive visualizations of maternal healthcare "
        "performance across different regions. The charts highlight institutional "
        "deliveries, healthcare coverage, and related indicators, helping users "
        "understand trends and assess maternal healthcare outcomes."
    )

    dashboard = MaternalHealthDashboard(api_endpoint)

    dashboard.create_bubble_chart()

    with st.expander("About the Bubble Chart"):
        st.write(dashboard.get_bubble_chart_data())

    dashboard.create_pie_chart()

    with st.expander("About the Pie Chart"):
        st.write(dashboard.get_pie_graph_data())