from flask import Flask, render_template, request
import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

app = Flask(__name__)

# Load dataset safely
fake = pd.read_csv("Fake.csv", on_bad_lines='skip', engine='python')
real = pd.read_csv("True.csv", on_bad_lines='skip', engine='python')

fake["label"] = 0
real["label"] = 1

news = pd.concat([fake, real])
news = news.sample(frac=1)

news["content"] = news["title"].fillna("") + " " + news["text"].fillna("")

def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

news["content"] = news["content"].apply(clean_text)

X = news["content"]
y = news["label"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

vectorizer = TfidfVectorizer(stop_words="english")
X_train = vectorizer.fit_transform(X_train)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = ""
    error = ""

    if request.method == "POST":
        user_text = request.form["news"]
        word_count = len(user_text.split())

        if word_count < 30:
            error = "⚠️ Please enter at least 30 words."
        else:
            cleaned = clean_text(user_text)
            vectorized = vectorizer.transform([cleaned])
            result = model.predict(vectorized)

            if result[0] == 1:
                prediction = "🟢 REAL NEWS"
            else:
                prediction = "🔴 FAKE NEWS"

    return render_template("index.html", prediction=prediction, error=error)

if __name__ == "__main__":
    app.run(debug=True)
