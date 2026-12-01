import importlib.util
import unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('drift', Path(__file__).resolve().parents[1]/'scan.py')
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
root=Path(__file__).resolve().parents[1]

class CiscoTests(unittest.TestCase):
    def test_compliant_sample(self):
        self.assertEqual([], a.assess((root/'sample_switch.txt').read_text()))
    def test_bad_demo(self):
        codes={x['control'] for x in a.assess((root/'demo_insecure_switch.txt').read_text())}
        self.assertTrue({'plain-http','remote-transport','open-trunk','access-bpduguard','ssh-version'} <= codes)
    def test_telnet(self):
        out=a.assess('ip ssh version 2\n!\nline vty 0 4\n transport input telnet\n!')
        self.assertIn('remote-transport', [x['control'] for x in out])
    def test_missing_vty(self):
        out=a.assess('ip ssh version 2\n')
        self.assertIn('vty-unverified',[x['control'] for x in out])
    def test_trunk_allowed(self):
        out=a.assess('ip ssh version 2\n!\nline vty 0 4\n transport input ssh\n!\ninterface Gi0/2\n switchport mode trunk\n switchport trunk allowed vlan 10,20\n!')
        self.assertEqual([], out)
