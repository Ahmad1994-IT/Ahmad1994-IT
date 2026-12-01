import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('identity_audit',Path(__file__).parents[1]/'audit.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


def user(**kwargs):
    data=dict(user_id='u1',display_name='Example',department='IT',status='active',enabled='true',privileged='false',mfa_enabled='true',last_signin_days='10')
    data.update(kwargs)
    return data


class TestIdentityAudit(unittest.TestCase):
    def test_healthy(self):self.assertEqual(module.assess([user()]),[])
    def test_leaver(self):self.assertTrue(any('terminated' in x for x in module.assess([user(status='terminated')])))
    def test_privileged_no_mfa(self):self.assertTrue(any('privileged' in x for x in module.assess([user(privileged='true',mfa_enabled='false')])))
    def test_stale(self):self.assertTrue(any('90' in x for x in module.assess([user(last_signin_days='90')])))
    def test_invalid_bool(self):
        with self.assertRaises(ValueError):module.assess([user(enabled='maybe')])
    def test_duplicate(self):self.assertTrue(any('duplicate' in x for x in module.assess([user(),user()])))


if __name__=='__main__':unittest.main()
