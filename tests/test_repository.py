import subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class RepositoryTest(unittest.TestCase):
    def test_validation(self):
        subprocess.run([sys.executable,str(ROOT/'scripts/validate.py')],check=True)
    def test_no_runtime_connectors(self):
        for p in (ROOT/'plugins').iterdir():
            self.assertFalse((p/'.mcp.json').exists())
            self.assertFalse((p/'.app.json').exists())
if __name__=='__main__': unittest.main()
