import joblib
import numpy as np

model= joblib.load("models/svm_model.pkl")
scaler=joblib.load("models/scaler.pkl")

def predict_heart_disease(age, sex,cp, trestbps, chol, fbs,  restecg, thalach, exang, oldpeak, slope, ca, thal):

#storing values as 2 d array

    input_data = np.array([
        age,
        sex,
        cp,
        trestbps,
        chol,
        fbs,
        restecg,
        thalach,
        exang,
        oldpeak,
        slope,
        ca,
        thal
    ]).reshape(1,-1)

#scaling the user input

    input_data_scaled=scaler.transform(input_data)

#Making prediction now

    prediction = model.predict(input_data_scaled)

    return int(prediction[0])