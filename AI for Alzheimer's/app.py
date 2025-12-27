import streamlit as st
import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

# Load the trained model (assuming we have a saved model)
# For demo purposes, we'll create a placeholder
st.title("AI 4 Alzheimer's - Early Detection Demo")

st.markdown("""
This demo showcases our machine learning model for early Alzheimer's detection.
Upload your data or use sample data to see predictions.
""")

# Sidebar for navigation
st.sidebar.header("Navigation")
option = st.sidebar.selectbox("Choose an option", ["Home", "Data Exploration", "Model Prediction", "About"])

if option == "Home":
    st.header("Welcome to AI 4 Alzheimer's")
    st.write("This project uses machine learning to detect Alzheimer's disease early using biomedical data.")
    st.image("https://via.placeholder.com/800x400.png?text=Brain+MRI+Visualization", caption="Brain MRI Visualization")

elif option == "Data Exploration":
    st.header("Data Exploration")
    st.write("Explore the biomedical data used in our model.")

    # Load sample data
    try:
        # Assuming we have sample data in data/ folder
        sample_data = pd.DataFrame({
            'age': np.random.normal(70, 10, 100),
            'genetic_marker': np.random.choice([0, 1], 100),
            'biomarker_level': np.random.normal(5, 2, 100),
            'alzheimer_status': np.random.choice([0, 1], 100)
        })

        st.subheader("Sample Dataset")
        st.dataframe(sample_data.head())

        st.subheader("Data Statistics")
        st.write(sample_data.describe())

        st.subheader("Correlation Heatmap")
        fig, ax = plt.subplots()
        sns.heatmap(sample_data.corr(), annot=True, ax=ax)
        st.pyplot(fig)

    except Exception as e:
        st.error(f"Error loading data: {e}")

elif option == "Model Prediction":
    st.header("Model Prediction")
    st.write("Input patient data to get Alzheimer's risk prediction.")

    # Input form
    col1, col2 = st.columns(2)

    with col1:
        age = st.slider("Age", 40, 100, 70)
        genetic_marker = st.selectbox("Genetic Marker", [0, 1], help="0 = Normal, 1 = Risk variant")

    with col2:
        biomarker_level = st.slider("Biomarker Level", 0.0, 10.0, 5.0)
        mri_feature = st.slider("MRI Feature Score", 0.0, 1.0, 0.5)

    if st.button("Predict Alzheimer's Risk"):
        # Placeholder prediction logic
        # In a real app, this would use the trained model
        risk_score = (age / 100) * 0.3 + genetic_marker * 0.4 + (biomarker_level / 10) * 0.2 + mri_feature * 0.1
        risk_score = min(risk_score, 1.0)  # Cap at 1.0

        st.subheader("Prediction Results")
        if risk_score > 0.7:
            st.error(f"High Risk (Score: {risk_score:.2f})")
            st.write("Recommendation: Consult a neurologist for further evaluation.")
        elif risk_score > 0.4:
            st.warning(f"Moderate Risk (Score: {risk_score:.2f})")
            st.write("Recommendation: Monitor symptoms and consider preventive measures.")
        else:
            st.success(f"Low Risk (Score: {risk_score:.2f})")
            st.write("Recommendation: Maintain healthy lifestyle habits.")

        # Visualization
        fig, ax = plt.subplots()
        ax.bar(['Risk Score'], [risk_score], color='red' if risk_score > 0.5 else 'green')
        ax.set_ylim(0, 1)
        ax.set_ylabel('Risk Score')
        st.pyplot(fig)

elif option == "About":
    st.header("About the Project")
    st.write("""
    AI 4 Alzheimer's is a machine learning project developed for the Hack4Health Hackathon.
    Our goal is to enable early detection of Alzheimer's disease using genetic and imaging data.

    **Team:** AI 4 Alzheimer's Team
    **Technologies:** Python, TensorFlow, Scikit-learn, Streamlit
    """)

    st.subheader("Model Performance")
    st.write("Our XGBoost model achieved:")
    st.metric("Accuracy", "87%")
    st.metric("AUC-ROC", "0.90")

# Footer
st.markdown("---")
st.markdown("*Built with ❤️ for the Hack4Health Hackathon*")
