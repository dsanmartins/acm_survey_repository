"""Finite, registered editorial transformations of unchanged scientific generators.

The original generators and their validators remain historical controls. Each
recipe requires an exact generated input identity before applying text edits.
Numerical RQ table bodies must stay identical to the original calculation.
"""
import argparse
import hashlib
import json
from .pipeline import ROOT


def calculate():
    from .results_tables import calculate as results
    from .presentation import calculate as presentation
    original = {**results(), **presentation()}
    recipes = json.loads((ROOT/'paper/editorial/final_views.json').read_text())['views']
    outputs = {}
    for name, recipe in recipes.items():
        text = original[name]
        assert hashlib.sha256(text.encode()).hexdigest() == recipe['generated_sha256'], ('EDITORIAL_SOURCE_DRIFT', name)
        revised = text
        for edit in reversed(recipe['edits']):
            assert revised[edit['start']:edit['end']] == edit['before']
            revised = revised[:edit['start']] + edit['after'] + revised[edit['end']:]
        assert hashlib.sha256(revised.encode()).hexdigest() == recipe['editorial_sha256']
        if name.startswith('paper/tables/rq'):
            marker = r'\par\smallskip'
            assert revised.split(marker)[0] == text.split(marker)[0], ('NUMERICAL_BODY_CHANGED', name)
        outputs[name] = revised
    return outputs


def check():
    outputs = calculate()
    for name, text in outputs.items():
        assert (ROOT/name).read_text() == text, ('FINAL_VIEW_DRIFT', name)
    return {'status': 'PASS', 'editorial_views': len(outputs), 'scientific_calculation_changes': 0}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate registered editorial views only')
    args = parser.parse_args()
    if args.write:
        for name, text in calculate().items():
            (ROOT/name).write_text(text)
    print(json.dumps(check(), sort_keys=True))
