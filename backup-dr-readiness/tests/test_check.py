import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('dr_check',Path(__file__).parents[1]/'check.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


def system(**kw):
    x=dict(name='Demo',last_backup_at='2026-11-16T23:00:00+00:00',rpo_hours=24,rto_hours=8,last_restore_test_at='2026-11-01T00:00:00+00:00',restore_test_success=True,observed_restore_hours=2)
    x.update(kw);return {'evaluated_at':'2026-11-17T00:00:00+00:00','systems':[x]}


class TestDR(unittest.TestCase):
    def test_healthy(self):self.assertEqual(module.assess(system()),[])
    def test_rpo_breach(self):self.assertTrue(any('RPO' in x for x in module.assess(system(last_backup_at='2026-11-14T00:00:00+00:00'))))
    def test_rto_breach(self):self.assertTrue(any('RTO' in x for x in module.assess(system(observed_restore_hours=12))))
    def test_failed_restore(self):self.assertTrue(any('successful' in x for x in module.assess(system(restore_test_success=False))))
    def test_old_drill(self):self.assertTrue(any('90 days' in x for x in module.assess(system(last_restore_test_at='2026-01-01T00:00:00+00:00'))))
    def test_future_backup(self):
        with self.assertRaises(ValueError):module.assess(system(last_backup_at='2026-12-01T00:00:00+00:00'))


if __name__=='__main__':unittest.main()
