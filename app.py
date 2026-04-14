from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("accuracy.txt", "r") as f:
    accuracy = f.read()

@app.route('/')
def home():
    return render_template('index.html', accuracy=accuracy)

@app.route('/predict', methods=['POST'])
def predict():

    input_data = [
        float(request.form['Pregnancies']),
        float(request.form['Glucose']),
        float(request.form['BloodPressure']),
        float(request.form['SkinThickness']),
        float(request.form['Insulin']),
        float(request.form['BMI']),
        float(request.form['DiabetesPedigreeFunction']),
        float(request.form['Age'])
    ]

    final_input = pd.DataFrame([input_data], columns=[
        'Pregnancies','Glucose','BloodPressure','SkinThickness',
        'Insulin','BMI','DiabetesPedigreeFunction','Age'
    ])

    prediction = model.predict(final_input)[0]

    if prediction == 1:
        result = "Diabetic"
    else:
        result = "Not Diabetic"

    return render_template('result.html', prediction=result, accuracy=accuracy)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
