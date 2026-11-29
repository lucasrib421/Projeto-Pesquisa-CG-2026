import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scripts'))
from field_study import section_stats


class Sections(unittest.TestCase):
    nodes={0:{'x':0,'y':-10},1:{'x':0,'y':0},2:{'x':0,'y':10}}
    def test_linear_plane(self):
        class Plane:
            def sample(self,x,y,**kwargs): return .01*x+.02*y
        stats,_=section_stats(Plane(),self.nodes,[0,1,2],.09)
        self.assertAlmostEqual(stats['field_gradient_p95'],.01)
        self.assertEqual(stats['field_incision_pct'],0)
    def test_symmetric_valley_is_both_incised_and_steep(self):
        class Valley:
            def sample(self,x,y,**kwargs): return .01*abs(x)
        stats,_=section_stats(Valley(),self.nodes,[0,1,2],.09)
        self.assertAlmostEqual(stats['field_gradient_max'],.01)
        self.assertEqual(stats['field_incision_pct'],100)
    def test_incomplete_section_not_counted_as_success(self):
        class Missing:
            def sample(self,x,y,**kwargs): return None if x>50 else .01*abs(x)
        stats,rows=section_stats(Missing(),self.nodes,[0,1,2],.09)
        self.assertEqual(stats['eligible_sections'],0)
        self.assertIsNone(stats['field_gradient_p95'])
        self.assertTrue(all(not row['eligible'] for row in rows))
