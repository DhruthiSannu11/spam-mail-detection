from flask import Flask, render_template, request
import joblib

app = Flask(__name__, template_folder='templates')  # Specify the template folder

# Load the saved model
model = joblib.load('model.joblib')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        message = request.form['message']
        result = model.predict([message])[0]
        result_label = 'SPAM' if result == 1 else 'HAM'
        return render_template('index.html', message=message, result_label=result_label)

if __name__ == '__main__':
    app.run(debug=True, port=304)
