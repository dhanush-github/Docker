from flask import Flask, request, jsonify, render_template
import pickle
import numpy as np

# Load model
model = pickle.load(open('model.pkl', 'rb'))

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if request.form:  # If form data
            features = [
                float(request.form['sepal_length']),
                float(request.form['sepal_width']),
                float(request.form['petal_length']),
                float(request.form['petal_width'])
            ]
            prediction = model.predict([features])[0]
            flower_map = {0: 'Setosa', 1: 'Versicolor', 2: 'Virginica'}
            return render_template('index.html', prediction_text=f"Predicted Flower: {flower_map[prediction]}")
        else:  # If JSON API request
            data = request.get_json(force=True)
            features = np.array(data['features']).reshape(1, -1)
            prediction = model.predict(features)[0]
            return jsonify({'prediction': int(prediction)})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
