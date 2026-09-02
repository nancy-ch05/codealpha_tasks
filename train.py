import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split,cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
import joblib
from sklearn.inspection import permutation_importance 


columns = [
    "age","sex","cp","trestbps","chol",
    "fbs","restecg","thalach","exang",
    "oldpeak","slope","ca","thal","target"
]

df = pd.read_csv(
    "dataset/processed.cleveland.data",
    header=None,
    names=columns
)

df.replace("?",np.nan,inplace=True)#modify original data and and NaN to missing values

df = df.apply(pd.to_numeric)#convert string to numbers in int or float

print(df.isnull().sum())

df.fillna(df.median(numeric_only=True), inplace=True)# add median values instead of nan

df["target"]=df["target"].apply(lambda x: 1 if x > 0 else 0)#changes data to binary

print(df.head())
print(df.info())
print(df["target"].value_counts())#tells target or number of samples in class
print(df.describe())#tells abnormal values that detected
print(df.duplicated().sum())#how many duplicate rows exist

#spliting features nd target as we want the model to learn from the data not with output

X=df.drop("target",axis=1)
y=df["target"]
print(X.head())
print(y.head())

# spliting the dataset in train and test 

X_train,X_test,y_train,y_test=train_test_split(
    X,
    y,
    test_size=0.2, #20 percent data saved for testing
    random_state=100 # make the code shuffle the same everytime
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

#now we are adding feature scaling to convert all the data in same unit

scaler=StandardScaler()
X_train=scaler.fit_transform(X_train)#train model
X_test=scaler.transform(X_test)#test model

print(X_train[:5])

# Training the model now

#create an emptly logistic regression model
lr_model=LogisticRegression()

lr_model.fit(X_train,y_train) # training the model

y_pred=lr_model.predict(X_test)#testing model to preict the output from the x test dataset saved earlier

print(accuracy_score(y_test,y_pred))#testing the test output with the target output splitted earlier

print("confusion matrix:")
print(confusion_matrix(y_test,y_pred))#tells how much data predicted correctly and which one not
print("Classification report:")
print(classification_report(y_test,y_pred))#kitno ki disease predict hui or kitno ko actual thi and kitno ko actual thi and correct predict hui

#using random forest from now onwards
rf_model=RandomForestClassifier(random_state=100)

rf_model.fit(X_train,y_train)#training the model based on both input and output
rf_pred=rf_model.predict(X_test)#predicting ot testing the test sample inputs
rf_accuracy=accuracy_score(y_test,rf_pred)#calculating the accuracy

print("Random Forest Accuracy:",rf_accuracy)

print("Confusion matrix:")
print(confusion_matrix(y_test,rf_pred))

print("CLassification report:")
print(classification_report(y_test,rf_pred))


#training svm
svm_model=SVC(random_state=100)
svm_model.fit(X_train,y_train)#training the model
svm_pred=svm_model.predict(X_test)#predicting the output
svm_accuracy=accuracy_score(y_test,svm_pred)

print("SVM Accuracy:",svm_accuracy)

print("SVM Confusion matrix:")
print(confusion_matrix(y_test,svm_pred))

print("SVM Classification report:")
print(classification_report(y_test,svm_pred))

perm_result=permutation_importance(
    svm_model,
    X_test,
    y_test,
    n_repeats=10,# times shuffle
    random_state=100,
    scoring="accuracy"
)

feature_importance=pd.DataFrame({
    "Feature":X.columns,
    "Importance":perm_result.importances_mean
})

feature_importance=feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nPermutation Importance:")
print(feature_importance)

feature_importance.to_csv(
    "models/feature_importance.csv",
    index=False
)

plt.figure(figsize=(10,6))

plt.bar(
    feature_importance["Feature"],
    feature_importance["Importance"]
)
plt.xlabel("Features")
plt.ylabel("Permutation Importance")
plt.title("SVM Permutation Feature Importance")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/feature_importance.png")
plt.show()

#now saving the trained model

joblib.dump(svm_model,"models/svm_model.pkl")#saving trained model
joblib.dump(scaler,"models/scaler.pkl")#saving standard scaler

print("\n✅ Model and Scaler saved successfully!")