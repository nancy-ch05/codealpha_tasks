import sqlite3

DATABASE= "database/predictions.db"

def create_table():
    connection = sqlite3.connect(DATABASE)
    cursor=connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            age REAL,
            sex REAL,
            cp REAL,
            trestbps REAL,
            chol REAL,
            fbs REAL,
            restecg REAL,
            thalach REAL,
            exang REAL,
            oldpeak REAL,
            slope REAL,
            ca REAL,
            thal REAL,
            prediction INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    connection.close()

def save_prediction(
        age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal,prediction
):

    connection =sqlite3.connect(DATABASE)
    cursor=connection.cursor()

    cursor.execute("""
        INSERT INTO predictions (
            age, sex, cp, trestbps, chol,
            fbs, restecg, thalach, exang,
            oldpeak, slope, ca, thal, prediction
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        age, sex, cp, trestbps, chol,
        fbs, restecg, thalach, exang,
        oldpeak, slope, ca, thal, prediction
    ))

    connection.commit()
    connection.close()

def get_predictions():
    connection=sqlite3.connect(DATABASE)
    cursor=connection.cursor()

    cursor.execute("""
        SELECT *
        FROM predictions
        ORDER BY id DESC
    """)

    predictions=cursor.fetchall()
    connection.close()
    return predictions
def get_predictions_by_id(prediction_id):
    connection=sqlite3.connect(DATABASE)
    cursor=connection.cursor()
    cursor.execute("""
        SELECT *
        FROM predictions
        WHERE id = ?
    """, (prediction_id,))
    prediction=cursor.fetchone()
    connection.close()
    return prediction

if __name__ =="__main__":
    create_table()
    predictions=get_predictions()
    for prediction in predictions:
        print(prediction)
    print("✅ Database and table created successfully!")


def delete_prediction(prediction_id):
    connection =sqlite3.connect(DATABASE)
    cursor=connection.cursor()

    cursor.execute(
        "Delete From predictions where id=?",
        (prediction_id,)
    )

    connection.commit()
    connection.close()