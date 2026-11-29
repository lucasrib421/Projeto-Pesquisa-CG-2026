import contextlib
import copy
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'scripts'))
import field_study
from qa_bank_results import comparable_fields,verified_analysis


class HarnessIsolation(unittest.TestCase):
    def test_selection_ignores_unrelated_existing_analysis(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp).resolve();out=root/'artifacts/run/e3'
            data=out.parent/'datasets/original/baixo'
            stale=data/'old-prototype/seed-999';stale.mkdir(parents=True)
            def result(path,seed):
                return dict(path=str(path.relative_to(root)),seed=seed,nodal_bed_mae=0,nodal_incised_pct=0,
                            field_bed_error_mean=0,field_incision_pct=0,field_gradient_p95=0,field_gradient_max=0,
                            field_max_barrier_rise=0,graph_course_valid=True,field_nonascending=True)
            (stale/'analysis.json').write_text(json.dumps(result(stale,999)))
            argv=['field-study','--out',str(out),'--profiles','baixo','--modes','control','--seeds','239']
            with patch.object(field_study,'ROOT',root),patch.object(sys,'argv',argv),patch.object(field_study,'analyse',side_effect=lambda p:result(p,239)),contextlib.redirect_stdout(io.StringIO()):
                field_study.main()
            report=json.loads((out/'report.json').read_text())
            self.assertEqual(len(report['runs']),1)
            self.assertEqual(report['runs'][0]['mode'],'control')
            self.assertEqual(report['runs'][0]['seed'],239)
    def test_stale_analysis_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp);(path/'field.bin').write_bytes(b'old')
            (path/'analysis.json').write_text(json.dumps({'inputs_sha256':{'field.bin':hashlib.sha256(b'old').hexdigest()}}))
            verified_analysis(path)
            (path/'field.bin').write_bytes(b'new')
            with self.assertRaises(ValueError): verified_analysis(path)
    def field(self):
        return SimpleNamespace(meta={'dtype':'float64-le','order':'j-major, i-fast','nx':2,'ny':2,
                                    'box':[0,0,1,1],'source_isoline_range':[0,1],
                                    'display_isoline_range':[0,2500],'png_flip_y':True},land=bytes([0,1,1,1]))
    def test_shape_scale_orientation_preflight(self):
        a=self.field()
        for key,value in [('nx',4),('ny',4),('box',[0,0,2,2]),('display_isoline_range',[0,5000]),
                          ('source_isoline_range',[.1,1]),('png_flip_y',False)]:
            with self.subTest(key=key):
                b=copy.deepcopy(a);b.meta[key]=value
                with self.assertRaises(ValueError): comparable_fields(a,b)
    def test_identical_fields_are_comparable(self):
        comparable_fields(self.field(),self.field())
