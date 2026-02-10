📌 Fake News Detection Web Application

A Machine Learning Web App to Detect Fake vs Real News Using Python and Flask

🧠 Project Overview

The Fake News Detection Web Application is a Machine Learning-based project that classifies news articles as REAL or FAKE.
Users can paste news content into a web interface, and the system predicts its authenticity using a trained ML model.

The project includes a minimum 30-word input requirement to improve prediction reliability and ensure meaningful analysis.

🚀 Key Features

📰 Fake vs Real News Classification

🤖 Machine Learning Model (Logistic Regression)

🐍 Python + Flask Backend

🎨 HTML + CSS Frontend

🔢 Minimum 30-word input validation

📊 Dataset-based model training

💻 Beginner-friendly and college-ready

🌐 Web-based user interface

🛠️ Technologies Used

Python

Flask

Pandas

Scikit-learn

Machine Learning

HTML

CSS

GitHub

📂 Project Structure
fake-news-project/
│
├── app.py
├── Fake.csv
├── True.csv
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md

📊 Dataset Information

This project uses the Fake and Real News Dataset from Kaggle.

🔗 Dataset Link:
https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset

The dataset contains labeled news articles classified as Fake and Real, which are used to train the Machine Learning model.

⚙️ Installation & Setup
Step 1 — Clone the Repository
git clone https://github.com/itsvidyasri-web/fake-news-detection.git
cd fake-news-detection

Step 2 — Install Required Libraries
pip install flask pandas scikit-learn

Step 3 — Run the Application
python app.py

Step 4 — Open in Browser

Visit the following URL:

http://127.0.0.1:5000/

🧪 How the System Works

The user enters a news article (minimum 30 words)

The text is cleaned and preprocessed

The ML model converts text into numeric features using TF-IDF Vectorization

The trained model predicts whether the news is REAL or FAKE

The result is displayed instantly on the webpage

📈 Model Details

Algorithm: Logistic Regression

Text Processing: TF-IDF Vectorization

Dataset Size: Fake.csv & True.csv

Average Accuracy: ~95%

Validation: Minimum 30-word input rule

📸 Sample Output
🟢 REAL NEWS  
🔴 FAKE NEWS  
⚠️ Please enter at least 30 words.

⚠️ Disclaimer

This project detects language patterns and writing style, not guaranteed factual truth.
Predictions depend on dataset quality and may not always reflect real-world accuracy.

This project is intended for educational and research purposes.

👩‍💻 Author

Vidya Sri
College Student | Python Developer | Machine Learning Enthusiast

⭐ Support This Project

If you find this project helpful, please ⭐ Star this repository on GitHub
