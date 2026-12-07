import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))
from run_demo import build_views, evaluate, read_csv, index_sources

AS_OF = date(2026, 10, 19)

class RailDemoTests(unittest.TestCase):
    def setUp(self):
        self.internal, self.bnsf, self.up = [read_csv(ROOT/'data'/n) for n in ['trucking_summary.csv','bnsf_sample.csv','up_sample.csv']]
        self.actions, self.updates = build_views(self.internal,self.bnsf,self.up,AS_OF)
        self.by_id = {r['container']:r for r in self.actions}

    def test_high_priority(self):
        r = self.by_id['DEMO0000001']
        self.assertEqual(r['priority'], 'HIGH')
        self.assertIn('MISSING_PICKUP_NUMBER', r['flags'])

    def test_pickup_done(self):
        self.assertEqual(self.by_id['DEMO0000003']['priority'], 'DONE')

    def test_pickup_conflict(self):
        self.assertIn('PICKUP_CONFLICT', self.by_id['DEMO0000008']['flags'])
        self.assertNotEqual(self.by_id['DEMO0000008']['priority'], 'DONE')

    def test_stale(self):
        self.assertIn('STALE_OR_INVALID_SOURCE',self.by_id['DEMO0000004']['flags'])

    def test_missing(self):
        self.assertIn('MISSING_SOURCE',self.by_id['DEMO0000006']['flags'])

    def test_distinct_charge_date(self):
        r=self.by_id['DEMO0000009']
        self.assertEqual(r['first_chargeable_day'],'2026-10-20')
        self.assertEqual(r['rail_lfd'],'')
        self.assertIn('FIRST_CHARGEABLE_DAY_TOMORROW',r['flags'])

    def test_duplicate_source(self):
        rows,_=build_views(self.internal,self.bnsf+[self.bnsf[0]],self.up,AS_OF)
        self.assertIn('DUPLICATE_SOURCE',next(r for r in rows if r['container']=='DEMO0000001')['flags'])

    def test_duplicate_internal(self):
        with self.assertRaises(ValueError):
            build_views(self.internal+[self.internal[0]],self.bnsf,self.up,AS_OF)

    def test_lfd_update(self):
        self.assertIn('INTERNAL_LFD_MISSING',self.by_id['DEMO0000005']['update_need'])

    def test_unmatched_source(self):
        rows,_=build_views(self.internal,self.bnsf+[dict(self.bnsf[0],container='DEMO-UNMATCHED')],self.up,AS_OF)
        self.assertEqual(next(r for r in rows if r['container']=='DEMO-UNMATCHED')['flags'],'UNMATCHED_SOURCE')

if __name__ == '__main__':
    unittest.main()
