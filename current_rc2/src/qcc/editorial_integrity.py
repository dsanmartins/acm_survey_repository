"""Strict, explicit ACM V2 epoch checks; historical validators are unchanged.

No historical_path interception, monkey-patching, missing-log replacement,
scientific-path fallback, or automatic manifest update is implemented here.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
BASE = 'docs/editorial_integrity/v1'
MANIFEST = BASE+'/transition.json'
MISSING = ('results/effective_screening/compilation_execution.log',
           'results/effective_screening/validation_execution.log')
HISTORICAL_OVERLAY_NAMES = {
    'Makefile','data/bibliography/citation_traceability.csv',
    'paper/figures/README.md','paper/figures/fig03_rq2_bubble.py',
    'paper/figures/rq2_bubble.pdf','paper/figures/rq2_bubble.png',
    'paper/figures/rq2_bubble.svg','paper/figures/rq2_bubble.provenance.json',
    'paper/main.tex','paper/presentation_tables/related_surveys.tex',
    'paper/presentation_tables/representation_obligations.tex',
    'paper/sections/05_results.tex','paper/sections/07_discussion.tex','paper/supplement.tex',
    'paper/tables/results_coverage.tex','paper/tables/rq1_phenomena.tex',
    'paper/tables/rq2_distribution.tex','paper/tables/rq3_representations.tex',
    'paper/tables/rq4_conditions.tex','paper/tables/rq5_candidates.tex',
    'paper/tables/verdict_mechanisms.tex','results/figure_statistics.json',
    'src/qcc/bibliography.py','src/qcc/presentation.py',
    'src/qcc/presentation_figures.py','src/qcc/results_tables.py',
}


def identity(path):
    raw = path.read_bytes()
    return dict(sha256=hashlib.sha256(raw).hexdigest(), size=len(raw))


def current_paths(root):
    names = set()
    for base in ['data','taxonomies','src/qcc','tests','paper','docs/methodology','docs/workspace_integrity']:
        for p in (root/base).rglob('*'):
            if not p.is_file() or '__pycache__' in p.parts or 'build' in p.relative_to(root).parts:
                continue
            if base in ['src/qcc','tests'] and p.suffix != '.py': continue
            names.add(str(p.relative_to(root)))
    names.update(['AGENTS.md','HANDOFF.md','Makefile','config/public_files.json',
                  'results/coverage.csv','results/category_support.csv','results/rq2_bubble.csv',
                  'results/provenance.json','results/figure_statistics.json',
                  'results/acm_v2_editorial_traceability.json'])
    return names


def check_files(root, records):
    for name, expected in records.items():
        path = root/name
        assert path.is_file(), ('VERSION_FILE_MISSING',name)
        actual = identity(path)
        assert actual == expected, ('UNREGISTERED_VERSION_CHANGE',name,expected,actual)


def load_transition(root=ROOT):
    record = json.loads((root/MANIFEST).read_text())
    assert record['schema']=='QCC-EDITORIAL-EPOCH-1'
    assert record['historical_commit']=='66278d81ad35a82cfa3fa0be22605daba4c21e52'
    assert record['authority']=='RESEARCHER_AUTHORIZED_ACM_V2_RECONCILIATION_2026-11-06'
    assert set(record['current']) == current_paths(root), 'UNREGISTERED_CURRENT_SCOPE_CHANGE'
    check_files(root,record['current'])
    assert set(record['historical_overlays'])==HISTORICAL_OVERLAY_NAMES, 'UNREGISTERED_HISTORICAL_OVERLAY_SCOPE'
    for name, entry in record['historical_overlays'].items():
        # Exact editorial/code versions only; never analytical/scientific data.
        assert name in HISTORICAL_OVERLAY_NAMES, ('ILLEGAL_HISTORICAL_OVERLAY',name)
        assert entry['git_commit']==record['historical_commit']
        assert entry['snapshot']==BASE+'/history/'+name
        check_files(root,{entry['snapshot']:entry['identity']})
        assert record['historical_closure'][name] == entry['identity']
    return record


def check_current(root=ROOT):
    record = load_transition(root)
    from .workspace_integrity import validate_current
    from .pipeline import analyze, csvbytes, rows
    from .results_tables import validate as tables
    from .presentation import validate as presentation
    from .bibliography import validate as bibliography
    from .cross_rq import validate as cross_rq
    from .methodology import validate as methodology
    from .figure_data import bubble_payload, taxonomy_context, tree_records
    from .acm_figure_data import level_payload
    # Imports retain the active root. Relocated checks must run as subprocesses.
    assert root.resolve()==ROOT.resolve()
    validate_current(root)
    for name, h in json.loads((root/'data/provenance/input_hashes.json').read_text()).items():
        assert identity(root/name)['sha256']==h, ('SCIENTIFIC_INPUT_DRIFT',name)
    coverage,categories,bubble = analyze()
    for name, data in [('coverage',coverage),('category_support',categories),('rq2_bubble',bubble)]:
        assert (root/f'results/{name}.csv').read_bytes()==csvbytes(data)
    for check in [tables,presentation,bibliography,cross_rq]: check()
    methodology(root)
    data=bubble_payload()
    assert (data['joint_items'],len(data['cells']))==(383,28)
    pubs=set().union(*(set(json.loads(c['paper_ids_json'])) for c in data['cells']))
    assert len(pubs)==161
    assert len(tree_records())==86 and taxonomy_context()['undecided_pairings']==58
    levels=level_payload()
    assert [r['items'] for r in levels['levels']]==[16,8,6]
    assert (levels['positive_items'],levels['publication_union'])==(30,21)
    return dict(status='PASS_SPECIFIC_CURRENT_EDITORIAL_EPOCH', files=len(record['current']),
                scientific_mutations=0, historical_certification='BLOCKED',
                original_active_tree_historical_validators='FAIL_VERSION_MISMATCH; unchanged, not bypassed')


def historical_workspace(root=ROOT):
    record=load_transition(root)
    target=root/'.cache/editorial_integrity/v1/historical'
    target.mkdir(parents=True,exist_ok=True)
    for name, expected in record['historical_closure'].items():
        if name in MISSING:
            # Exact originals, if recovered, must match; never create substitutes.
            if not (root/name).exists(): continue
        source=root/(record['historical_overlays'][name]['snapshot'] if name in record['historical_overlays'] else name)
        assert identity(source)==expected, ('HISTORICAL_SOURCE_IDENTITY_MISMATCH',name)
        destination=target/name
        destination.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(source,destination)
    # Detect stale/unregistered content in this deliberately bounded fixture.
    actual={str(p.relative_to(target)) for p in target.rglob('*') if p.is_file() and '.cache' not in p.relative_to(target).parts}
    expected=set(record['historical_closure'])-{n for n in MISSING if not (root/n).exists()}
    assert actual==expected, ('HISTORICAL_FIXTURE_SCOPE_DRIFT',sorted(actual^expected))
    return target


def check_historical(root=ROOT):
    target=historical_workspace(root)
    env=dict(os.environ,PYTHONPATH=str(target/'src'),PYTHONDONTWRITEBYTECODE='1',SOURCE_DATE_EPOCH='0',
             MPLCONFIGDIR=str(target/'.cache/matplotlib'),TMPDIR=str(target/'.cache/tmp'))
    (target/'.cache/tmp').mkdir(parents=True,exist_ok=True)
    results=[]
    for command in [['-m','qcc.workspace_integrity'],['-m','qcc.effective_screening','--check'],
                    ['-m','qcc.pipeline','validate'],['-m','qcc.rq2_master_data']]:
        p=subprocess.run([sys.executable,'-B']+command,cwd=target,env=env,capture_output=True,text=True)
        absent=[n for n in MISSING if not (target/n).exists()]
        blocked=command==['-m','qcc.rq2_master_data'] and p.returncode!=0 and absent and 'FileNotFoundError' in p.stderr and any(n in p.stderr for n in absent)
        results.append(dict(command=command,exit=p.returncode,status='PASS' if p.returncode==0 else 'BLOCKED' if blocked else 'FAIL',stdout=p.stdout,stderr=p.stderr))
    return dict(status='FAIL' if any(c['status']=='FAIL' for c in results) else 'BLOCKED' if any(c['status']=='BLOCKED' for c in results) else 'PASS_HISTORICAL_SCOPE',checks=results)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--check',action='store_true',help='Strict current editorial epoch only; no global certification')
    group.add_argument('--historical',action='store_true',help='Unchanged validators in the explicitly versioned historical workspace')
    args=parser.parse_args()
    result=check_current() if args.check else check_historical()
    print(json.dumps(result,indent=2,sort_keys=True))
    if result['status']=='FAIL':sys.exit(1)
    if result['status']=='BLOCKED':sys.exit(2)


if __name__=='__main__':main()
