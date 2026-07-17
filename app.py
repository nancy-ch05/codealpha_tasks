from flask import Flask,render_template,request
from predict import predict_heart_disease

app = Flask(__name__)# makes an application that shows this file is main

@app.route("/") #this shows that when the link opens it will show the home function
def home():
    return render_template("index.html")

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

    
    return render_template("index.html", prediction=prediction,prediction_class=prediction_class)

if __name__=="__main__": # starts the flask server
    app.run(debug=True) # if there is bug, reload the system