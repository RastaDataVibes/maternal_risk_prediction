from flask import Flask, render_template, request
import pandas as pd
import pickle

# Load your trained Logistic Regression model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

app = Flask(__name__)

def predict_risk(age, bmi, parity, bp, hypertension, diabetes):
    patient = pd.DataFrame({
        'Age': [age],
        'BMI': [bmi],
        'Parity': [parity],
        'BloodPressure': [bp],
        'HypertensionHistory': [hypertension],
        'DiabetesHistory': [diabetes]
    })
    prob = model.predict_proba(patient)[0][1]
    risk = "High risk of preeclampsia" if prob > 0.5 else "Low risk of preeclampsia"
    return prob, risk

@app.route('/', methods=['GET', 'POST'])
def home():
    risk_message = ''
    probability = 0
    if request.method == 'POST':
        age = int(request.form['age'])
        bmi = float(request.form['bmi'])
        parity = int(request.form['parity'])
        bp = int(request.form['bp'])
        hypertension = int(request.form['hypertension'])
        diabetes = int(request.form['diabetes'])
        probability, risk_message = predict_risk(age, bmi, parity, bp, hypertension, diabetes)
    return render_template('index.html', probability=probability, risk_message=risk_message)

if __name__ == "__main__":
    app.run(debug=True)

