import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scripts'))
from qa_bank_results import field_unreachable


class Connectivity(unittest.TestCase):
    def field(self,center):
        class Grid:
            nx=ny=5
            land=bytes(int(0<i<4 and 0<j<4) for j in range(5) for i in range(5))
            values=[1.]*25
            def normalize(self,x): return x
        result=Grid();result.values=result.values.copy();result.values[12]=center
        return result
    def test_peak_reaches_boundary(self):
        self.assertEqual(field_unreachable(self.field(2)),set())
    def test_closed_pit_is_detected(self):
        self.assertEqual(field_unreachable(self.field(0)),{12})
    def test_flat_is_connectivity_not_hydraulics(self):
        self.assertEqual(field_unreachable(self.field(1)),set())
