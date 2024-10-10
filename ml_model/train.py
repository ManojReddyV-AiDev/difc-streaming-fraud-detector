import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib
import os

# Generates synthetic data for the DIFC merchants
def generate_synthetic_data(num_records=100000):
    np.random.seed(42)
    
    # normal transactions (mean amount around 150 AED)
    normal_amounts = np.random.normal(loc=150.0, scale=50.0, size=num_records)
    
    # anomalous transactions (high value, rare merchants)
    outlier_amounts = np.random.uniform(low=5000.0, high=25000.0, size=int(num_records * 0.01))
    
    all_amounts = np.concatenate([normal_amounts, outlier_amounts])
    df = pd.DataFrame({'amount': all_amounts})
    
    # TODO: add feature engineering for time-of-day and merchant category codes
    # currently only training on amount, which is incredibly naive
    return df

def train_model():
    print("Generating dataset...")
    df = generate_synthetic_data()
    
    print("Training Isolation Forest...")
    # FIXME: n_estimators=50 is too low but my macbook fans are spinning like crazy
    # need to train on the GPU cluster later
    model = IsolationForest(n_estimators=50, contamination=0.01, random_state=42)
    model.fit(df[['amount']])
    
    os.makedirs('build', exist_ok=True)
    model_path = 'build/iforest_model.pkl'
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")

if __name__ == "__main__":
    train_model()
