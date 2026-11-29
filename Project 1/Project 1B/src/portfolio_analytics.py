"""
Portfolio Analytics, Key Rate Duration (KRD) & Sector Aggregation Engine
Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
Author: Anant (ID: 483553B)
"""

import pandas as pd
import numpy as np
import os

def load_portfolio(data_dir=None):
    if data_dir is None:
        data_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(data_dir, 'bond_portfolio_data.csv')
    return pd.read_csv(file_path)

def compute_portfolio_metrics(df):
    """
    Computes portfolio-level market value, weighted duration, convexity, and DV01.
    """
    total_mv_inr = df['MarketValue_INR'].sum()
    weights = df['MarketValue_INR'] / total_mv_inr
    
    port_mod_dur = (df['ModifiedDuration'] * weights).sum()
    port_mac_dur = (df['MacaulayDuration'] * weights).sum()
    port_eff_dur = (df['EffectiveDuration'] * weights).sum()
    port_conv = (df['Convexity'] * weights).sum()
    port_eff_conv = (df['EffectiveConvexity'] * weights).sum()
    port_ytm = (df['YieldToMaturity'] * weights).sum()
    port_coupon = (df['CouponRate'] * weights).sum()
    port_mat = (df['YearsToMaturity'] * weights).sum()
    
    # Position DV01 in INR = MarketValue_INR * ModifiedDuration * 0.0001
    df['Position_DV01_INR'] = df['MarketValue_INR'] * df['ModifiedDuration'] * 0.0001
    port_dv01_inr = df['Position_DV01_INR'].sum()
    
    # Currency allocation
    ccy_summary = df.groupby('Currency').agg(
        Count=('BondID', 'count'),
        MarketValue_INR=('MarketValue_INR', 'sum'),
        Weight=('MarketValue_INR', lambda x: x.sum() / total_mv_inr),
        Weighted_ModDur=('ModifiedDuration', lambda x: (x * df.loc[x.index, 'MarketValue_INR']).sum() / df.loc[x.index, 'MarketValue_INR'].sum()),
        Weighted_Convexity=('Convexity', lambda x: (x * df.loc[x.index, 'MarketValue_INR']).sum() / df.loc[x.index, 'MarketValue_INR'].sum())
    ).reset_index()
    
    # Sector allocation
    sector_summary = df.groupby('Sector').agg(
        Count=('BondID', 'count'),
        MarketValue_INR=('MarketValue_INR', 'sum'),
        Weight=('MarketValue_INR', lambda x: x.sum() / total_mv_inr),
        Weighted_ModDur=('ModifiedDuration', lambda x: (x * df.loc[x.index, 'MarketValue_INR']).sum() / df.loc[x.index, 'MarketValue_INR'].sum()),
        Weighted_Convexity=('Convexity', lambda x: (x * df.loc[x.index, 'MarketValue_INR']).sum() / df.loc[x.index, 'MarketValue_INR'].sum())
    ).reset_index()
    
    # Credit Rating allocation
    rating_summary = df.groupby('CreditRating').agg(
        Count=('BondID', 'count'),
        MarketValue_INR=('MarketValue_INR', 'sum'),
        Weight=('MarketValue_INR', lambda x: x.sum() / total_mv_inr),
        Weighted_ModDur=('ModifiedDuration', lambda x: (x * df.loc[x.index, 'MarketValue_INR']).sum() / df.loc[x.index, 'MarketValue_INR'].sum())
    ).reset_index()
    
    # Key Rate Duration (KRD) Bucket Breakdown
    krd_summary = df.groupby('KeyRateBucket').agg(
        Count=('BondID', 'count'),
        MarketValue_INR=('MarketValue_INR', 'sum'),
        Weight=('MarketValue_INR', lambda x: x.sum() / total_mv_inr),
        KRD=('ModifiedDuration', lambda x: (x * df.loc[x.index, 'MarketValue_INR']).sum() / total_mv_inr),
        DV01_INR=('Position_DV01_INR', 'sum')
    ).reset_index()
    
    return {
        'total_market_value_inr': total_mv_inr,
        'portfolio_mod_duration': port_mod_dur,
        'portfolio_mac_duration': port_mac_dur,
        'portfolio_eff_duration': port_eff_dur,
        'portfolio_convexity': port_conv,
        'portfolio_eff_convexity': port_eff_conv,
        'portfolio_ytm': port_ytm,
        'portfolio_coupon': port_coupon,
        'portfolio_maturity': port_mat,
        'portfolio_dv01_inr': port_dv01_inr,
        'currency_summary': ccy_summary,
        'sector_summary': sector_summary,
        'rating_summary': rating_summary,
        'krd_summary': krd_summary
    }

if __name__ == '__main__':
    df = load_portfolio()
    results = compute_portfolio_metrics(df)
    print("=== PORTFOLIO ANALYTICS RESULTS ===")
    print(f"Total Market Value: INR {results['total_market_value_inr']:,.2f}")
    print(f"Weighted Modified Duration: {results['portfolio_mod_duration']:.4f} years")
    print(f"Weighted Convexity: {results['portfolio_convexity']:.4f}")
    print(f"Total Portfolio DV01: INR {results['portfolio_dv01_inr']:,.2f}")
    print("\n--- Key Rate Duration (KRD) Profile ---")
    print(results['krd_summary'][['KeyRateBucket', 'Weight', 'KRD', 'DV01_INR']])
