"""Exercise the mandatory boundary with real PDFs and pdfinfo, without LaTeX."""
from pathlib import Path
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/check_main_page_limit.py'
spec = importlib.util.spec_from_file_location('page_gate', SCRIPT)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

def pdf_with_pages(path, count):
    """Minimal valid PDF fixture; each page is a real page-tree object."""
    objects = [b'<< /Type /Catalog /Pages 2 0 R >>',
               ('<< /Type /Pages /Count %d /Kids [%s] >>' %
                (count, ' '.join(f'{i+3} 0 R' for i in range(count)))).encode()]
    objects += [b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << >> >>'] * count
    raw = bytearray(b'%PDF-1.4\n'); offsets = [0]
    for i, obj in enumerate(objects, 1):
        offsets.append(len(raw));raw.extend(f'{i} 0 obj\n'.encode()+obj+b'\nendobj\n')
    xref=len(raw);raw.extend(f'xref\n0 {len(offsets)}\n0000000000 65535 f \n'.encode())
    for offset in offsets[1:]:raw.extend(f'{offset:010d} 00000 n \n'.encode())
    raw.extend(f'trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode())
    path.write_bytes(raw)

class MainPageLimitTests(unittest.TestCase):
    def setUp(self):
        cache=ROOT/'.cache/phase3_4_1';cache.mkdir(parents=True,exist_ok=True)
        self.tmp=tempfile.TemporaryDirectory(dir=cache);self.addCleanup(self.tmp.cleanup)
        self.folder=Path(self.tmp.name)

    def test_35_pages_pass_with_references_included(self):
        pdf=self.folder/'boundary.pdf';pdf_with_pages(pdf,35)
        report=gate.inspect_pdf(pdf)
        self.assertEqual((report['status'],report['pages']),('PASS',35))
        self.assertTrue(report['references_included'])

    def test_36_pages_fail_cli_and_persist_failure(self):
        pdf=self.folder/'too_long.pdf';pdf_with_pages(pdf,36);record=self.folder/'failure.json'
        result=subprocess.run([sys.executable,'-B',str(SCRIPT),str(pdf),'--record',str(record)],capture_output=True,text=True)
        self.assertEqual(result.returncode,4)
        self.assertEqual(json.loads(record.read_text())['status'],'FAIL')
        self.assertEqual(json.loads(result.stdout)['pages'],36)

    def test_missing_and_invalid_pdf_fail_closed(self):
        self.assertEqual(gate.inspect_pdf(self.folder/'missing.pdf')['status'],'FAIL')
        bad=self.folder/'invalid.pdf';bad.write_text('not a PDF')
        self.assertEqual(gate.inspect_pdf(bad)['status'],'FAIL')

if __name__=='__main__':unittest.main()
