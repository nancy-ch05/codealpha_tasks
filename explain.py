import numpy as np
import pandas as pd
import joblib


FEATURE_NAMES = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal"
]

svm_model=joblib.load("models/svm_model.pkl")

scaler=joblib.load("models/scaler.pkl")

COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal", "target"
]

df=pd.read_csv(
    "dataset/processed.cleveland.data",
    header=None,
    names=COLUMNS
)

df.replace("?",np.nan,inplace=True)

df=df.apply(pd.to_numeric)

df.fillna(df.median(numeric_only=True),inplace=True)

X=df.drop("target",axis=1)

y=df["target"].apply(lambda x:1 if x>0 else 0)

from lime.lime_tabular import LimeTabularExplainer

explainer = LimeTabularExplainer(
    training_data=X.values,
    feature_names = FEATURE_NAMES,
    class_names=["No Heart disease", "Heart Disease"],
    mode = "classification",
    discretize_continuous=True,
    random_state=100
)

def predict_proba_for_lime(data):
    scaler_data=scaler.transform(data)
    decision= svm_model.decision_function(scaler_data)

    #decision score ko 0-1 range me convert
    prob1 = 1/(1+np.exp (-decision))

    return np.column_stack([1-prob1,prob1])

def explain_prediction(patient_data):
    patient =  np.array(patient_data,dtype=float)
    explanation = explainer.explain_instance(
        patient,
        predict_proba_for_lime,
        num_features=8
    )

    results=[]

    for feature,weight in explanation.as_list():
        results.append({
            "feature": feature,
            "weight" : round(weight,4)
        })

    return results


# if __name__ == "__main__":

#     patient = [
#         55, 1, 2, 130, 237, 0, 0,
#         150, 0, 0.9, 2, 0, 3
#     ]

#     result = explain_prediction(patient)

#     print("\nLIME Explanation")

#     for item in result:
        # print(item["feature"], ":", item["weight"])