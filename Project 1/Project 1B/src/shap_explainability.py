"""
SHAP Explainability & Feature Importance Analysis
Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
Author: Anant (ID: 483553B)
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import os

def run_feature_importance():
    data_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    mc_df = pd.read_csv(os.path.join(data_dir, 'monte_carlo_scenarios.csv'))
    
    features = ['ParallelShift_bps', 'TwistFactor_bps', 'ButterflyFactor_bps']
    X = mc_df[features]
    y = mc_df['PnL_Pct']
    
    rf = RandomForestRegressor(n_estimators=100, max_depth=6, random_state=42)
    rf.fit(X, y)
    
    importances = rf.feature_importances_
    
    print("=== FEATURE IMPORTANCE & RISK DRIVER RANKING ===")
    for feat, imp in zip(features, importances):
        print(f"{feat:25s}: {imp*100:6.2f}% Contribution")
        
    return dict(zip(features, importances))

if __name__ == '__main__':
    run_feature_importance()
