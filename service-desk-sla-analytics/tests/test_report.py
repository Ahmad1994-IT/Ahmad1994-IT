import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('sla_report',Path(__file__).parents[1]/'report.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


def row(**kwargs):
    r={'ticket_id':'A','priority':'P1','service':'Network','opened_at':'2026-10-01T08:00:00+00:00','responded_at':'2026-10-01T08:30:00+00:00','resolved_at':'2026-10-01T10:00:00+00:00'}
    r.update(kwargs);return r


class TestSLA(unittest.TestCase):
    def test_pass(self):
        x=module.summarize([row()]);self.assertEqual(x['response_compliance_pct'],100.0);self.assertEqual(x['mttr_hours'],2.0)
    def test_breach(self):
        x=module.summarize([row(responded_at='2026-10-01T10:00:00+00:00',resolved_at='2026-10-01T14:00:00+00:00')]);self.assertEqual(x['resolution_passed'],0)
    def test_pending(self):
        x=module.summarize([row(responded_at='',resolved_at='')]);self.assertEqual(x['response_pending'],1);self.assertIsNone(x['mttr_hours'])
    def test_chronology(self):
        with self.assertRaises(ValueError):module.summarize([row(resolved_at='2026-10-01T07:00:00+00:00')])
    def test_timezone(self):
        with self.assertRaises(ValueError):module.summarize([row(opened_at='2026-10-01T08:00:00')])


if __name__=='__main__':unittest.main()
