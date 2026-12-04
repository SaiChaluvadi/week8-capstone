
import streamlit as st
import pandas as pd
import joblib

from sklearn.datasets import load_breast_cancer

# Load dataset information
data = load_breast_cancer()

X = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

# Load trained Week 6 model
model = joblib.load("model.pkl")

# Page settings
st.set_page_config(
    page_title="Breast Cancer Prediction",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Breast Cancer Prediction")
st.write(
    "Week 8 Capstone - GetIntern Machine Learning"
)

st.info(
    "This is an educational machine learning "
    "project, not a medical diagnosis."
)

st.subheader("Enter Feature Values")

input_values = {}

# Create input fields for all 30 features
for feature in X.columns:

    minimum = float(X[feature].min())
    maximum = float(X[feature].max())
    default = float(X[feature].median())

    input_values[feature] = st.number_input(
        feature,
        min_value=minimum,
        max_value=maximum,
        value=default,
        format="%.4f"
    )

# Prediction button
if st.button("Predict"):

    input_data = pd.DataFrame(
        [input_values],
        columns=X.columns
    )

    prediction = model.predict(input_data)[0]

    if prediction == 0:
        st.error("Predicted class: Malignant")
    else:
        st.success("Predicted class: Benign")

    # Show prediction probabilities
    probabilities = model.predict_proba(input_data)[0]

    st.subheader("Prediction Probability")

    probability_data = pd.DataFrame({
        "Class": data.target_names,
        "Probability": probabilities
    })

    st.dataframe(
        probability_data,
        use_container_width=True
    )
