"""
Value-at-Risk (VaR) Backtesting & Kupiec POF Test Engine
Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
Author: Anant (ID: 483553B)
"""

import numpy as np
import pandas as pd
from scipy.stats import chi2
import os

def kupiec_pof_test(n_observations, n_exceptions, confidence_level=0.99):
    """
    Kupiec Proportion of Failures (POF) Likelihood Ratio Test:
    LR_POF = -2 * ln( (1 - p)^(N - x) * p^x / ( (1 - x/N)^(N - x) * (x/N)^x ) )
    Follows Chi-Square distribution with 1 degree of freedom.
    """
    p = 1.0 - confidence_level
    x = n_exceptions
    N = n_observations
    
    if x == 0:
        lr_stat = -2.0 * np.log((1.0 - p) ** N)
    else:
        num = ((1.0 - p) ** (N - x)) * (p ** x)
        den = ((1.0 - (x / N)) ** (N - x)) * ((x / N) ** x)
        lr_stat = -2.0 * np.log(num / den)
        
    p_value = 1.0 - chi2.cdf(lr_stat, df=1)
    # Critical value at alpha=0.05 is 3.841
    is_accepted = lr_stat < 3.841
    
    return {
        'n_observations': N,
        'n_exceptions': x,
        'expected_exceptions': N * p,
        'exception_rate': x / N,
        'lr_stat': lr_stat,
        'p_value': p_value,
        'is_accepted': is_accepted,
        'decision': 'ACCEPTED (Model Accurately Calibrated)' if is_accepted else 'REJECTED'
    }

def run_backtest():
    data_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    mc_df = pd.read_csv(os.path.join(data_dir, 'monte_carlo_scenarios.csv'))
    
    pnl = mc_df['PnL_Total_INR'].values
    var_99 = -np.percentile(pnl, 1) # 99% 1-day VaR
    var_95 = -np.percentile(pnl, 5) # 95% 1-day VaR
    
    exc_99 = np.sum(pnl < -var_99)
    exc_95 = np.sum(pnl < -var_95)
    
    res_99 = kupiec_pof_test(len(pnl), exc_99, confidence_level=0.99)
    res_95 = kupiec_pof_test(len(pnl), exc_95, confidence_level=0.95)
    
    print("=== KUPIEC POF BACKTEST RESULTS ===")
    print(f"99% VaR: Exceptions={exc_99} / {len(pnl)} | LR Stat={res_99['lr_stat']:.4f} | p-value={res_99['p_value']:.4f} | {res_99['decision']}")
    print(f"95% VaR: Exceptions={exc_95} / {len(pnl)} | LR Stat={res_95['lr_stat']:.4f} | p-value={res_95['p_value']:.4f} | {res_95['decision']}")
    
    return res_99, res_95

if __name__ == '__main__':
    run_backtest()
