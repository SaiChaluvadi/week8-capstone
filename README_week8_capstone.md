# Breast Cancer Prediction

## Week 8 Capstone -- GetIntern Machine Learning

**Live application:**
https://week8-capstone-ltpa63jimfaikz6o5qyysy.streamlit.app/

This educational machine-learning application uses breast tumor
measurement values to predict whether a sample is classified as
**Benign** or **Malignant**. It displays the predicted class and the
prediction probabilities.

> **Disclaimer:** This project is for educational purposes only. It is
> not a medical diagnosis tool and must not be used for healthcare
> decisions. Consult a qualified healthcare professional for medical
> advice.

## Project Overview

The app allows users to: - Enter feature values in the form. - Click
**Predict**. - View the predicted class (Benign or Malignant). - View
probability values for the classes.

The input fields include features from mean, error, and worst
measurement groups.

## Technologies Used

-   Python
-   Streamlit
-   Scikit-learn
-   Pandas
-   NumPy
-   Joblib

## Project Structure

A typical repository structure is:

``` text
week8-capstone/
├── app.py
├── model.pkl
├── requirements.txt
└── README.md
```

`app.py` contains the Streamlit application. `model.pkl` is the saved
trained model loaded by the app. `requirements.txt` lists the required
Python packages. Make sure the filenames and paths in your code match
the files in your repository.

## Run Locally

### 1. Clone the repository

``` bash
git clone https://github.com/SaiChaluvadi/week8-capstone.git
```

### 2. Open the project folder

``` bash
cd week8-capstone
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install the packages used by the
app:

``` bash
pip install streamlit scikit-learn pandas numpy joblib
```

### 4. Start the app

``` bash
streamlit run app.py
```

Open the local URL shown in the terminal. It is usually
`http://localhost:8501`.

## How to Use

1.  Open the live app or run it locally.
2.  Scroll through **Enter Feature Values**.
3.  Enter the required feature values.
4.  Click **Predict**.
5.  Read the predicted class and the probability table.

## Model Information

The application loads a previously trained model from a file using
Joblib. It passes the entered feature values to the model and displays
its prediction and probability values.

For correct results: - Keep the feature order the same as during model
training. - Apply the same preprocessing or scaling used during
training, if any. - Ensure the saved model is compatible with the
installed Python library versions. - Ensure the model file exists at the
path used in `app.py`.

## Deployment

The project is deployed on Streamlit Community Cloud and connected to
GitHub.

To update the deployed app: 1. Make changes to the repository. 2. Commit
and push the changes to the connected GitHub branch. 3. Wait for
Streamlit Community Cloud to rebuild the app. 4. Open the live link and
verify the result.

## Example Output

``` text
Predicted class: Benign

Prediction Probability
malignant   0.0016
benign      0.9984
```

This is an example shown in the app screenshot. Actual predictions and
probabilities depend on the input values and the trained model.

## Author

Sai Chaluvadi

## License

This is an educational project. Add a license file if you want to
specify permissions for reuse or distribution.
