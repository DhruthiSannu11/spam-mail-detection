import os
from flask import Flask, render_template, request, jsonify
import joblib

app = Flask(__name__, template_folder='templates')

# Load the saved model pipeline
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.joblib')
model = joblib.load(MODEL_PATH)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    message = request.form.get('message', '').strip()
    if not message:
        return render_template('index.html', error="Please enter a message to analyze.")
    
    # Predict label & probability
    prediction = model.predict([message])[0]
    result_label = 'SPAM' if (prediction == 1 or str(prediction).lower() == 'spam') else 'HAM'
    
    confidence = None
    prob_spam = 0.0
    prob_ham = 0.0
    
    if hasattr(model, 'predict_proba'):
        probabilities = model.predict_proba([message])[0]
        classes = list(model.classes_)
        
        # Determine index for spam class
        if 1 in classes:
            spam_idx = classes.index(1)
        elif 'spam' in classes:
            spam_idx = classes.index('spam')
        else:
            spam_idx = 1
            
        ham_idx = 1 - spam_idx
        prob_spam = round(float(probabilities[spam_idx]) * 100, 1)
        prob_ham = round(float(probabilities[ham_idx]) * 100, 1)
        confidence = prob_spam if result_label == 'SPAM' else prob_ham
        
    return render_template(
        'index.html',
        message=message,
        result_label=result_label,
        confidence=confidence,
        prob_spam=prob_spam,
        prob_ham=prob_ham
    )

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """REST API endpoint for developer portfolio integration"""
    data = request.get_json(silent=True) or {}
    message = data.get('message', '').strip()
    if not message:
        return jsonify({'status': 'error', 'error': 'Missing or empty message parameter'}), 400
    
    prediction = model.predict([message])[0]
    result_label = 'SPAM' if (prediction == 1 or str(prediction).lower() == 'spam') else 'HAM'
    
    response = {
        'status': 'success',
        'message': message,
        'result': result_label
    }
    
    if hasattr(model, 'predict_proba'):
        probabilities = model.predict_proba([message])[0]
        classes = list(model.classes_)
        spam_idx = classes.index(1) if 1 in classes else (classes.index('spam') if 'spam' in classes else 1)
        ham_idx = 1 - spam_idx
        response['probabilities'] = {
            'spam_percent': round(float(probabilities[spam_idx]) * 100, 2),
            'ham_percent': round(float(probabilities[ham_idx]) * 100, 2)
        }
        
    return jsonify(response)

@app.route('/health')
def health():
    return jsonify({'status': 'ok', 'model_loaded': model is not None})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
