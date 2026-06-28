from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# ========================================================
# 📦 LOAD SERIALIZED PIPELINE ASSETS (GLOBAL SCOPE)
# ========================================================
with open(r"D:\Heart_Disease_Prediction\model\scaler.pkl", "rb") as scaler_file:
    scaler = pickle.load(scaler_file)

with open(r"D:\Heart_Disease_Prediction\model\heart_disease_model.pkl", "rb") as model_file:
    model = pickle.load(model_file)


# ========================================================
# 🌐 WEB ROUTES & APP CONTROLLERS
# ========================================================

@app.route('/')
def home():
    """Renders the main patient intake diagnostic form frontend layout."""
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    """Handles submission, performs feature transformation, and renders results."""
    if request.method == 'POST':
        # Extract form properties and map directly to input list structure
        age = float(request.form['age'])
        sex = float(request.form['sex'])
        cp = float(request.form['cp'])
        trestbps = float(request.form['trestbps'])
        chol = float(request.form['chol'])
        fbs = float(request.form['fbs'])
        restecg = float(request.form['restecg'])
        thalach = float(request.form['thalach'])
        exang = float(request.form['exang'])
        oldpeak = float(request.form['oldpeak'])
        slope = float(request.form['slope'])
        ca = float(request.form['ca'])
        thal = float(request.form['thal'])

        # Arrange clinical parameters into a raw 2D array structure
        raw_features = [[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]]

        # Scale Input Data matching original z-score criteria
        scaled_features = scaler.transform(raw_features)

        # Generate structural class model estimation
        prediction = model.predict(scaled_features)[0]

        # Calculate high-risk class index profile probability scalar
        probability = model.predict_proba(scaled_features)[0][1] * 100
        probability = round(probability, 2)

        # Process clinical recommendation branches
        if prediction == 1:
            color = "danger"
            prediction_text = "Patient is likely to have Heart Disease."
            recommendation = (
                "High Risk Profile Detected. Please consult a cardiologist immediately for further diagnostic evaluation. "
                "Maintain a tightly monitored clean low-sodium diet, schedule regular moderate cardiovascular exercise as permitted, "
                "and strictly avoid smoking or tobacco use."
            )
        else:
            color = "success"
            prediction_text = "Patient is unlikely to have Heart Disease."
            recommendation = (
                "Low Risk Profile Detected. Continue maintaining a balanced, nutrient-dense diet rich in healthy fats and fiber. "
                "Aim for at least 150 minutes of moderate aerobic exercise weekly, manage mental stressors effectively, "
                "and schedule routine clinical physical screenings to proactively log biometric tracking variables over time."
            )

        # Render complete result dashboard template with variables
        return render_template(
            'result.html',
            prediction=prediction_text,
            probability=probability,
            recommendation=recommendation,
            color=color
        )


if __name__ == '__main__':
    app.run(debug=True)