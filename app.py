from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Modeli yükle
with open("titanic_model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/", methods=["GET", "POST"])
def home():
    pred = None
    result_msg = None
    if request.method == "POST":
        pclass = int(request.form["pclass"])
        age = int(request.form["age"])
        title = request.form["title"]
        embarked = request.form["embarked"]
        fare = float(request.form["fare"])

        # AgeGroup_Yetişkin
        AgeGroup_Yetişkin = True if 18 <= age <= 55 else False



        # Embarked_Q
        Embarked_Q = 1 if embarked == "Q" else 0

        # Title encoding
        Title_Bekar_Kadın = 1 if title == "bekar" else 0
        Title_Evli_Kadın = 1 if title == "evli" else 0
        Title_Erkek = 1 if title == "erkek" else 0
        Title_Diğer = 1 if title == "diger" else 0

        # Fare kategorisi
        if fare < 20:
            fare_cat = "Low"
        elif fare < 80:
            fare_cat = "Mid"
        else:
            fare_cat = "High"

        # Manuel mapping
        fare_map = {
            "1_Low": 1, "1_Mid": 2, "1_High": 0,
            "2_Low": 4, "2_Mid": 5, "2_High": 3,
            "3_Low": 7, "3_Mid": 8, "3_High": 6
        }

        # Class_Fare_Code değerini al
        Class_Fare_Code = f"{pclass}_{fare_cat}"
        Class_Fare_Code_val = fare_map[Class_Fare_Code]

        # Feature array
        X_input = [[
            pclass,
            Class_Fare_Code_val,
            AgeGroup_Yetişkin,
            Embarked_Q,
            Title_Bekar_Kadın,
            Title_Diğer,
            Title_Erkek,
            Title_Evli_Kadın
        ]]

        # Tahmin
        pred = model.predict(X_input)[0]
        if pred == 1:
            result_msg = "Hayatta Kalırdınız!"
        else:
            result_msg = "Hayatta Kalamazdınız!"
    
    return render_template("index.html", prediction=result_msg)

   

if __name__ == "__main__":
    app.run(debug=True)
