import streamlit as st
import numpy as np
import joblib
import matplotlib.pyplot as plt
from fpdf import FPDF
from io import BytesIO
import os

st.set_page_config(layout="wide")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, "model", "crop_model.pkl")
results_path = os.path.join(BASE_DIR, "model", "model_results.pkl")

model = joblib.load(model_path)
results = joblib.load(results_path)

st.title("🌾 Intelligent Crop Recommendation System")

# Sidebar Inputs
st.sidebar.header("Input Parameters")
N = st.sidebar.number_input("Nitrogen", min_value=0)
P = st.sidebar.number_input("Phosphorus", min_value=0)
K = st.sidebar.number_input("Potassium", min_value=0)
temperature = st.sidebar.number_input("Temperature")
humidity = st.sidebar.number_input("Humidity")
ph = st.sidebar.number_input("pH")
rainfall = st.sidebar.number_input("Rainfall")

input_data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])

if st.sidebar.button("Predict"):

    prediction = model.predict(input_data)[0]
    proba = model.predict_proba(input_data)
    confidence = round(np.max(proba) * 100, 2)

    st.success(f"Recommended Crop: {prediction}")
    st.info(f"Confidence Score: {confidence}%")

    # Model Comparison Table
    st.subheader("Model Comparison")
    st.table(results)

    # Feature Importance
    if hasattr(model, "feature_importances_"):
        st.subheader("Feature Importance")
        features = ["N","P","K","Temp","Humidity","pH","Rainfall"]
        importance = model.feature_importances_

        fig, ax = plt.subplots()
        ax.bar(features, importance)
        plt.xticks(rotation=45)
        st.pyplot(fig)

    # Fertilizer Suggestion
    st.subheader("Fertilizer Suggestion")
    if N < 50:
        st.write("• Add Nitrogen-rich fertilizer")
    if P < 40:
        st.write("• Add Phosphate fertilizer")
    if K < 40:
        st.write("• Add Potash fertilizer")

    # -------- SIMPLE PDF GENERATION --------
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Crop Recommendation Report", ln=True, align="C")
    pdf.ln(10)

    pdf.cell(200, 10, txt=f"Recommended Crop: {prediction}", ln=True)
    pdf.cell(200, 10, txt=f"Confidence: {confidence}%", ln=True)
    pdf.ln(5)

    pdf.cell(200, 10, txt="Input Values:", ln=True)
    pdf.cell(200, 10, txt=f"N={N}, P={P}, K={K}", ln=True)
    pdf.cell(200, 10, txt=f"Temperature={temperature}", ln=True)
    pdf.cell(200, 10, txt=f"Humidity={humidity}", ln=True)
    pdf.cell(200, 10, txt=f"pH={ph}", ln=True)
    pdf.cell(200, 10, txt=f"Rainfall={rainfall}", ln=True)

    pdf_output = pdf.output(dest="S").encode("latin-1")

    st.download_button(
        label="Download PDF Report",
        data=pdf_output,
        file_name="Crop_Recommendation_Report.pdf",
        mime="application/pdf"
    )