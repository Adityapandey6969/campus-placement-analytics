from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os

app = Flask(__name__)

# Load models at startup
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')
models = None

if os.path.exists(MODEL_PATH):
    models = joblib.load(MODEL_PATH)
else:
    print("Warning: model.pkl not found. Please run train.py first.")

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/predict', methods=['POST'])
def predict():
    if models is None:
        return jsonify({"error": "Model not loaded."}), 500
        
    try:
        data = request.json
        
        # Expected inputs
        cgpa = float(data.get('cgpa', 0))
        tenth = float(data.get('tenth_percentage', 0))
        twelfth = float(data.get('twelfth_percentage', 0))
        backlogs = int(data.get('backlogs', 0))
        
        # Format as dataframe
        input_df = pd.DataFrame([{
            'cgpa': cgpa,
            'tenth_percentage': tenth,
            'twelfth_percentage': twelfth,
            'backlogs': backlogs
        }])
        
        clf = models['placement_classifier']
        reg = models['salary_regressor']
        
        # Predict probability
        prob = clf.predict_proba(input_df)[0][1]
        
        # Predict salary
        base_salary = reg.predict(input_df)[0]
        
        # Create a range
        lower_bound = max(2.5, round(base_salary * 0.85, 1))
        upper_bound = round(base_salary * 1.15, 1)
        
        return jsonify({
            "placement_probability": round(prob * 100, 1),
            "salary_range": f"{lower_bound} - {upper_bound} LPA"
        }), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
