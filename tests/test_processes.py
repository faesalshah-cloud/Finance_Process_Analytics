import unittest
import numpy as np
from run import run
class ProcessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=run()
    def test_count(self):
        self.assertEqual(len(self.r),7)
    def test_ar(self):
        d=self.r['receivables']
        np.testing.assert_allclose(d.outstanding+d.paid,d.amount)
    def test_ap(self):
        d=self.r['payables']
        self.assertTrue((d.due_now<=d.outstanding).all())
    def test_p2p(self):
        d=self.r['p2p']
        self.assertTrue((d[d.duplicated(['supplier','invoice'],keep=False)].status=='review').all())
        self.assertTrue((d.status=='review').any())
    def test_o2c(self):
        d=self.r['o2c']
        np.testing.assert_allclose(d.unbilled+d.receivable+d.collected_value,d.shipped_value)
    def test_bank(self):
        d=self.r['bank_reconciliation']
        self.assertTrue((d[d.status=='matched'].difference.abs()<.01).all())
    def test_close(self):
        d=self.r['financial_close']
        self.assertTrue(d[d.status=='overdue'].completed_day.isna().all())
    def test_wc(self):
        d=self.r['working_capital']
        np.testing.assert_allclose(d.ccc,d.dso+d.dio-d.dpo)
