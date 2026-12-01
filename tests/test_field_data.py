import hashlib
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"scripts"))
from field_data import FieldData


class Fields(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)
        raw=struct.pack("<6d",0,2,4,10,12,14)
        (self.path/"field.bin").write_bytes(raw)
        self.meta={"dtype":"float64-le","nx":3,"ny":2,"box":[0,0,2,1],
                   "display_isoline_range":[0,14],"source_isoline_range":[0,1],
                   "sha256":hashlib.sha256(raw).hexdigest()}
        self.write_meta()
    def write_meta(self): (self.path/"field.json").write_text(json.dumps(self.meta))
    def test_axes_and_bilinear(self):
        field=FieldData(self.path)
        self.assertEqual(field.point(2,1),(2,1))
        self.assertAlmostEqual(field.sample(.5,.5,False),6)
        self.assertAlmostEqual(field.sample(2,1),1)
        self.assertIsNone(field.sample(-1,0))
    def test_hash_corruption(self):
        (self.path/"field.bin").write_bytes(bytes(48))
        with self.assertRaises(ValueError): FieldData(self.path)
    def test_truncation(self):
        (self.path/"field.bin").write_bytes(bytes(1))
        with self.assertRaises(ValueError): FieldData(self.path)
    def test_mask_does_not_become_valid_sample(self):
        raw=bytes([0,1,1,1,1,1])
        (self.path/"domain.bin").write_bytes(raw)
        self.meta.update(land_mask="domain.bin",land_mask_sha256=hashlib.sha256(raw).hexdigest())
        self.write_meta()
        self.assertIsNone(FieldData(self.path).sample(0,0,require_land=True))
