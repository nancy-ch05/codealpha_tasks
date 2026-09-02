import pandas as pd
from flask import Flask,render_template,request,redirect,url_for
from predict import predict_heart_disease
from database.db import save_prediction, get_predictions,get_predictions_by_id,delete_prediction
from explain import explain_prediction


app = Flask(__name__)# makes an application that shows this file is main

feature_importance=pd.read_csv(
     "models/feature_importance.csv"
)

@app.route("/") #this shows that when the link opens it will show the home function
def home():
    return render_template("index.html")

@app.route("/history")
def history():
     predictions=get_predictions()

     return render_template(
          "history.html",
          predictions=predictions
     )



@app.route("/delete/<int:prediction_id>")
def delete_prediction_route(prediction_id):

     delete_prediction(prediction_id)
     return redirect(url_for("history"))



@app.route("/dashboard")
def dashboard():

     predictions = get_predictions()

     heart_disease_count = sum(
          1 for prediction in predictions
          if prediction[14]==1
     )
     no_heart_disease_count = sum(
               1 for prediction in predictions
               if prediction[14]==0
          )

     return render_template(
          "dashboard.html",
          predictions=predictions,
          heart_disease_count=heart_disease_count,
          no_heart_disease_count=no_heart_disease_count
     )

@app.route("/history/<int:prediction_id>")
def prediction_details(prediction_id):
     prediction=get_predictions_by_id(prediction_id)

     if prediction is None:
          return "Prediction not found",404

     patient_data=prediction[1:14]

     lime_explanation =  explain_prediction(patient_data)


     return render_template(
          "details.html",
          prediction=prediction,
          feature_importance=feature_importance.to_dict("records"),
          lime_explanation=lime_explanation
     )

@app.route("/predict",methods=["POST"])
def predict():

    age=float(request.form["age"])
    sex=float(request.form["sex"])
    cp=float(request.form["cp"])
    trestbps=float(request.form["trestbps"])
    chol=float(request.form["chol"])
    fbs=float(request.form["fbs"])
    restecg=float(request.form["restecg"])
    thalach=float(request.form["thalach"])
    exang=float(request.form["exang"])
    oldpeak=float(request.form["oldpeak"])
    slope=float(request.form["slope"])
    ca=float(request.form["ca"])
    thal=float(request.form["thal"])


    if age<1 or age> 120:
        return render_template(
            "index.html",
            error="Please enter a valid age between 1 and 120"
        )
    if trestbps<80 or trestbps>230:
            return render_template(
                "index.html",
                error="Please enter a valid resting blood pressure between 80 and 230"
            )
    if chol<100 or chol> 600:
            return render_template(
                "index.html",
                error="Please enter a valid cholesterol value between 100 and 600"
            )
    if cp < 1 or cp > 4:
         return render_template(
        "index.html",
        error="Please enter a valid chest pain type between 1 and 4"
    )
    if fbs not in [0, 1]:
         return render_template(
        "index.html",
        error="Invalid fasting blood sugar value"
    )

    if restecg < 0 or restecg > 2:
         return render_template(
        "index.html",
        error="Please enter a valid resting ECG value between 0 and 2"
    )

    if thalach < 71 or thalach > 202:
          return render_template(
        "index.html",
        error="Please enter a valid maximum heart rate between 71 and 202"
    )

    if exang not in [0, 1]:
        return render_template(
        "index.html",
        error="Invalid exercise-induced angina value"
    )

    if oldpeak < 0 or oldpeak > 6.2:
        return render_template(
        "index.html",
        error="Please enter a valid Oldpeak value between 0 and 6.2"
    )

    if slope < 1 or slope > 3:
         return render_template(
        "index.html",
        error="Please enter a valid slope value between 1 and 3"
    )

    if ca < 0 or ca > 3:
        return render_template(
        "index.html",
        error="Please enter a valid number of major vessels between 0 and 3"
    )

    if thal not in [3, 6, 7]:
        return render_template(
        "index.html",
        error="Invalid Thal value"
    )
    if sex not in [0, 1]:
         return render_template(
        "index.html",
        error="Invalid sex value"
    )

    print(age)
    print(sex)
    print(cp)
    print(trestbps)
    print(chol)
    print(fbs)
    print(restecg)
    print(thalach)
    print(exang)
    print(oldpeak)
    print(slope)
    print(ca)
    print(thal)

    result= predict_heart_disease(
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
    )
    if result==1:
        prediction= "🩺 Heart Disease Detected"
        prediction_class="danger"
    else:
        prediction= "✅ No Heart Disease Detected"
        prediction_class="success"

    save_prediction(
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
    thal,
    result
)
    
    return render_template("index.html", prediction=prediction,prediction_class=prediction_class)

if __name__=="__main__": # starts the flask server
    app.run(debug=True) # if there is bug, reload the system