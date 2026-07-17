# A sample for mode; without the UI

import joblib
import numpy as np

model= joblib.load("models/svm_model.pkl")
scaler=joblib.load("models/scaler.pkl")

# print("Model loaded sucessfully")
# print("Scaler loaded sucessfully")

# Taking inputs from user

# age= float(input("Enter age:"))
# sex= float(input("Enter sex(1= Male and 0= Female):"))
# cp= float(input("Enter chest pain type (1-4):"))
# trestbps= float(input("Enter resting blood pressure:"))
# chol= float(input("Enter cholesterol:"))
# fbs= float(input("Enter fasting blood sugar (1= True, 0= false):"))
# restecg= float(input("Enter Resting ECG (0-1):"))
# thalach= float(input("Enter maximum heart rate:"))
# exang= float(input("Exercise induced angina (1= Yes or 0= No):"))
# oldpeak=float(input("Enter oldpeak:"))
# slope= float(input("Enter slope (1-3):"))
# ca= float(input("Enter number of major vesseles (0-3):"))
# thal= float(input("Enter thal (3= Normal, 6= Fixed defect, 7= Reversible Defect):"))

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

    # print(input_data)
    # print(input_data.shape)




#scaling the user input

    input_data_scaled=scaler.transform(input_data)

    # print("scaled Input:")
    # print(input_data_scaled)

#Making prediction now

    prediction = model.predict(input_data_scaled)

    # print("\nPrediction:", prediction)

    # if prediction[0]==1:
    #     print("Prediction: Heart Disease Detected")
    # else:
    #     print("Prediction: No Heart Disease Detected")

    return int(prediction[0])