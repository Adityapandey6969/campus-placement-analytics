import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestRegressor
import joblib
import os

def generate_synthetic_data(num_samples=1000):
    np.random.seed(42)
    
    # Generate features
    cgpa = np.random.uniform(5.0, 10.0, num_samples)
    tenth = np.random.uniform(50.0, 98.0, num_samples)
    twelfth = np.random.uniform(50.0, 98.0, num_samples)
    backlogs = np.random.randint(0, 5, num_samples)
    
    # Heuristic for placement probability
    # Higher CGPA, 10th, 12th is good. More backlogs is bad.
    score = (cgpa * 10) + (tenth * 0.2) + (twelfth * 0.2) - (backlogs * 15)
    
    # Convert score to a probability-like value
    # Let's normalize score roughly and pass through sigmoid
    score_norm = (score - np.mean(score)) / np.std(score)
    prob = 1 / (1 + np.exp(-score_norm))
    
    # Target 1: Placed (1 or 0)
    placed = (np.random.rand(num_samples) < prob).astype(int)
    
    # Target 2: Salary (in LPA). Only makes sense if placed, but we'll train on placed ones
    # Base salary around 3, up to 15 based on CGPA and random noise
    base_salary = 3.0 + (cgpa - 5.0) * 1.5 + np.random.normal(0, 1.0, num_samples)
    salary = np.maximum(2.5, base_salary)
    
    df = pd.DataFrame({
        'cgpa': cgpa,
        'tenth_percentage': tenth,
        'twelfth_percentage': twelfth,
        'backlogs': backlogs,
        'placed': placed,
        'salary': salary
    })
    
    return df

def train_models():
    print("Generating synthetic data...")
    df = generate_synthetic_data(2000)
    
    X = df[['cgpa', 'tenth_percentage', 'twelfth_percentage', 'backlogs']]
    y_placed = df['placed']
    
    # Filter for salary model (only train on placed students)
    X_salary = df[df['placed'] == 1][['cgpa', 'tenth_percentage', 'twelfth_percentage', 'backlogs']]
    y_salary = df[df['placed'] == 1]['salary']
    
    print("Training Logistic Regression (Placement Probability)...")
    clf = LogisticRegression()
    clf.fit(X, y_placed)
    
    print("Training Random Forest Regressor (Salary Prediction)...")
    reg = RandomForestRegressor(n_estimators=50, random_state=42)
    reg.fit(X_salary, y_salary)
    
    models = {
        'placement_classifier': clf,
        'salary_regressor': reg
    }
    
    model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
    joblib.dump(models, model_path)
    print(f"Models saved successfully to {model_path}")

if __name__ == "__main__":
    train_models()
