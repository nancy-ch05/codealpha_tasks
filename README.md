# ❤️ Heart Disease Prediction System

A machine learning-based web application that predicts the possibility of heart disease from patient medical parameters using a **Support Vector Machine (SVM)** model.

The application provides prediction history, an interactive dashboard, global feature importance, and individual **LIME-based Explainable AI (XAI)** explanations.

---

## 📌 Project Overview

Heart disease is one of the major health concerns worldwide. Machine learning can help identify patterns in medical data and provide predictive insights.

This project uses the **Cleveland Heart Disease dataset** to train an SVM classification model and provides a Flask-based web interface where users can enter patient information and receive a prediction.

The system also explains predictions using Explainable AI techniques.

> **Note:** This application is an educational machine learning project and is not intended to provide medical diagnosis or replace professional medical advice.

---

## ✨ Features

* 🤖 Heart disease prediction using SVM
* 📝 User-friendly patient input form
* ✅ Input validation
* 💾 SQLite database for storing predictions
* 📋 Prediction history
* 🗑️ Delete prediction history
* 🔍 Individual prediction details
* 🧠 Global feature importance
* 🔬 Individual LIME explanation
* 📊 Prediction dashboard
* 🍩 Prediction distribution chart
* 🧭 Navigation between Home, Dashboard, and History
* 🌐 Flask-based web application

---

## 🛠️ Technologies Used

### Machine Learning

* Python
* Pandas
* NumPy
* Scikit-learn
* Support Vector Machine (SVM)
* StandardScaler

### Explainable AI

* LIME
* Permutation Feature Importance

### Web Development

* Flask
* HTML
* CSS
* JavaScript
* Chart.js

### Database

* SQLite

---

## 📂 Project Structure

```text
Heart_Disease_Prediction/
│
├── dataset/
│   └── processed.cleveland.data
│
├── models/
│   ├── svm_model.pkl
│   ├── scaler.pkl
│   ├── feature_importance.csv
│   └── feature_importance.png
│
├── database/
│   ├── db.py
│   └── predictions.db
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── history.html
│   ├── details.html
│   └── dashboard.html
│
├── train.py
├── predict.py
├── explain.py
├── app.py
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

The project uses the **Cleveland Heart Disease dataset**.

The dataset contains medical attributes such as:

* Age
* Sex
* Chest pain type
* Resting blood pressure
* Cholesterol
* Fasting blood sugar
* Resting ECG
* Maximum heart rate
* Exercise-induced angina
* ST depression (Oldpeak)
* Slope
* Number of major vessels (CA)
* Thalassemia

The original target contains multiple disease levels. For this project, the target was converted into a binary classification:

```text
0 → No Heart Disease
1 → Heart Disease
```

---

## 🔄 Machine Learning Workflow

```text
Dataset
   ↓
Data Cleaning
   ↓
Missing Value Handling
   ↓
Target Conversion
   ↓
Train-Test Split
   ↓
Feature Scaling
   ↓
SVM Model Training
   ↓
Model Evaluation
   ↓
Model Saving
   ↓
Flask Web Application
   ↓
Prediction
```

---

## 🧠 Explainable AI

The project uses two XAI approaches.

### 1. Global Feature Importance

Permutation Feature Importance is used to understand which features are important to the model overall.

The generated results are stored in:

```text
models/feature_importance.csv
```

and visualized in:

```text
models/feature_importance.png
```

### 2. Individual LIME Explanation

LIME explains why the model made a particular prediction for an individual patient.

The explanation displays:

* Important patient features
* LIME weights
* Features influencing the local prediction

This allows users to understand the model's decision instead of receiving only a prediction.

---

## 📊 Dashboard

The application contains a dashboard showing:

* Total predictions
* Heart disease predictions
* No-heart-disease predictions
* Prediction distribution chart

Users can also navigate directly to the complete prediction history.

---

## 💾 Prediction History

Every prediction can be stored in the SQLite database.

Users can:

* View previous predictions
* Open individual prediction details
* View LIME explanations
* Delete unwanted prediction records

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/nancy-ch05/Heart-Disease-Prediction.git
```

### 2. Open the project

```bash
cd Heart_Disease_Prediction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

#### Windows

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Flask application

```bash
python app.py
```

### 7. Open the application

Open the local Flask URL shown in your terminal, usually:

```text
http://127.0.0.1:5000/
```

---

## 🧪 Testing

The application was tested for:

* Valid patient inputs
* Invalid input values
* Model prediction
* Database storage
* Prediction history
* Individual prediction details
* LIME explanation
* Dashboard statistics
* Prediction distribution chart
* History deletion
* Navigation between pages

---

## 🎯 Future Improvements

Possible future improvements include:

* Model comparison dashboard
* More medical datasets
* Advanced visualization
* User authentication
* Cloud database integration
* Deployment to a cloud platform
* Additional Explainable AI techniques
* Improved model evaluation and monitoring

---

## ⚠️ Disclaimer

This project is developed for **educational and machine learning demonstration purposes**.

The predictions generated by this application should **not be considered medical advice or a medical diagnosis**. Medical decisions should always be made by qualified healthcare professionals.

---

## 👩‍💻 Author

**Nancy Chaurasia**

B.Tech Student
Machine Learning Project
