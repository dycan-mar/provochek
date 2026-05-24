import pandas as pd
import re
import joblib
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# baca data dari Excel
pos = pd.read_excel("data/positive.xlsx", header=None,names=["username","text","date"])
neg = pd.read_excel("data/Tweet_demo.xlsx", header=None,names=["username","text","date"])

# kasih label
pos["label"] = 1
neg["label"] = 0

# gabungkan
data = pd.concat([pos, neg], ignore_index=True)
# data.to_csv("dataset.csv",index=False)

nltk.download('stopwords')
stop_words = set(stopwords.words("indonesian"))

def clean_text(text):
    text = str(text).lower()  # pastikan string + huruf kecil
    text = re.sub(r"[^a-zA-Z\s]", "", text)  # buang simbol/angka
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

data["clean_text"] = data["text"].apply(clean_text)

vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(data["clean_text"])
y = data["label"]

# split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# train model
model = LogisticRegression()
model.fit(X_train, y_train)

joblib.dump(model,"model.pkl")
joblib.dump(vectorizer,"vectorizer.pkl")

# evaluasi
# y_pred = model.predict(X_test)
def predict_sentiment(text):
    text = clean_text(text)
    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]
    return "Positif" if pred == 1 else "Negatif"

tweet=input("masukan tweet : ")
print(predict_sentiment(tweet))

# print("Akurasi:", accuracy_score(y_test, y_pred))
