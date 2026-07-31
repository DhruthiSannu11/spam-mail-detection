# 🛡️ AI SMS & Email Spam Classifier

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-green.svg)](https://flask.palletsprojects.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3%2B-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An end-to-end Machine Learning web application and REST API for real-time classification of SMS and email messages into **SPAM** or **HAM** (Legitimate). Built with **Python**, **Scikit-Learn**, **Flask**, and modern responsive web technologies.

---

## ✨ Features

- **🧠 Machine Learning Pipeline**: Utilizes TF-IDF / Count Vectorization combined with a Multinomial Naive Bayes classifier trained on thousands of labeled SMS messages.
- **📊 Real-Time Probability Scoring**: Returns exact confidence scores (e.g., 99.8% Spam Likelihood) alongside binary classification.
- **🎨 Glassmorphic Modern Dashboard**: Built with dynamic gradient dark-mode, quick-test sample pills, and responsive layout.
- **⚡ Developer REST API**: Exposes a headless JSON endpoint (`POST /api/predict`) for third-party client integrations.
- **☁️ Cloud Ready**: Pre-configured with `Procfile` and `requirements.txt` for one-click deployment on Render, Heroku, or PythonAnywhere.

---

## 🚀 Quick Start (Local Setup)

### 1. Clone the Repository
```bash
git clone https://github.com/DhruthiSannu11/spam-mail-detection.git
cd spam-mail-detection
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch the Application
```bash
python app.py
```
Open your browser and navigate to: `http://localhost:5000`

---

## 📡 REST API Reference

### Predict Endpoint

`POST /api/predict`

#### Request Header:
```
Content-Type: application/json
```

#### Request Body:
```json
{
  "message": "WINNER! You have won a $1,000 cash prize. Call now to claim!"
}
```

#### Response Example:
```json
{
  "status": "success",
  "message": "WINNER! You have won a $1,000 cash prize. Call now to claim!",
  "result": "SPAM",
  "probabilities": {
    "spam_percent": 99.98,
    "ham_percent": 0.02
  }
}
```

---

## 📁 Repository Structure

```
spam-mail-detection/
├── app.py                   # Flask server with web & REST API endpoints
├── model.joblib             # Serialized Scikit-Learn NLP pipeline model
├── spam.csv                 # Dataset used for training & testing
├── email spam.ipynb         # Jupyter Notebook with EDA, training & evaluation
├── Procfile                 # WSGI deployment configuration (Gunicorn)
├── requirements.txt         # Production dependencies
├── .gitignore               # Git exclusion rules
└── templates/
    └── index.html           # Modern glassmorphism UI template
```

---

## 📈 Model Performance & Tech Stack

- **Framework**: Flask, Scikit-Learn, Joblib
- **Algorithm**: Multinomial Naive Bayes (`MultinomialNB`) with Bag-of-Words / N-gram vectorization.
- **Evaluation Metrics**: High precision & recall on spam classification benchmark datasets.

---

## 👤 Author

**Dhruthi Sannu**
- GitHub: [@DhruthiSannu11](https://github.com/DhruthiSannu11)
