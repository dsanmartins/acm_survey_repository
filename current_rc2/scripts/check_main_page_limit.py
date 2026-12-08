#!/usr/bin/env python3
"""Permanent QCC editorial gate: at most 35 main-paper pages, references included."""
from pathlib import Path
import argparse
import json
import re
import subprocess

MAX_MAIN_PAGES = 35

def inspect_pdf(pdf):
    report = dict(status='FAIL', pdf=str(pdf), maximum_pages=MAX_MAIN_PAGES,
                  references_included=True)
    try:
        result = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True, check=True)
        match = re.search(r'^Pages:\s+(\d+)\s*$', result.stdout, re.M)
        if not match:
            raise ValueError('pdfinfo did not report a page count')
        pages = int(match[1])
        report['pages'] = pages
        if 1 <= pages <= MAX_MAIN_PAGES:
            report['status'] = 'PASS'
        else:
            report['error'] = f'Main manuscript has {pages} pages; mandatory maximum is 35, including references'
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        report['error'] = str(exc)
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--record', type=Path)
    args = parser.parse_args()
    report = inspect_pdf(args.pdf)
    rendered = json.dumps(report, indent=2) + '\n'
    if args.record:
        args.record.write_text(rendered)
    print(rendered, end='')
    return 0 if report['status'] == 'PASS' else 4

if __name__ == '__main__':
    raise SystemExit(main())
