# Maternal Risk Prediction 🚑🤰

This is a machine learning project that predicts maternal health risk levels using clinical features like age, BMI, blood pressure, and medical history. The model is deployed using **Flask**, and the app provides a user-friendly form to input patient data and get a risk prediction in real time.

---

## 🔍 Features

- Logistic Regression model trained on real maternal health data
- Flask web app with input form
- Real-time prediction with probability output
- Clear risk messages ("High risk" / "Low risk")

---

## 🧠 Technologies Used

- Python
- Pandas
- Scikit-learn
- Flask
- HTML (Jinja templates)
- pickle

---

## 📂 Project Structure

maternal_risk_prediction/

├── app.py
├── data/
├── form screen shot/
├── model.pkl
├── prediction.ipynb
├── templates/
├── untitled.ipynb
├── README.md


---

## 🚀 Run Locally

```bash
# Clone the repo
git clone https://github.com/RastaDataVibes/maternal_risk_prediction.git
cd maternal_risk_prediction

# (Optional) Create a virtual environment
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the Flask app
python app.py

Visit: http://127.0.0.1:5000

📈 How It Works

1.User enters patient data (age, BMI, parity, BP, hypertension, diabetes).
2.Data is passed to the trained model.
3.Flask returns a risk message and probability to the user.

🧪 Future Improvements
1.Deploy online using Render/Heroku
2.Add Bootstrap styling
3.Improve model accuracy
4.Support for multiple models (XGBoost, Random Forest, etc.)

👨🏿‍⚕️ Author
Opio Bethle
GitHub: RastaDataVibes
