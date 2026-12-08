"""Reject drift in either document epoch without weakening scientific seals."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from qcc import workspace_integrity as wi
from qcc import effective_screening as es

ROOT = Path(__file__).resolve().parents[1]


class WorkspaceIntegrity(unittest.TestCase):
    def fixture(self, root):
        names = wi.REQUIRED_CURRENT | {wi.CURRENT} | {v[0] for v in wi.HISTORICAL.values()}
        for name in names:
            p = root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, p)

    def test_both_epochs_pass_and_scientific_paths_are_not_redirected(self):
        self.assertEqual(wi.validate_current(ROOT)['status'], 'PASS')
        for name in ['data/items.csv', 'docs/methodology/records/fulltext.csv',
                     'data/scopes.csv', 'data/memberships.csv', 'taxonomies/categories.csv']:
            self.assertEqual(wi.historical_path(ROOT, name), ROOT / name)
        for name, (relative, expected) in wi.HISTORICAL.items():
            self.assertEqual(hashlib.sha256(wi.historical_path(ROOT, name).read_bytes()).hexdigest(), expected)

    def test_current_unregistered_edit_and_scope_expansion_are_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT / '.cache/tmp') as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / 'AGENTS.md').write_text('unregistered instructions')
            with self.assertRaisesRegex(AssertionError, 'CURRENT_DOCUMENT_CHANGED'):
                wi.validate_current(root)
            self.fixture(root)
            m = json.loads((root / wi.CURRENT).read_text())
            m['files']['data/items.csv'] = m['files']['AGENTS.md']
            (root / wi.CURRENT).write_text(json.dumps(m))
            with self.assertRaisesRegex(AssertionError, 'CURRENT_MANIFEST_SCOPE_CHANGED'):
                wi.validate_current(root)

    def test_historical_content_tampering_or_missing_snapshot_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT / '.cache/tmp') as tmp:
            root = Path(tmp)
            self.fixture(root)
            p = root / wi.HISTORICAL['AGENTS.md'][0]
            p.write_text('fabricated history')
            with self.assertRaisesRegex(AssertionError, 'HISTORICAL_VERSION_CHANGED'):
                wi.validate_current(root)
            p.unlink()
            with self.assertRaisesRegex(AssertionError, 'HISTORICAL_VERSION_BLOCKED'):
                wi.validate_current(root)

    def test_scientific_mutation_keeps_original_fail_closed_behavior(self):
        with tempfile.TemporaryDirectory(dir=ROOT / '.cache/tmp') as tmp:
            root = Path(tmp)
            (root / 'data').mkdir()
            p = root / 'data/items.csv'
            p.write_bytes(b'modified scientific data')
            with self.assertRaisesRegex(AssertionError, 'POSSIBLE_PERSISTENT_CONTENT_CHANGE'):
                es.pinned(root, 'data/items.csv', hashlib.sha256(b'original scientific data').hexdigest())
            self.assertEqual(p.read_bytes(), b'modified scientific data')
