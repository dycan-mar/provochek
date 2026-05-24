import pandas as pd
import re
import nltk
import numpy as np
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

import tensorflow as tf
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense
import joblib
import json


pos = pd.read_excel("data/positive.xlsx", header=None, names=["username","text","date"])
neg = pd.read_excel("data/negative.xlsx", header=None, names=["username","text","date"])


pos["label"] = 1
neg["label"] = 0

# menggabungkan dataset
data = pd.concat([pos, neg], ignore_index=True)

# membersihkan teks
nltk.download('stopwords')
stop_words = set(stopwords.words("indonesian"))

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

data["clean_text"] = data["text"].apply(clean_text)


vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(data["clean_text"])
y = data["label"].values

# Simpan vectorizer untuk nanti dipakai di web
joblib.dump(vectorizer, "vectorizer.pkl")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

X_train = X_train.toarray()
X_test = X_test.toarray()

model = Sequential([
    Dense(1, activation="sigmoid", input_shape=(X_train.shape[1],))
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])

model.fit(X_train, y_train, epochs=5, batch_size=32, validation_data=(X_test, y_test))

# Simpan model
model.save("tweet_model.h5")

# --- Fungsi Prediksi ---
def predict_sentiment(text):
    text = clean_text(text)
    vec = vectorizer.transform([text]).toarray()
    pred = model.predict(vec)
    return "Positif" if pred[0][0] > 0.5 else "Negatif"



# simpan vectorizer vocab
vocab = vectorizer.vocabulary_
with open("vocab.json", "w") as f:
    json.dump(vocab, f)

# while True:
#     t = input("Masukkan tweet (atau ketik 'exit'): ")
#     if t.lower() == "exit":
#         break
#     print("Hasil:", predict_sentiment(t))
# print("✅ Model & vectorizer saved!")
