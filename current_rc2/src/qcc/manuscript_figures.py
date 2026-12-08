"""F1/F2: deterministic views of existing, verified records; no classification writes."""
import collections
import hashlib
import json
import textwrap
from .pipeline import ROOT, rows, write, jsonbytes, csvbytes

def selection_data():
    from .methodology import validate
    validate(ROOT)
    runs=rows('docs/methodology/records/search_runs.csv')
    ta=rows('docs/methodology/records/title_abstract.csv')
    ft=rows('docs/methodology/records/fulltext.csv')
    bridge=rows('docs/methodology/records/selection_inventory_bridge.csv')
    primary=sum(int(r['raw_occurrences']) for r in runs if r['search']!='S4')
    supplementary=sum(int(r['raw_occurrences']) for r in runs if r['search']=='S4')
    selected={r['paper_id'] for r in ft if r['ft_decision']=='INCLUDE'}
    inventory={r['paper_id'] for r in rows('data/publications.csv')}
    item_pubs={r['paper_id'] for r in rows('data/items.csv')}
    assert selected=={r['paper_id'] for r in bridge}
    assert selected-inventory=={'LC0193'} and inventory-item_pubs=={'LC0234','LC0299'}
    return dict(primary_occurrences=primary,s4_occurrences=supplementary,
        retrieved_occurrences=primary+supplementary,duplicate_occurrences=primary+supplementary-len(ta),
        candidates=len(ta),ta=dict(collections.Counter(r['final_ta_decision'] for r in ta)),
        fulltext_input=len(ft),ft=dict(collections.Counter(r['ft_decision'] or 'NO_DECISION' for r in ft)),
        retrieval=dict(collections.Counter(r['full_text_status'] for r in ft)),
        selected=len(selected),inventory=len(inventory),item_publications=len(item_pubs),
        held_ids=sorted(selected-inventory),no_item_ids=sorted(inventory-item_pubs))


def figures():
    """Compatibility entry point; presentation_figures coordinates standalone scripts."""
    from .presentation_figures import figures as render
    render()
