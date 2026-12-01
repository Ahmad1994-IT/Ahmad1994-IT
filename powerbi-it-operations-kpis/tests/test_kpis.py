import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('kpi',Path(__file__).resolve().parents[1]/'kpis.py')
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)


def row(**kw):
    d=dict(service='Core Network',month='2026-09',tickets='100',sla_breaches='5',scheduled_minutes='1000',downtime_minutes='10',actual_cost_aud='1500',budget_cost_aud='1300')
    d.update(kw)
    return d

class KPItests(unittest.TestCase):
    def test_percentages_and_variance(self):
        v=a.calculate([row()])[0]
        self.assertEqual(95,v['sla_compliance_pct'])
        self.assertEqual(99,v['availability_pct'])
        self.assertEqual(200,v['cost_variance_aud'])
    def test_aggregation(self):
        v=a.calculate([row(),row(tickets='50',sla_breaches='0')])[0]
        self.assertEqual(150,v['tickets'])
        self.assertEqual(5,v['sla_breaches'])
    def test_negative_rejected(self):
        with self.assertRaises(ValueError): a.calculate([row(tickets='-2')])
    def test_invalid_breach(self):
        with self.assertRaises(ValueError): a.calculate([row(tickets='1',sla_breaches='2')])
    def test_empty_denominator(self):
        v=a.calculate([row(tickets='0',sla_breaches='0',scheduled_minutes='0',downtime_minutes='0')])[0]
        self.assertIsNone(v['sla_compliance_pct'])
        self.assertIsNone(v['availability_pct'])
    def test_cost_noninteger(self):
        with self.assertRaises(ValueError): a.calculate([row(actual_cost_aud='12.5')])
