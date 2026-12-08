"""Run the standalone figure generators; retain legacy data-helper imports.

All rendering and styling lives in paper/figures/fig0*_*.py. This module only
coordinates the main and independent supplemental entry points and records
the combined output provenance when explicitly regenerated.
"""
import hashlib,json,subprocess,sys
from .pipeline import ROOT,write,jsonbytes
from .figure_data import tree_records,KINDS
GENERATORS={'F1':'paper/figures/fig01_study_selection.py','F2':'paper/figures/fig02_taxonomy_tree.py','F3':'paper/figures/fig03_rq2_bubble.py','S2':'paper/figures/rq2_test_levels.py'}

def figure_names():
    """Include Python-generated F2 continuation panels without changing other generators."""
    index=json.loads((ROOT/'paper/figures/taxonomy_views.json').read_text())
    return ['study_selection','rq2_bubble','rq2_test_levels']+[view['stem'] for view in index['views']]

def collect_manifest():
    """Refresh output provenance without regenerating unrelated figures."""
    files={};sources={}
    for name in figure_names():
        source_path=ROOT/'paper/figures'/(name+'.provenance.json')
        source=json.loads(source_path.read_text());sources[name]=source
        for ext in ['pdf','svg','png']:
            path=ROOT/'paper/figures'/(name+'.'+ext)
            digest=hashlib.sha256(path.read_bytes()).hexdigest()
            assert digest==source['output_sha256'][path.name]
            files[str(path.relative_to(ROOT))]=digest
    write('results/manuscript_figure_manifest.json',jsonbytes(dict(figures=['F1','F2','F3'],
        generators=GENERATORS,supplementary_taxonomy='complete overview and paginated complete domain panels',
        F4='PENDING_RESEARCHER_APPROVAL',matplotlib_version=sources['rq2_bubble']['matplotlib_version'],
        files=files,provenance=sources)))
    return len(files)

def figures():
    for script in GENERATORS.values():
        subprocess.run([sys.executable,str(ROOT/script)],check=True,cwd=ROOT)
    count=collect_manifest()
    print(f'PASS: standalone Python generators produced {count} PDF/SVG/PNG outputs; F4 remains pending')
