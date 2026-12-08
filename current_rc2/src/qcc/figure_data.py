"""Read-only scientific figure inputs; no Matplotlib imports or styling operations.

No classification is created. Existing reference totals and exact identities are
checked before visualization. Presentation scripts consume these payloads only.
"""
import collections,json
from .pipeline import ROOT,rows,csvbytes,analyze
from .manuscript_figures import selection_data
KINDS={'evidence_nature':'descriptor','test_level':'descriptor','checkability_status':'descriptor','candidate_provenance':'provenance','operationalization_pairing_provenance':'provenance'}
# The pre-existing compact view's registered category selection, not new categories.
EXAMPLES={'affected_artifact':'SYN-RQ1-C0014','evidence_nature':'SYN-RQ1-C0003','manifestation':'SYN-RQ1-C0022','origin':'SYN-RQ1-C0010','phenomenon_family':'SYN-RQ1-C0026','technique_family':'SYN-RQ2-C0003','analysis_mode':'SYN-RQ2-C0011','test_level':'SYN-RQ2-C0021','representation_family':'SYN-RQ3-C0002','representation_role':'SYN-RQ3-C0012','constraint_content_domain':'SYN-RQ4-C0011','constraint_form_role':'SYN-RQ4-C0001','checkability_status':'SYN-RQ4-C0018','candidate_provenance':'SYN-RQ5-C0001','operationalization_requirements':'SYN-RQ5-C0006','operationalization_pairing_provenance':'SYN-RQ5-C0008'}
SELECTION_INPUTS=['docs/methodology/records/search_runs.csv','docs/methodology/records/title_abstract.csv','docs/methodology/records/fulltext.csv','docs/methodology/records/selection_inventory_bridge.csv','docs/methodology/records/historical_accounting.json','data/publications.csv','data/items.csv','docs/methodology/SHA256_MANIFEST.json']
TAXONOMY_INPUTS=['taxonomies/categories.csv','data/scopes.csv','results/provenance.json']
BUBBLE_INPUTS=['results/rq2_bubble.csv','data/items.csv','data/scopes.csv','data/memberships.csv','taxonomies/categories.csv','data/publications.csv','data/authorities.csv','data/rq5_item_references.csv','data/claim_links.csv','data/provenance/reference_totals.json','data/provenance/reference_categories.csv','data/provenance/reference_rq2_bubble.csv']

def selection_payload():
    d=selection_data()
    h=json.loads((ROOT/'docs/methodology/records/historical_accounting.json').read_text())
    d.update(primary_records=h['primary_records'], primary_duplicates=h['primary_duplicate_occurrences'],
        s4_unique=h['s4_unique'],s4_duplicates=h['s4_cross_database_duplicates'],
        s4_overlap=h['s4_primary_overlap'],s4_additions=h['s4_additions'],pilot=h['ft_pilot']['n'])
    d['assessed']=len(rows('docs/methodology/records/fulltext.csv'))-d['ft'].get('NO_DECISION',0)
    d['main_assessed']=d['assessed']-d['pilot']
    assert (d['retrieved_occurrences'],d['candidates'],d['selected'],d['inventory'],d['item_publications'])==(549,343,243,242,240)
    return d

def tree_records(compact=False,rq_filter=None):
    categories=rows('taxonomies/categories.csv');out=[]
    for rq in sorted({c['rq'] for c in categories}):
        if rq_filter and rq!=rq_filter:continue
        for axis in sorted({c['axis'] for c in categories if c['rq']==rq}):
            cc=sorted((c for c in categories if c['rq']==rq and c['axis']==axis),key=lambda c:c['category_id'])
            shown=[next(c for c in cc if c['category_id']==EXAMPLES[axis])] if compact else cc
            out.extend(dict(**c,display_kind=KINDS.get(axis,'taxonomy'),registered_axis_categories=len(cc)) for c in shown)
    return out

def taxonomy_context():
    scopes=rows('data/scopes.csv')
    incomplete=collections.Counter(s['rq'] for s in scopes if s['scientific_state']=='INCOMPLETE')
    proposals=collections.Counter(s['axis'] for s in scopes if s['scientific_state']=='CONTEXT_PROPOSAL_UNAPPLIED')
    pending=json.loads((ROOT/'results/provenance.json').read_text())['pending_pairing_links']
    assert len(tree_records())==86 and len(tree_records(True))==16
    return dict(incomplete=dict(incomplete),observability_proposals=proposals['model_observability'],
        pairing_proposals=proposals['operationalization_pairing_provenance'],undecided_pairings=pending)

def bubble_payload():
    # Reconcile the supplied same-item cells with approved keys, memberships, and references.
    expected=analyze()[2]
    assert (ROOT/'results/rq2_bubble.csv').read_bytes()==csvbytes(expected),'BUBBLE_INPUT_DOES_NOT_MATCH_APPROVED_KEYS'
    bb=rows('results/rq2_bubble.csv')
    total=sum(i['rq']=='RQ2' for i in rows('data/items.csv'))
    joint=sum(int(r['source_items']) for r in bb)
    for r in bb:
        assert int(r['distinct_publications'])==len(set(json.loads(r['paper_ids_json'])))
        assert int(r['source_items'])==len(set(json.loads(r['item_ids_json'])))
    assert (joint,len(bb),total-joint)==(383,28,68)
    return dict(cells=bb,joint_items=joint,observed_cells=len(bb),total_items=total,excluded_items=total-joint)
