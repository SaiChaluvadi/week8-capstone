# Week 8 Capstone Project

## Interactive Machine Learning Prediction Dashboard

**Internship:** GetIntern.in — 8-Week Practical Machine Learning Track  
**Project:** Week 8 Final Capstone — Model Serialization & Streamlit Web App Deployment

## Project Overview

This project takes the Gradient Boosting Classifier developed in Week 6 and deploys it as an interactive web application using Streamlit.

The application loads the serialized machine learning model, accepts feature values from a user, and displays a prediction with class probabilities.

> **Educational notice:** This project is for machine learning learning and demonstration only. It is not a medical diagnosis tool. Please consult a qualified healthcare professional for medical concerns.

## Dataset

- **Dataset:** Breast Cancer Wisconsin dataset
- **Source in notebook:** `sklearn.datasets.load_breast_cancer`
- **Input features:** 30 numeric features
- **Target classes:** Malignant and Benign

## Machine Learning Model

- **Algorithm:** Gradient Boosting Classifier
- **Training/test split:** 80% training and 20% testing
- **Random state:** 42

### Model Performance

Add the actual results from your Week 6 notebook after running model evaluation.

| Metric | Result |
|---|---|
| Accuracy | Add your result |
| Precision | Add your result |
| Recall | Add your result |
| F1-score | Add your result |

Do not enter estimated values. Use the scores printed by your notebook.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Joblib
- Streamlit

## Project Files

```text
week8-capstone/
├── app.py
├── model.pkl
├── requirements.txt
├── Week6_Boosting_Classifier.ipynb
├── README.md
└── dashboard.png
```

`dashboard.png` is the screenshot of the deployed or locally running dashboard. Add it to the repository if you want it displayed below.

## How to Run Locally

1. Clone or download this repository.
2. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Make sure `model.pkl` is in the same folder as `app.py`.
4. Start the Streamlit application:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in the terminal.

## How to Use the Dashboard

1. Open the application.
2. Enter values for the model's input features.
3. Click **Predict**.
4. View the predicted class and prediction probabilities.

## Dashboard Screenshot

Upload your dashboard screenshot to this repository with the filename `dashboard.png`.

![Dashboard screenshot](dashboard.png)

## GitHub Repository

Paste your public GitHub repository URL here:

`YOUR_GITHUB_REPOSITORY_URL`

## Live Streamlit Application

Paste your deployed Streamlit URL here:

`YOUR_STREAMLIT_APP_URL`

## Internship Capstone Deliverables

- Serialized model file: `model.pkl`
- Streamlit application: `app.py`
- Dependencies: `requirements.txt`
- Training notebook/code
- Public GitHub repository link
- Live Streamlit application link
- Dashboard screenshot
