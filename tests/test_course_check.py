import sys
import math
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scripts'))
from course_check import course_diagnostics


class Courses(unittest.TestCase):
    def setUp(self):
        self.nodes={0:dict(x=0,y=0,height=0,coast=True),1:dict(x=1,y=0,height=0,coast=False),
                    2:dict(x=2,y=0,height=.1,coast=False)}
        self.neighbours={0:{1},1:{0,2},2:{1}}
    def test_direct(self):
        r=course_diagnostics(self.nodes,self.neighbours,[0,1,2],1)
        self.assertTrue(r['direct']);self.assertTrue(r['graph_course_valid'])
    def test_explicit_extension_and_plateau(self):
        r=course_diagnostics(self.nodes,self.neighbours,[1,2],1)
        self.assertEqual(r['delivered_ids'],[2,1,0]);self.assertEqual(r['graph_flat_edges'],1)
    def test_too_far(self):
        self.assertFalse(course_diagnostics(self.nodes,self.neighbours,[1,2],.1)['graph_course_valid'])
    def test_receiver_does_not_change_with_heights(self):
        r=course_diagnostics(self.nodes,self.neighbours,[1,2],1)
        self.nodes[0]['height']=.2
        s=course_diagnostics(self.nodes,self.neighbours,[1,2],1)
        self.assertEqual(r['receiver'],s['receiver']);self.assertFalse(s['graph_course_valid'])
    def test_gap(self):
        self.assertFalse(course_diagnostics(self.nodes,self.neighbours,[0,2],1)['graph_course_valid'])
    def test_reconstructed_ramp(self):
        class Ramp:
            dx=dy=1
            def sample(self,x,y,**kwargs): return .1*x
        for node in self.nodes.values(): node['target_elevation']=node['height']
        r=course_diagnostics(self.nodes,self.neighbours,[0,1,2],1,Ramp())
        self.assertTrue(r['field_nonascending'])
    def test_missing_field_sample_is_not_success(self):
        class Missing:
            dx=dy=1
            def sample(self,x,y,**kwargs): return None if x<.4 else .1*x
        for node in self.nodes.values(): node['target_elevation']=node['height']
        r=course_diagnostics(self.nodes,self.neighbours,[0,1,2],1,Missing())
        self.assertFalse(r['field_nonascending']);self.assertGreater(r['field_missing_samples'],0)
    def test_inter_node_barrier(self):
        class Waves:
            dx=dy=1
            def sample(self,x,y,**kwargs): return .01*math.sin(math.pi*x)
        for node in self.nodes.values(): node['target_elevation']=node['height']
        r=course_diagnostics(self.nodes,self.neighbours,[0,1,2],1,Waves())
        self.assertFalse(r['field_nonascending'])
        self.assertAlmostEqual(r['field_max_barrier_rise'],.02)
