"""Read-only editorial claim provenance checks; never approve scientific links."""
import csv,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def rows(root,name):
    with (root/name).open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))
def validate(root=ROOT):
    matrix=rows(root,'paper/CROSS_RQ_CLAIM_EVIDENCE_MATRIX.csv')
    items={r['item_id']:r for r in rows(root,'data/items.csv')}
    claims={r['claim_id'] for r in rows(root,'data/claim_links.csv')}
    ids=[r['claim_id'] for r in matrix]
    assert len(ids)==len(set(ids)), 'DUPLICATE_CROSS_RQ_CLAIM'
    text=(root/'paper/sections/06_cross_rq_synthesis.tex').read_text()
    assert set(re.findall(r'% QCC-XRQ-CLAIM: (\S+)',text))==set(ids), 'CROSS_RQ_CLAIM_MARKER_DRIFT'
    for r in matrix:
        typ=r['relationship_type']
        assert typ in {'A','C','D'}, 'APPROVED_ITEM_LINK_AUTHORITY_REQUIRED_FOR_TYPE_B'
        ii=json.loads(r['source_item_ids_json']);pp=json.loads(r['source_publication_ids_json'])
        assert len(ii)==len(set(ii)) and set(ii)<=items.keys(), 'UNKNOWN_OR_DUPLICATE_SOURCE_ITEM'
        assert pp==sorted({items[i]['paper_id'] for i in ii}), 'SOURCE_PUBLICATION_MISMATCH'
        assert json.loads(r['source_locators_json'])=={i:items[i]['evidence_locator'] for i in ii}, 'SOURCE_LOCATOR_DRIFT'
        assert set(json.loads(r['existing_trace_claim_ids_json']))<=claims, 'UNKNOWN_EXISTING_TRACE_CLAIM'
        assert all(r[k] for k in ['scientific_conclusion','qualification_or_limitation','relationship_basis','manuscript_subsection'])
        assert r['scientific_pairing_approval']=='NOT_ASSERTED; ALL_58_PROPOSALS_UNDECIDED'
        if typ=='C':
            # Associations may include several independent publication cases, never cross-publication edges.
            assert all(sum(items[i]['paper_id']==p for i in ii)>=2 for p in pp), 'ASSOCIATION_NEEDS_SAME_PUBLICATION_ITEMS'
    assert {r['related_key_finding'] for r in matrix}=={'KF1','KF2','KF3','KF4','KF5','KF6','KF7'}
    assert len(rows(root,'data/rq5_item_references.csv'))==115
    return {'status':'PASS','editorial_claims':len(matrix),'approved_pairing_claims':0,'f4':'PENDING_RESEARCHER_APPROVAL'}
