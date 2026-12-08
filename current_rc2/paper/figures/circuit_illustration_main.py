#!/usr/bin/env python3
"""Compact main-paper view of the original supplementary circuit illustration.

Run: .venv/bin/python -B paper/figures/circuit_illustration_main.py --output-dir DIR
Dependencies: Python, Qiskit, NumPy, Matplotlib (same as the original generator).
Only visual parameters differ. No new circuit, calculation, or empirical data.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path

from circuit_illustration import STYLE, render

COMPACT_STYLE=copy.deepcopy(STYLE)
COMPACT_STYLE.update(
    width=6.3, height=1.95, font_size=10, label_size=11,
    probability_size=9, summary_size=11, show_state_details=False,
    margins=dict(left=0.04, right=0.99, bottom=0.32, top=0.88, wspace=0.18),
    ordering_label=r'Input: $|00\rangle$; state order: $|q_1q_0\rangle$.',
    ordering_position=[0.5,0.015],
    summary_label=r'$P_A=P_C,\qquad F(A,C)=0$',
    summary_position=[0.5,0.16],
)

def render_compact(output_dir):
    report=render(output_dir,style=COMPACT_STYLE,stem='circuit_illustration_main')
    report['compact_wrapper_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report['source_generator']='circuit_illustration.py'
    (Path(output_dir)/'circuit_illustration_main.provenance.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    return report

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output-dir',type=Path,default=Path(__file__).resolve().parent)
    print(json.dumps(render_compact(ap.parse_args().output_dir),sort_keys=True))
