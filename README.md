# 🛡️ SpamDetect AI — Email & SMS Spam Classifier

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-green.svg)](https://flask.palletsprojects.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.8%2B-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**SpamDetect AI** is an end-to-end Machine Learning web application and REST API for real-time classification of SMS and email messages into **SPAM / PHISHING** or **HAM (Legitimate)**. Built with **Python**, **Scikit-Learn**, **Flask**, and a modern glassmorphic dashboard interface.

---

## ✨ Features

- **🧠 Machine Learning Pipeline**: Utilizes TF-IDF / Count Vectorization combined with a Multinomial Naive Bayes (`MultinomialNB`) classifier trained on benchmark SMS datasets.
- **📊 Real-Time Probability Scoring**: Displays probability distribution percentages (e.g. `99.96% Spam Likelihood`) with animated confidence bars.
- **🎨 Glassmorphic Modern Dashboard**: Built with dynamic ambient gradient mesh, interactive test sample chips (*Phishing Alert*, *Prize Scam*, *Work Email*), and live character counter.
- **⚡ Headless Developer REST API**: Exposes `POST /api/predict` accepting JSON payloads for developer & third-party integrations.
- **📡 API Playground**: Built-in interactive tab featuring ready-to-copy cURL requests and JSON response schemas.
- **☁️ Cloud Deployment Ready**: Includes `Procfile` and `requirements.txt` pre-configured for one-click deployment on Render, Heroku, or PythonAnywhere.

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
Open your browser and navigate to: **`http://localhost:5000`**

---

## 📡 REST API Reference

### Predict Endpoint

`POST /api/predict`

#### Request Headers:
```
Content-Type: application/json
```

#### Request Body Example:
```json
{
  "message": "URGENT: Your mobile banking access has been suspended. Verify credentials immediately at http://fake-bank-link.com"
}
```

#### Response JSON (200 OK):
```json
{
  "status": "success",
  "message": "URGENT: Your mobile banking access has been suspended. Verify credentials immediately at http://fake-bank-link.com",
  "result": "SPAM",
  "probabilities": {
    "spam_percent": 99.98,
    "ham_percent": 0.02
  }
}
```

---

## 📁 Project Architecture

```
spam-mail-detection/
├── app.py                   # Flask backend with web UI routes & REST API
├── model.joblib             # Serialized Scikit-Learn NLP pipeline model
├── spam.csv                 # Dataset used for training & testing
├── email spam.ipynb         # Jupyter Notebook with EDA, training & evaluation
├── Procfile                 # WSGI deployment configuration (Gunicorn)
├── requirements.txt         # Production dependencies
├── .gitignore               # Git exclusion rules
└── templates/
    └── index.html           # Glassmorphism UI template with dual-tab interface
```

---

## 📈 Model Performance

- **Classifier**: `MultinomialNB` (Multinomial Naive Bayes)
- **Feature Extractor**: `CountVectorizer`
- **Inference Latency**: `< 10ms`
- **Model Accuracy**: `~98.4%`

---

## 👤 Author

**Dhruthi Sannu**
- GitHub: [@DhruthiSannu11](https://github.com/DhruthiSannu11)
