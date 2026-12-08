"""Independent descriptive level marginals from existing approved exact keys.

No family-level join, classification, eligibility decision or approval.
"""
import hashlib,json
from .pipeline import ROOT,rows,analyze

LEVEL_INPUTS=['data/items.csv','data/scopes.csv','data/memberships.csv','taxonomies/categories.csv',
              'data/provenance/input_hashes.json','data/provenance/reference_totals.json']


def level_payload():
    for name,digest in json.loads((ROOT/'data/provenance/input_hashes.json').read_text()).items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,('SCIENTIFIC_INPUT_DRIFT_STOP',name)
    analyze()
    items={r['item_id']:r for r in rows('data/items.csv') if r['rq']=='RQ2'}
    members=[r for r in rows('data/memberships.csv') if r['rq']=='RQ2']
    scopes=[r for r in rows('data/scopes.csv') if r['rq']=='RQ2' and r['axis']=='test_level']
    categories={r['category_id']:r for r in rows('taxonomies/categories.csv')}
    levels=[]
    for cid,label in [('SYN-RQ2-C0021','Unit'),('SYN-RQ2-C0022','Integration'),('SYN-RQ2-C0023','System')]:
        support=[r for r in members if r['category_id']==cid and r['axis']=='test_level']
        ids=sorted({r['item_id'] for r in support});papers=sorted({items[i]['paper_id'] for i in ids})
        assert all(r['category_version']==categories[cid]['category_version'] for r in support)
        levels.append(dict(label=label,category_id=cid,category_version=categories[cid]['category_version'],
                           item_ids=ids,paper_ids=papers,items=len(ids),publications=len(papers)))
    positive=set().union(*(set(r['item_ids']) for r in levels))
    papers=set().union(*(set(r['paper_ids']) for r in levels))
    family={r['item_id'] for r in members if r['axis']=='technique_family'}
    assert not family & positive,'NO_APPROVED_SAME_ITEM_FAMILY_LEVEL_PAIR'
    assert (len(items),len(scopes),len(positive),len(papers))==(451,451,30,21)
    assert [r['items'] for r in levels]==[16,8,6]
    assert sum(r['scientific_state']=='APPROVED_SCOPED_NONPOSITIVE' for r in scopes)==421
    return dict(levels=levels,positive_items=30,publication_union=21,full_items=451,full_publications=182,
                scoped_nonpositive=421,family_level='NOT_MAPPED; no impossibility inferred')
