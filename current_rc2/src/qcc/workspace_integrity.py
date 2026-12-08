"""Versioned documentary reconciliation; scientific paths are never redirected.

The two exact historical identities below remain historical. Current documents
and executable reconciliation code have a separate, explicit content manifest.
This module never writes, reseals, or accepts an unregistered document version.
"""
from pathlib import Path
import hashlib
import json

BASE = 'docs/workspace_integrity/v1'
CURRENT = BASE + '/current_manifest.json'
HISTORICAL = {
    'AGENTS.md': (BASE + '/AGENTS.lc0297.md',
                  '29bf4963c3c5f4b464af76d516c49e505b52ea726e94d23633983aeb472d620e'),
    'src/qcc/effective_screening.py': (BASE + '/effective_screening.lc0297.py',
                  'b19c6df3ac9e44bbf8c91b70d40ee7b4e6a5ae3d74973da8b6430fd564a0cd90'),
}
REQUIRED_CURRENT = {
    'AGENTS.md', 'HANDOFF.md', 'src/qcc/effective_screening.py',
    'src/qcc/workspace_integrity.py', 'tests/test_workspace_integrity.py',
    'config/public_files.json', 'docs/AUTONOMY_REPORT.md',
    'docs/workspace_integrity/v1/README.md',
}


def historical_path(root, name):
    """Resolve only two enumerated documentary/code versions, checking identity.

    Used for historical pins and historical provenance replay, never as an
    alternative source of scientific data or current executable code.
    """
    root = Path(root)
    if name not in HISTORICAL:
        return root / name
    relative, expected = HISTORICAL[name]
    target = root / relative
    assert target.is_file(), ('HISTORICAL_VERSION_BLOCKED', name)
    assert hashlib.sha256(target.read_bytes()).hexdigest() == expected, (
        'HISTORICAL_VERSION_CHANGED', name)
    return target


def validate_current(root):
    """Validate the registered current documentary/code state without writes."""
    root = Path(root)
    record = json.loads((root / CURRENT).read_text())
    assert record['schema'] == 'QCC-WORKSPACE-DOCUMENTS-1'
    assert record['authority'] == 'RESEARCHER_AUTHORIZED_DOCUMENTARY_RECONCILIATION'
    assert set(record['files']) == REQUIRED_CURRENT, 'CURRENT_MANIFEST_SCOPE_CHANGED'
    for name, identity in record['files'].items():
        raw = (root / name).read_bytes()
        assert (hashlib.sha256(raw).hexdigest(), len(raw)) == (
            identity['sha256'], identity['size']), ('CURRENT_DOCUMENT_CHANGED', name)
    for name in HISTORICAL:
        historical_path(root, name)
    return dict(status='PASS', current_files=len(REQUIRED_CURRENT),
                historical_versions=len(HISTORICAL), scientific_path_redirects=0)


if __name__ == '__main__':
    print(json.dumps(validate_current(Path(__file__).resolve().parents[2]), sort_keys=True))
