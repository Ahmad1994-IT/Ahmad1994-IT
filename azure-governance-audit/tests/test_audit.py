import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('cloud_audit', Path(__file__).resolve().parents[1] / 'audit.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

TAGS = {'owner':'Ops', 'environment':'lab', 'cost_center':'CC-10'}

class CloudTests(unittest.TestCase):
    def test_secure_storage(self):
        self.assertEqual([], module.assess([{'id':'s','type':'storage','tags':TAGS,'public_access':False,'encryption_at_rest':True,'minimum_tls':'1.2'}]))
    def test_public_storage(self):
        f = module.assess([{'id':'s','type':'storage','tags':TAGS,'public_access':True,'encryption_at_rest':True,'minimum_tls':'1.2'}])
        self.assertIn('public-storage', [x['control'] for x in f])
    def test_public_admin_port(self):
        f = module.assess([{'id':'n','type':'network_security_group','tags':TAGS,'inbound_rules':[{'access':'Allow','source':'0.0.0.0/0','destination_port':'22'}]}])
        self.assertIn('public-admin-port', [x['control'] for x in f])
    def test_privileged_scope(self):
        f = module.assess([{'id':'r','type':'role_assignment','tags':TAGS,'role':'Owner','scope':'/'}])
        self.assertIn('broad-privilege', [x['control'] for x in f])
    def test_required_tags(self):
        f = module.assess([{'id':'r','type':'role_assignment','tags':{},'role':'Reader','scope':'/rg'}])
        self.assertEqual(3, sum(x['control']=='missing-tag' for x in f))
    def test_invalid_flag(self):
        with self.assertRaises(ValueError):
            module.assess([{'id':'s','type':'storage','tags':TAGS,'public_access':'false','encryption_at_rest':True,'minimum_tls':'1.2'}])
    def test_duplicate_id(self):
        with self.assertRaises(ValueError):
            module.assess([{'id':'s','type':'role_assignment','tags':TAGS},{'id':'s','type':'role_assignment','tags':TAGS}])
