"""
Machine Learning Bond Price Sensitivity Models: Random Forest, XGBoost & Neural Network
Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
Author: Anant (ID: 483553B)
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import xgboost as xgb
import os

def prepare_data(data_dir=None):
    if data_dir is None:
        data_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
    mc_df = pd.read_csv(os.path.join(data_dir, 'monte_carlo_scenarios.csv'))
    bonds = pd.read_csv(os.path.join(data_dir, 'bond_portfolio_data.csv'))
    
    # Feature matrix X: Scenario yield shift factors
    X = mc_df[['ParallelShift_bps', 'TwistFactor_bps', 'ButterflyFactor_bps']]
    # Target y: PnL Percentage
    y = mc_df['PnL_Pct']
    
    return train_test_split(X, y, test_size=0.2, random_state=42)

def train_and_evaluate_models():
    X_train, X_test, y_train, y_test = prepare_data()
    
    models = {
        'Random Forest': RandomForestRegressor(n_estimators=100, max_depth=6, random_state=42),
        'XGBoost': xgb.XGBRegressor(n_estimators=100, max_depth=4, learning_rate=0.08, random_state=42),
        'Neural Network (MLP)': MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=500, random_state=42)
    }
    
    results = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        
        r2 = r2_score(y_test, preds)
        rmse = np.sqrt(mean_squared_error(y_test, preds))
        mae = mean_absolute_error(y_test, preds)
        
        results[name] = {
            'model': model,
            'r2': r2,
            'rmse': rmse,
            'mae': mae
        }
        print(f"[{name}] R2: {r2:.4f} | RMSE: {rmse:.4f} | MAE: {mae:.4f}")
        
    return results

if __name__ == '__main__':
    train_and_evaluate_models()
