import importlib.util
import unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location('network_audit', Path(__file__).parents[1] / 'audit.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestNetworkPolicy(unittest.TestCase):
    def setUp(self):
        self.policy = {'default_action': 'deny', 'zones': {'student':'10.50.30.0/24','admin':'10.50.10.0/24'}, 'rules': []}

    def test_secure_default(self):
        self.assertEqual(module.assess(self.policy), [])

    def test_student_admin_exposure(self):
        self.policy['rules'].append({'id':'X','source':'student','destination':'admin','protocol':'tcp','port':443,'action':'allow','reason':'test'})
        self.assertTrue(any('HIGH' in f for f in module.assess(self.policy)))

    def test_overbroad_rule(self):
        self.policy['rules'].append({'id':'Y','source':'any','destination':'admin','protocol':'any','port':'any','action':'allow','reason':'test'})
        self.assertTrue(any('broad' in f for f in module.assess(self.policy)))

    def test_invalid_port(self):
        self.policy['rules'].append({'id':'Z','source':'student','destination':'admin','protocol':'tcp','port':70000,'action':'deny'})
        with self.assertRaises(ValueError): module.assess(self.policy)


if __name__ == '__main__': unittest.main()
