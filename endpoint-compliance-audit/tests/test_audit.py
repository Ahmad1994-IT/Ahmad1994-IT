import importlib.util
import unittest
from datetime import datetime, timezone
from pathlib import Path

spec=importlib.util.spec_from_file_location('endpoint_audit',Path(__file__).resolve().parents[1]/'audit.py')
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
REF=datetime(2026,11,17,tzinfo=timezone.utc)

def row(**kwargs):
    d={'device_id':'DEV-1','managed':'true','compliant':'true','encrypted':'true','protection_enabled':'true',
       'last_checkin_utc':'2026-11-16T00:00:00Z','owner_status':'active'}
    d.update(kwargs)
    return d

class EndpointTests(unittest.TestCase):
    def test_healthy(self):
        self.assertEqual([], a.assess([row()],as_of=REF))
    def test_encryption(self):
        self.assertIn('unencrypted',[x['control'] for x in a.assess([row(encrypted='false')],as_of=REF)])
    def test_stale(self):
        self.assertIn('stale-checkin',[x['control'] for x in a.assess([row(last_checkin_utc='2026-10-01T00:00:00Z')],as_of=REF)])
    def test_leaver(self):
        self.assertIn('leaver-device',[x['control'] for x in a.assess([row(owner_status='departed')],as_of=REF)])
    def test_invalid_bool(self):
        with self.assertRaises(ValueError): a.assess([row(encrypted='maybe')],as_of=REF)
    def test_future(self):
        with self.assertRaises(ValueError): a.assess([row(last_checkin_utc='2027-01-01T00:00:00Z')],as_of=REF)
    def test_duplicate(self):
        with self.assertRaises(ValueError): a.assess([row(), row()],as_of=REF)
