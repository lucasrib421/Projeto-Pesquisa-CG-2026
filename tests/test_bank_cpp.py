import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


class Banks(unittest.TestCase):
    def test_production_bank_operator(self):
        root=Path(__file__).resolve().parent.parent
        compiler=shutil.which('c++')
        if not compiler: self.skipTest('C++ compiler unavailable')
        with tempfile.TemporaryDirectory() as temp:
            executable=Path(temp)/'bank-test'
            subprocess.run([compiler,'-std=c++20','-Wall','-Wextra','-pedantic','-Werror',
                            '-I',str(root/'contours/AppIso/AppIso/Include'),str(root/'tests/bank_adaptation.cpp'),
                            '-o',str(executable)],check=True,capture_output=True)
            result=subprocess.run([str(executable)],check=True,capture_output=True,text=True)
            self.assertIn('BANK_REGRESSION_PASS',result.stdout)
