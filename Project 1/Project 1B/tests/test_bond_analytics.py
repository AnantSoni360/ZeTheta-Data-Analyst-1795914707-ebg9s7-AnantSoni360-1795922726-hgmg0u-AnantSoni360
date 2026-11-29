"""
Unit Test Suite for Fixed Income & Convexity Sensitivity Analytics
Pinnacle Fixed Income Partners | Project 1B: Convexity Sensitivity AI Agent
Author: Anant (ID: 483553B)
"""

import unittest
import numpy as np
import pandas as pd
import os
import sys

# Add src to sys.path
src_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src')
sys.path.append(src_dir)

from bond_pricing import (
    bond_price, macaulay_duration, modified_duration, convexity, dv01,
    effective_duration, effective_convexity, price_change_taylor
)
from portfolio_analytics import compute_portfolio_metrics
from monte_carlo import BondRiskMC
from var_backtest import kupiec_pof_test

class TestBondAnalytics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        cls.bonds = pd.read_csv(os.path.join(cls.data_dir, 'bond_portfolio_data.csv'))
        cls.mc = pd.read_csv(os.path.join(cls.data_dir, 'monte_carlo_scenarios.csv'))

    def test_par_bond_price(self):
        """A bond priced at par yield must equal face value."""
        p = bond_price(100.0, 0.07, 0.07, 10.0, freq=2)
        self.assertAlmostEqual(p, 100.0, places=4)

    def test_duration_convexity_closed_form(self):
        """Verify modified duration and convexity on 10Y 7% par bond."""
        fv, cpn, y, mat = 100.0, 0.07, 0.07, 10.0
        mac_d = macaulay_duration(fv, cpn, y, mat)
        mod_d = modified_duration(fv, cpn, y, mat)
        cvx = convexity(fv, cpn, y, mat)
        
        self.assertGreater(mac_d, 7.0)
        self.assertLess(mac_d, 7.5)
        self.assertAlmostEqual(mod_d, mac_d / (1.0 + 0.07/2), places=4)
        self.assertGreater(cvx, 60.0)

    def test_effective_duration_alignment(self):
        """Effective duration from finite difference should match analytical modified duration within 0.01."""
        fv, cpn, y, mat = 100.0, 0.07, 0.07, 10.0
        mod_d = modified_duration(fv, cpn, y, mat)
        eff_d = effective_duration(fv, cpn, y, mat, dy=0.0001)
        self.assertAlmostEqual(mod_d, eff_d, places=2)

    def test_dv01_calculation(self):
        """DV01 must equal Modified Duration * Price * 0.0001."""
        fv, cpn, y, mat = 100.0, 0.07, 0.07, 10.0
        p = bond_price(fv, cpn, y, mat)
        mod_d = modified_duration(fv, cpn, y, mat)
        expected_dv01 = mod_d * p * 0.0001
        actual_dv01 = dv01(fv, cpn, y, mat)
        self.assertAlmostEqual(expected_dv01, actual_dv01, places=5)

    def test_portfolio_aggregation(self):
        """Verify 300 bonds portfolio market value and weighted duration."""
        res = compute_portfolio_metrics(self.bonds)
        self.assertEqual(len(self.bonds), 300)
        self.assertAlmostEqual(res['total_market_value_inr'], 32059345.97, places=1)
        self.assertAlmostEqual(res['portfolio_mod_duration'], 4.2031, places=2)
        self.assertAlmostEqual(res['portfolio_convexity'], 44.0612, places=1)

    def test_monte_carlo_var(self):
        """Verify Monte Carlo 95% and 99% VaR are positive risk measures."""
        mc_engine = BondRiskMC(self.data_dir)
        var_res = mc_engine.compute_var_metrics()
        self.assertGreater(var_res['var_95_inr'], 1500000.0)
        self.assertGreater(var_res['var_99_inr'], var_res['var_95_inr'])
        self.assertGreater(var_res['cvar_99_inr'], var_res['var_99_inr'])

    def test_kupiec_pof_backtest(self):
        """Verify that Kupiec test correctly accepts a calibrated VaR model."""
        test_res = kupiec_pof_test(1000, 10, confidence_level=0.99)
        self.assertTrue(test_res['is_accepted'])

if __name__ == '__main__':
    unittest.main()
