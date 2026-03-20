# 🩺 Diabetes Prediction System

A Machine Learning-based web application that predicts whether a person is likely to have diabetes using health parameters. The model is trained on medical data and deployed using Flask.

---

## 📌 Overview

This project uses a supervised Machine Learning model to analyze patient health data such as glucose level, BMI, age, and more to predict diabetes risk.

The application provides a simple web interface where users can input values and get instant predictions.

---

## 🚀 Features

- Predict diabetes based on user input
- Clean and simple UI
- Real-time prediction using Flask backend
- Trained ML model using medical dataset
- Lightweight and easy to run locally

---

## 🧠 Machine Learning

- Algorithm Used: Logistic Regression / Random Forest (update based on your code)
- Dataset: PIMA Indians Diabetes Dataset
- Libraries:
  - pandas
  - numpy
  - scikit-learn

---

## ⚙️ Tech Stack

- Backend: Python (Flask)
- Frontend: HTML, CSS
- ML Libraries: pandas, numpy, scikit-learn
- Deployment: Localhost (Flask server)

---

## 📊 Input Features

- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

---

## 📁 Project Structure

diabetes-prediction/
│
├── app.py
├── trained_data.py
├── diabetes_data.csv
├── templates/
│ ├── index.html
│ └── result.html
├── static/ (optional)
├── README.md


---

## ▶️ How to Run

1. Clone the repository git clone -> https://github.com/RajeshParishapogu/diabetes-prediction.git
2. Navigate to project folder -> cd diabeted-prediction
3. Install dependencies -> pip install flask pandas numpy
4. Run the app -> python app.py
5. Open browser -> http://127.0.0.1:5000/


---

## 📸 Screenshots

### 🏠 Home Page
![Home](diabetspredict.png)

### 🔍 Prediction Result
![Result](diabetsoutput.png)

---

## 📈 Example Prediction

Input: Glucose:148 BMI : 33.6 Age:50
Output:Diabetic


---

## 📌 Problem Solved

- Helps early detection of diabetes risk
- Demonstrates real-world ML deployment
- Useful for beginners to understand ML + Web integration

---

## 🔥 Future Improvements

- Add model accuracy visualization
- Deploy on cloud (Render / Railway)
- Improve UI/UX design
- Add multiple ML model comparison

---

## 👨‍💻 Author

Rajesh Parishapogu

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
