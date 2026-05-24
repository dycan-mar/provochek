from flask import Flask,request,jsonify
from flask_cors import CORS 
import joblib
import re
import nltk
from nltk.corpus import stopwords

model=joblib.load("model.pkl")
vectorizer=joblib.load("vectorizer.pkl")

nltk.download('stopwords')
stop_words = set(stopwords.words("indonesian"))

def clean_text(text):
    text = str(text).lower()  # pastikan string + huruf kecil
    text = re.sub(r"[^a-zA-Z\s]", "", text)  # buang simbol/angka
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

app=Flask(__name__)
CORS(app)

@app.route("/",methods=["GET"])
def index():
    return jsonify({
        "text":"hallo"
    })

@app.route("/predict",methods=["POST"])
def predict():
    try:
        data= request.get_json()
        text=data["text"]

        clean=clean_text(text)
        vec=vectorizer.transform([clean])
        pred=model.predict(vec)[0]

        return jsonify({
            "hasil":int(pred),
            "text":str(text)
        })
    except Exception as e:
        return jsonify({"error":str(e)}),400

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)
        

