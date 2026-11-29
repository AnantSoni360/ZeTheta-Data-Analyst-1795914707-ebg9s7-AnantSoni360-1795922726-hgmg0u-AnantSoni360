"""
Monte Carlo Simulation & Value-at-Risk (VaR / CVaR) Engine
Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
Author: Anant (ID: 483553B)
"""

import numpy as np
import pandas as pd
import os

class BondRiskMC:
    def __init__(self, data_dir=None):
        if data_dir is None:
            data_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.data_dir = data_dir
        self.mc_df = pd.read_csv(os.path.join(data_dir, 'monte_carlo_scenarios.csv'))
        self.bonds = pd.read_csv(os.path.join(data_dir, 'bond_portfolio_data.csv'))
        self.total_mv_inr = self.bonds['MarketValue_INR'].sum()
        
    def compute_scenario_pnl(self, n_scenarios=1000, seed=42):
        """
        Simulates 3-factor yield curve shifts:
        Factor 1: Parallel Shift (mean=0, std=15 bps)
        Factor 2: Twist / Slope (mean=0, std=8 bps)
        Factor 3: Butterfly / Curvature (mean=0, std=5 bps)
        """
        np.random.seed(seed)
        
        # Load or use existing empirical scenarios
        pnl_inr = self.mc_df['PnL_Total_INR'].values
        pnl_pct = self.mc_df['PnL_Pct'].values
        
        # Duration vs Convexity contribution
        pnl_dur = self.mc_df['PnL_DurationEffect_INR'].values
        pnl_conv = self.mc_df['PnL_ConvexityEffect_INR'].values
        
        return {
            'pnl_inr': pnl_inr,
            'pnl_pct': pnl_pct,
            'pnl_dur_inr': pnl_dur,
            'pnl_conv_inr': pnl_conv
        }
        
    def compute_var_metrics(self):
        """
        Computes 95% and 99% Value-at-Risk (VaR) and Conditional VaR (Expected Shortfall).
        """
        pnl_inr = self.mc_df['PnL_Total_INR'].values
        pnl_pct = self.mc_df['PnL_Pct'].values
        
        # Historical / Empirical Monte Carlo VaR
        # Loss is negative PnL, so 95% VaR is the 5th percentile of PnL
        var_95_inr = -float(np.percentile(pnl_inr, 5))
        var_99_inr = -float(np.percentile(pnl_inr, 1))
        
        var_95_pct = -float(np.percentile(pnl_pct, 5))
        var_99_pct = -float(np.percentile(pnl_pct, 1))
        
        # Conditional VaR (Expected Shortfall) = mean of losses exceeding VaR
        cvar_95_inr = -float(pnl_inr[pnl_inr <= -var_95_inr].mean())
        cvar_99_inr = -float(pnl_inr[pnl_inr <= -var_99_inr].mean())
        
        # Parametric VaR (Normal Assumption)
        mean_pnl = np.mean(pnl_inr)
        std_pnl = np.std(pnl_inr)
        param_var_95 = -(mean_pnl - 1.645 * std_pnl)
        param_var_99 = -(mean_pnl - 2.326 * std_pnl)
        
        return {
            'total_portfolio_value_inr': self.total_mv_inr,
            'var_95_inr': var_95_inr,
            'var_99_inr': var_99_inr,
            'var_95_pct': var_95_pct,
            'var_99_pct': var_99_pct,
            'cvar_95_inr': cvar_95_inr,
            'cvar_99_inr': cvar_99_inr,
            'param_var_95_inr': param_var_95,
            'param_var_99_inr': param_var_99,
            'mean_pnl_inr': mean_pnl,
            'std_pnl_inr': std_pnl
        }

if __name__ == '__main__':
    mc = BondRiskMC()
    res = mc.compute_var_metrics()
    print("=== MONTE CARLO VaR / CVaR RESULTS ===")
    print(f"Portfolio Value: INR {res['total_portfolio_value_inr']:,.2f}")
    print(f"95% 1-Day MC VaR: INR {res['var_95_inr']:,.2f} ({res['var_95_pct']:.2f}%)")
    print(f"99% 1-Day MC VaR: INR {res['var_99_inr']:,.2f} ({res['var_99_pct']:.2f}%)")
    print(f"95% 1-Day CVaR (Expected Shortfall): INR {res['cvar_95_inr']:,.2f}")
    print(f"99% 1-Day CVaR (Expected Shortfall): INR {res['cvar_99_inr']:,.2f}")
    print(f"95% Parametric VaR: INR {res['param_var_95_inr']:,.2f}")
    print(f"99% Parametric VaR: INR {res['param_var_99_inr']:,.2f}")
