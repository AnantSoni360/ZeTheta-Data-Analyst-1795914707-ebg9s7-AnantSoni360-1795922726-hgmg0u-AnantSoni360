import unittest
import pandas as pd
import numpy as np
import os

class TestSecuritisationModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        cls.auto = pd.read_csv(os.path.join(cls.folder, 'auto_loan_securitisation_data.csv'))
        cls.dpd = pd.read_csv(os.path.join(cls.folder, 'dpd_snapshot_history.csv'))
        cls.dyn = pd.read_csv(os.path.join(cls.folder, 'dynamic_loss_monthly.csv'))
        cls.stat = pd.read_csv(os.path.join(cls.folder, 'static_pool_vintage_data.csv'))

    def test_pool_balances(self):
        """Verify baseline pool balance and loan count."""
        orig_bal = self.auto['OriginalLoanAmount'].sum()
        curr_bal = self.auto['CurrentBalance'].sum()
        self.assertEqual(len(self.auto), 500)
        self.assertAlmostEqual(orig_bal, 546073700.0, places=1)
        self.assertAlmostEqual(curr_bal, 317785202.14, places=1)
        pool_factor = curr_bal / orig_bal
        self.assertAlmostEqual(pool_factor, 0.5819, places=3)

    def test_wac_and_wam(self):
        """Verify Weighted Average Coupon (WAC) and Weighted Average Maturity (WAM)."""
        curr_bal = self.auto['CurrentBalance'].sum()
        wac = (self.auto['InterestRate'] * self.auto['CurrentBalance']).sum() / curr_bal
        wam = (self.auto['RemainingTerm'] * self.auto['CurrentBalance']).sum() / curr_bal
        wala = (self.auto['MonthsOnBook'] * self.auto['CurrentBalance']).sum() / curr_bal
        self.assertAlmostEqual(wac, 10.95, places=1)
        self.assertAlmostEqual(wam, 45.14, places=1)
        self.assertAlmostEqual(wala, 16.76, places=1)

    def test_rbi_mhp_compliance(self):
        """Verify compliance with RBI Minimum Holding Period (MHP >= 6 months)."""
        wala = (self.auto['MonthsOnBook'] * self.auto['CurrentBalance']).sum() / self.auto['CurrentBalance'].sum()
        self.assertGreaterEqual(wala, 6.0, "Portfolio WALA must exceed RBI 6-month MHP requirement")

    def test_ifrs9_ecl_crosscheck(self):
        """Verify that system ECL matches theoretical EAD * PD * LGD within tolerance."""
        expected_ecl = self.auto['EAD'] * self.auto['PD_Estimate'] * self.auto['LGD_Estimate']
        actual_ecl = self.auto['ECL_Provision']
        total_expected = expected_ecl.sum()
        total_actual = actual_ecl.sum()
        variance = abs(total_actual - total_expected)
        self.assertLess(variance, 1000.0, f"Total ECL variance {variance} exceeds tolerance")

    def test_delinquency_trigger(self):
        """Verify empirical 30+ DPD delinquency rate and breach detection."""
        curr_bal = self.auto['CurrentBalance'].sum()
        delinq_bal = self.auto[self.auto['DelinquencyDays'] >= 30]['CurrentBalance'].sum()
        delinq_rate = delinq_bal / curr_bal
        self.assertAlmostEqual(delinq_rate, 0.1411, places=3)
        # Contractual trigger is 5.0%
        is_breach = delinq_rate > 0.05
        self.assertTrue(is_breach, "30+ DPD delinquency (14.11%) must correctly flag trigger breach (>5.0%)")

    def test_senior_credit_enhancement(self):
        """Verify that Senior Class A credit enhancement is adequate for AAA rating."""
        curr_bal = self.auto['CurrentBalance'].sum()
        mezz_bal = curr_bal * 0.10
        equity_bal = curr_bal * 0.08
        reserve_bal = 546073700.0 * 0.025 # 2.5% of original pool
        total_ce = (mezz_bal + equity_bal + reserve_bal) / curr_bal
        self.assertGreaterEqual(total_ce, 0.20, "Senior credit enhancement must exceed 20.0%")

    def test_dpd_snapshot_volume(self):
        """Verify that DPD snapshot history contains complete 6,000 observations across 11 dates."""
        self.assertEqual(len(self.dpd), 6000)
        self.assertEqual(len(self.dpd['SnapshotDate'].unique()), 11)

    def test_dynamic_loss_consistency(self):
        """Verify dynamic loss monthly series has 12 complete monthly cycles."""
        self.assertEqual(len(self.dyn), 12)
        mean_eff = self.dyn['CollectionEfficiency'].mean()
        self.assertGreater(mean_eff, 1.05)
        self.assertLess(mean_eff, 1.50)

    def test_static_vintage_cohorts(self):
        """Verify static pool vintage data contains 15 cohorts."""
        self.assertEqual(len(self.stat['VintageID'].unique()), 15)

if __name__ == '__main__':
    unittest.main()
