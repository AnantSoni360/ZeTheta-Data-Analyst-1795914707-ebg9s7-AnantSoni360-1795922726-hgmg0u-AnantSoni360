"""
Bond Pricing, Duration, and Convexity Analytics Engine
Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
Author: Anant (ID: 483553B)
"""

import numpy as np

def bond_price(face_value, coupon_rate, ytm, maturity_years, freq=2):
    """
    Computes theoretical clean price of a fixed-rate coupon bond.
    """
    n_periods = int(round(maturity_years * freq))
    periodic_coupon = (face_value * coupon_rate) / freq
    periodic_ytm = ytm / freq
    
    if n_periods == 0:
        return face_value
        
    t = np.arange(1, n_periods + 1)
    pv_coupons = np.sum(periodic_coupon / ((1 + periodic_ytm) ** t))
    pv_face = face_value / ((1 + periodic_ytm) ** n_periods)
    
    return pv_coupons + pv_face

def macaulay_duration(face_value, coupon_rate, ytm, maturity_years, freq=2):
    """
    Computes Macaulay Duration in years.
    """
    n_periods = int(round(maturity_years * freq))
    periodic_coupon = (face_value * coupon_rate) / freq
    periodic_ytm = ytm / freq
    
    if n_periods == 0:
        return 0.0
        
    t = np.arange(1, n_periods + 1)
    cf = np.full(n_periods, periodic_coupon)
    cf[-1] += face_value
    
    pv_cf = cf / ((1 + periodic_ytm) ** t)
    total_pv = np.sum(pv_cf)
    
    weighted_time = np.sum((t / freq) * pv_cf)
    return weighted_time / total_pv

def modified_duration(face_value, coupon_rate, ytm, maturity_years, freq=2):
    """
    Computes Modified Duration: ModD = MacD / (1 + ytm/freq)
    """
    mac_dur = macaulay_duration(face_value, coupon_rate, ytm, maturity_years, freq)
    return mac_dur / (1.0 + (ytm / freq))

def convexity(face_value, coupon_rate, ytm, maturity_years, freq=2):
    """
    Computes Annualised Bond Convexity:
    Convexity = [1 / (P * (1 + y/freq)^2)] * sum[ t*(t+1)/(freq^2) * CF_t / (1 + y/freq)^t ]
    """
    n_periods = int(round(maturity_years * freq))
    periodic_coupon = (face_value * coupon_rate) / freq
    periodic_ytm = ytm / freq
    
    if n_periods == 0:
        return 0.0
        
    t = np.arange(1, n_periods + 1)
    cf = np.full(n_periods, periodic_coupon)
    cf[-1] += face_value
    
    pv_cf = cf / ((1 + periodic_ytm) ** t)
    p = np.sum(pv_cf)
    
    c_terms = (t * (t + 1.0)) / (freq ** 2) * pv_cf
    conv = np.sum(c_terms) / (p * ((1.0 + periodic_ytm) ** 2))
    return conv

def dv01(face_value, coupon_rate, ytm, maturity_years, freq=2):
    """
    Dollar Value of an 01 (DV01) per 100 face value for a 1 bp (0.0001) yield change:
    DV01 = Modified Duration * Price * 0.0001
    """
    p = bond_price(face_value, coupon_rate, ytm, maturity_years, freq)
    mod_d = modified_duration(face_value, coupon_rate, ytm, maturity_years, freq)
    return mod_d * p * 0.0001

def effective_duration(face_value, coupon_rate, ytm, maturity_years, dy=0.0001, freq=2):
    """
    Finite difference Effective Duration:
    EffD = (P_down - P_up) / (2 * P_0 * dy)
    """
    p_0 = bond_price(face_value, coupon_rate, ytm, maturity_years, freq)
    p_up = bond_price(face_value, coupon_rate, ytm + dy, maturity_years, freq)
    p_down = bond_price(face_value, coupon_rate, ytm - dy, maturity_years, freq)
    return (p_down - p_up) / (2.0 * p_0 * dy)

def effective_convexity(face_value, coupon_rate, ytm, maturity_years, dy=0.0001, freq=2):
    """
    Finite difference Effective Convexity:
    EffC = (P_down + P_up - 2 * P_0) / (P_0 * dy^2)
    """
    p_0 = bond_price(face_value, coupon_rate, ytm, maturity_years, freq)
    p_up = bond_price(face_value, coupon_rate, ytm + dy, maturity_years, freq)
    p_down = bond_price(face_value, coupon_rate, ytm - dy, maturity_years, freq)
    return (p_down + p_up - 2.0 * p_0) / (p_0 * (dy ** 2))

def price_change_taylor(mod_d, conv, dy):
    """
    Second-Order Taylor Series Price Change Approximation:
    DeltaP / P = -ModD * dy + 0.5 * Convexity * (dy)^2
    """
    return -mod_d * dy + 0.5 * conv * (dy ** 2)

if __name__ == '__main__':
    # Test with standard benchmark bond: 10-year 7.0% coupon, 7.0% YTM, Semi-annual
    fv = 100.0
    cpn = 0.07
    y = 0.07
    mat = 10.0
    
    p = bond_price(fv, cpn, y, mat)
    mac_d = macaulay_duration(fv, cpn, y, mat)
    mod_d = modified_duration(fv, cpn, y, mat)
    cvx = convexity(fv, cpn, y, mat)
    d01 = dv01(fv, cpn, y, mat)
    eff_d = effective_duration(fv, cpn, y, mat)
    eff_c = effective_convexity(fv, cpn, y, mat)
    
    print(f"Benchmark 10Y Par Bond Results:")
    print(f"Price: {p:.4f} | Par: {fv:.4f}")
    print(f"Macaulay Duration: {mac_d:.4f} years")
    print(f"Modified Duration: {mod_d:.4f} years | EffD: {eff_d:.4f}")
    print(f"Convexity: {cvx:.4f} | EffC: {eff_c:.4f}")
    print(f"DV01 per 100: {d01:.4f}")
