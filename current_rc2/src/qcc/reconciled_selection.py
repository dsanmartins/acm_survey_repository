"""Public curated Figure 1 inputs, separate from historical workspace validation.

Reconciles the recorded aggregate with the 343-record public projection. This
does not certify private historical preimages or rejudge source publications.
"""
import collections
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUT_ROOT = ROOT/'reproducibility' if (ROOT/'reproducibility/data/selection').exists() else ROOT
PREFIX = 'reproducibility/' if INPUT_ROOT != ROOT else ''
STATISTICS = PREFIX+'results/selection_statistics.json'
SELECTION_INPUTS = [PREFIX+p for p in ['results/selection_statistics.json',
    'data/selection/candidates_343.csv', 'data/selection/search_runs_8.csv',
    'data/selected_publications.csv', 'data/items.csv',
    'data/selection/primary_duplicate_occurrences_188.csv',
    'data/selection/supplementary_s4_occurrences_41.csv']]


def read(name):
    with (INPUT_ROOT/name).open(newline='', encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream))


def selection_payload():
    stats = json.loads((ROOT/STATISTICS).read_text())
    candidates = read('data/selection/candidates_343.csv')
    pubs = read('data/selected_publications.csv')
    ft = [r for r in candidates if r['full_text_input'] == 'YES']
    assert len(candidates) == len({r['paper_id'] for r in candidates}) == stats['candidates'] == 343
    assert collections.Counter(r['effective_title_abstract_decision'] for r in candidates) == stats['ta']
    normalize = lambda r: 'NO_DECISION' if r == 'NO_DECISION' or r == '' else r
    assert collections.Counter(normalize(r['effective_full_text_decision']) for r in ft) == {k:v for k,v in stats['ft'].items() if v}
    assert collections.Counter(normalize(r['historical_full_text_decision']) for r in ft) == stats['historical_ft']
    assert collections.Counter(r['full_text_access_status'] for r in ft) == stats['retrieval']
    selected = {r['paper_id'] for r in pubs}
    analytical = {r['paper_id'] for r in pubs if r['analytical_publication'] == 'YES'}
    item_pubs = {r['paper_id'] for r in read('data/items.csv')}
    assert (len(selected), len(analytical), len(item_pubs), len(ft)) == (243, 242, 240, 256)
    assert sorted(selected-analytical) == stats['held_ids'] == ['LC0193']
    assert sorted(analytical-item_pubs) == stats['no_item_ids'] == ['LC0234', 'LC0299']
    assert {r['paper_id'] for r in ft if r['effective_full_text_decision'] == 'INCLUDE'} == selected
    changed = [r for r in ft if normalize(r['historical_full_text_decision']) != normalize(r['effective_full_text_decision'])]
    assert len(changed) == 1 and changed[0]['paper_id'] == 'LC0297' and changed[0]['effective_ft_exclusion_code'] == 'E8'
    runs = read('data/selection/search_runs_8.csv')
    assert sum(int(r['raw_occurrences']) for r in runs) == stats['retrieved_occurrences'] == 549
    assert sum(int(r['raw_occurrences']) for r in runs if r['search'] != 'S4') == stats['primary_occurrences'] == 508
    assert len(read('data/selection/primary_duplicate_occurrences_188.csv')) == stats['primary_duplicates'] == 188
    assert len(read('data/selection/supplementary_s4_occurrences_41.csv')) == stats['s4_occurrences'] == 41
    assert stats['main_ft'] == {'INCLUDE':234, 'EXCLUDE':7, 'UNCERTAIN':0} and stats['pilot'] == 12
    return stats
