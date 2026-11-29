"""
Yield Curve Fitting Engine: Nelson-Siegel, Svensson & Bootstrapping
Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
Author: Anant (ID: 483553B)
"""

import numpy as np
import pandas as pd
from scipy.optimize import minimize
import os

def nelson_siegel(t, beta0, beta1, beta2, lambda_param):
    """
    Nelson-Siegel parametric yield curve function:
    y(t) = beta0 + beta1 * ((1 - exp(-t/lambda)) / (t/lambda)) + beta2 * (((1 - exp(-t/lambda)) / (t/lambda)) - exp(-t/lambda))
    """
    m = t / lambda_param
    term1 = (1.0 - np.exp(-m)) / m
    term2 = term1 - np.exp(-m)
    return beta0 + beta1 * term1 + beta2 * term2

def svensson(t, beta0, beta1, beta2, beta3, lambda1, lambda2):
    """
    Svensson 6-parameter extension:
    y(t) = NS(t) + beta3 * (((1 - exp(-t/lambda2)) / (t/lambda2)) - exp(-t/lambda2))
    """
    m1 = t / lambda1
    m2 = t / lambda2
    term1 = (1.0 - np.exp(-m1)) / m1
    term2 = term1 - np.exp(-m1)
    term3 = ((1.0 - np.exp(-m2)) / m2) - np.exp(-m2)
    return beta0 + beta1 * term1 + beta2 * term2 + beta3 * term3

def fit_nelson_siegel(tenors, yields):
    """
    Calibrates Nelson-Siegel parameters by minimizing sum of squared errors.
    """
    def objective(params):
        b0, b1, b2, lam = params
        if lam <= 0.05:
            return 1e6
        fitted = nelson_siegel(tenors, b0, b1, b2, lam)
        return np.sum((yields - fitted) ** 2)
        
    initial_guess = [yields.iloc[-1] if hasattr(yields, 'iloc') else yields[-1], 
                     (yields.iloc[0] - yields.iloc[-1]) if hasattr(yields, 'iloc') else (yields[0] - yields[-1]), 
                     0.0, 2.0]
    res = minimize(objective, initial_guess, method='Nelder-Mead')
    return res.x

def bootstrap_zero_rates(tenors, par_yields):
    """
    Bootstrapping algorithm to derive spot zero-coupon curve from par yields.
    """
    zero_rates = np.zeros(len(tenors))
    discount_factors = np.zeros(len(tenors))
    
    for i, (t, y) in enumerate(zip(tenors, par_yields)):
        if i == 0 or t <= 1.0:
            zero_rates[i] = y
            discount_factors[i] = 1.0 / (1.0 + y * t)
        else:
            # sum PV of coupons
            coupon = y
            pv_prior_coupons = np.sum(coupon * discount_factors[:i])
            # Price = par = 1.0 = pv_prior_coupons + (1 + coupon) * DF_t
            df_t = (1.0 - pv_prior_coupons) / (1.0 + coupon)
            discount_factors[i] = df_t
            zero_rates[i] = ((1.0 / df_t) ** (1.0 / t)) - 1.0
            
    return zero_rates, discount_factors

if __name__ == '__main__':
    data_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yc_file = os.path.join(data_dir, 'yield_curve_history.csv')
    yc_df = pd.read_csv(yc_file)
    
    # Filter latest INR curve
    inr_curve = yc_df[(yc_df['Currency'] == 'INR') & (yc_df['CurveDate'] == yc_df['CurveDate'].max())]
    if len(inr_curve) == 0:
        inr_curve = yc_df[yc_df['Currency'] == 'INR'].head(11)
        
    tenors = inr_curve['Tenor_Years'].values
    yields = inr_curve['Yield'].values
    
    b0, b1, b2, lam = fit_nelson_siegel(tenors, yields)
    fitted_yields = nelson_siegel(tenors, b0, b1, b2, lam)
    
    print("=== NELSON-SIEGEL CALIBRATION RESULTS ===")
    print(f"Beta 0 (Long-term level): {b0:.4f}")
    print(f"Beta 1 (Short-term slope): {b1:.4f}")
    print(f"Beta 2 (Medium-term curvature): {b2:.4f}")
    print(f"Lambda (Decay factor): {lam:.4f}")
    print(f"Mean Squared Error: {np.mean((yields - fitted_yields)**2):.8f}")
