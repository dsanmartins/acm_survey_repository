"""Create the reader-facing study-selection figure by editing only textual labels.

The original, scientifically validated vector layout stays byte-for-byte intact in
figures/study_selection.pdf. This script uses that PDF as the design source and
removes operational IDs and wording, while retaining all stage counts and arrows.

Run: python figure_sources/study_selection_clean.py
Requires PyMuPDF; exports vector PDF, editable SVG, PNG, and provenance JSON.
The validated selection flow is preserved; the subsequent analytical-coverage
block is removed reproducibly below the selected-publication endpoint.
Optional: --output-dir DIRECTORY. Requires an ordinary PyMuPDF installation.
"""
from pathlib import Path
import pymupdf as fitz
import hashlib
import json
import argparse
import re
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'figures' / 'study_selection.pdf'
DEST = ROOT / 'figures' / 'study_selection_clean.pdf'
FONT = str(ROOT / 'figure_sources' / 'fonts' / 'DejaVuSans.ttf')
BOLD_FONT = str(ROOT / 'figure_sources' / 'fonts' / 'DejaVuSans-Bold.ttf')

# Each replacement is anchored by its exact old text in the preserved vector diagram.
# Coordinates are in original PDF points; only the text line is redacted.
REPL = [
    ('Primary searches S1–S3', 'Primary database searches'),
    ('Selected publication records: 243', '243 selected publications'),
    ('Supplementary search S4', 'Supplementary search'),
    ('15 within-S4 duplicates', '15 duplicate entries'),
    ('508 retrieved occurrences', '508 database entries'),
    ('188 duplicate occurrences', '188 duplicate entries'),
    ('41 retrieved occurrences', '41 database entries'),
    ('549 occurrences; 206 duplicates/overlaps removed',
     '549 database entries; 206 duplicates/overlaps removed'),
    ('After reconciliation: 255 included;', '256 proceeded to full-text review;'),
    ('1 uncertain advances', '87 excluded at title/abstract screening'),
    ('12 pilot + 241 main-assessment records', '253 records with assessable full texts'),
    ('Includes LC0297: E8', 'Full-text criteria applied'),
    ('LC0193: source-provenance hold; outside analytical inventory.',
     'One selected publication lacks an analytical record.'),
    ('LC0234 and LC0299: inventoried without normalized RQ items.',
     'Two analytical publications lack normalized RQ items.'),
    ('Not additional eligibility exclusions.',
     'These are not additional eligibility exclusions.'),
]

# Matched background color of the original light-blue and light-ochre boxes.
BLUE = (241/255, 247/255, 250/255)
OCHRE = (251/255, 246/255, 235/255)
INK = (35/255, 52/255, 66/255)


BOTTOM_MARGIN_PT = 6.48
STROKE_CLEARANCE_PT = 20.0

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=ROOT/'figures')
    args=parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    dest=args.output_dir.resolve()/'study_selection_clean.pdf'
    doc = fitz.open(SOURCE)
    p = doc[0]
    heading=p.search_for('Selected publication records: 243')
    if len(heading)!=1:raise RuntimeError('Selected-publication endpoint not uniquely identified')
    containers=[fitz.Rect(d['rect']) for d in p.get_drawings()
                if d.get('fill') is not None and all(abs(a-b)<0.001 for a,b in zip(d['fill'],BLUE))
                and fitz.Rect(d['rect']).contains(heading[0].tl) and d['rect'].height>25 and d['rect'].width>150]
    if len(containers)!=1:raise RuntimeError('Expected one preserved selected-publication container')
    selected_box=containers[0]
    spans = {}
    for block in p.get_text('dict')['blocks']:
        for line in block.get('lines', []):
            for sp in line['spans']:
                spans[sp['text']] = sp
    substitutions = []
    for old, new in REPL:
        matches = p.search_for(old)
        if len(matches) != 1:
            raise RuntimeError(f'Expected one instance of {old!r}; found {len(matches)}')
        box = matches[0]
        # Obtain exact line's baseline; anchor the new writing to its former position.
        same = spans.get(old)
        if same is None:
            raise RuntimeError(f'Missing underlying text span for {old!r}')
        origin = same['origin']
        size = same['size']
        # Redact in the interior of the container, so no border or connector is touched.
        area = fitz.Rect(box.x0 - 0.4, box.y0 + 2.0, box.x1 + 0.4, box.y1 - 2.0)
        is_ochre = 'Includes LC0297' in old
        p.add_redact_annot(area, fill=OCHRE if is_ochre else BLUE, cross_out=False)
        substitutions.append((old, new, origin, size, same['color']))
    # Preserve line-art and all other graphics from the approved original diagram.
    p.apply_redactions(images=0, graphics=0, text=0)
    # Replacements are embedded DejaVu text, making the resulting PDF searchable.
    p.insert_font(fontname='DejaVuClean', fontfile=FONT)
    p.insert_font(fontname='DejaVuCleanBold', fontfile=BOLD_FONT)
    regular_metrics = fitz.Font(fontfile=FONT)
    bold_metrics = fitz.Font(fontfile=BOLD_FONT)
    for old, new, origin, size, original_color in substitutions:
        title = old in ('Primary searches S1–S3', 'Supplementary search S4', 'Selected publication records: 243')
        font_metrics = bold_metrics if title else regular_metrics
        new_font = 'DejaVuCleanBold' if title else 'DejaVuClean'
        color = ((original_color >> 16 & 255) / 255, (original_color >> 8 & 255) / 255, (original_color & 255) / 255)
        # Optimize width to stay within the same box; cap small body text at 10.4pt.
        max_x = 595 if old == 'Includes LC0297: E8' else (481 if old.startswith(('LC0193','LC0234','Not additional')) else 610)
        if old.startswith(('After reconciliation', '1 uncertain')): max_x = 430
        if old.startswith(('12 pilot', '549 occurrences')): max_x = 430
        # Font size <= source; preserve the original visual hierarchy.
        fs = size
        while font_metrics.text_length(new, fontsize=fs) > (max_x - origin[0]) and fs > 8.3:
            fs -= 0.1
        p.insert_text(fitz.Point(*origin), new, fontsize=fs, fontname=new_font, color=color, overlay=True)
    # Remove only graphics/text below the final selected-publication node.
    # The lower connector is removed in its entirety when it touches this region;
    # the selected node and every preceding node/connector remain untouched.
    # Clearance accommodates stroke/miter bounds while the intersecting lower
    # connector is removed as one vector path, including its initial segment.
    before_numbers=Counter(re.findall(r'\d+',p.get_text()))
    region=fitz.Rect(0,selected_box.y1+STROKE_CLEARANCE_PT,p.rect.width,p.rect.height)
    p.add_redact_annot(region,fill=(1,1,1),cross_out=False)
    p.apply_redactions(images=0,graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,text=fitz.PDF_REDACT_TEXT_REMOVE)
    kept=[d for d in p.get_drawings() if d.get('color') is not None and d.get('fill') is not None
          and d['rect'].contains(heading[0].tl) and d['rect'].height>25 and d['rect'].width>150]
    if len(kept)!=1 or fitz.Rect(kept[0]['rect'])!=selected_box:
        raise AssertionError(('The final selection-node border must remain intact', list(selected_box), [list(d['rect']) for d in kept]))
    p.set_cropbox(fitz.Rect(0,0,p.rect.width,selected_box.y1+BOTTOM_MARGIN_PT))
    after_numbers=Counter(re.findall(r'\d+',p.get_text()))
    if before_numbers-after_numbers!=Counter({'242':1,'240':1}) or after_numbers-before_numbers:
        raise AssertionError('Unexpected numeric change outside analytical-coverage block')
    if '243 selected publications' not in p.get_text():raise AssertionError('Missing approved selection endpoint')
    if hasattr(doc, "subset_fonts"):
        doc.subset_fonts()
    doc.save(dest, garbage=4, deflate=True, clean=True, no_new_id=True)
    doc.close()
    rendered = fitz.open(dest)
    page = rendered[0]
    dest.with_suffix('.svg').write_text(page.get_svg_image(text_as_path=False))
    page.get_pixmap(dpi=300, alpha=False).save(dest.with_suffix('.png'))
    check = page.get_text()
    rendered.close()
    def digest(path):
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    provenance = {
        'scope': 'Selection-only derivative; analytical coverage removed, selection decisions unchanged',
        'source': {'path': str(SOURCE.relative_to(ROOT)), 'sha256': digest(SOURCE)},
        'generator': {'path': str(Path(__file__).resolve().relative_to(ROOT)),
                      'sha256': digest(__file__), 'pymupdf': fitz.VersionBind},
        'parameters': {'replacements': REPL, 'selected_node_rect':list(selected_box),
                       'removed_region':list(region), 'bottom_margin_pt':BOTTOM_MARGIN_PT,
                       'stroke_clearance_pt':STROKE_CLEARANCE_PT,
                       'removed_content':'Subsequent analytical coverage and its connector only', 'png_dpi': 300,
                       'svg_text_as_path': False, 'preserve_graphics': True,
                       'fonts': {Path(f).name: digest(f) for f in (FONT, BOLD_FONT)}},
        'outputs': {dest.with_suffix(ext).name: digest(dest.with_suffix(ext))
                    for ext in ('.pdf', '.svg', '.png')}
    }
    dest.with_suffix('.provenance.json').write_text(json.dumps(provenance, indent=2) + '\n')
    if any(x in check for x in ('LC0193','LC0234','LC0299','LC0297', 'S1–S3','S4')):
        raise AssertionError('Operational identifiers unexpectedly present in clean selection diagram')
    if any(x in check.lower() for x in ['analytical','normalized','subsequent','lc0193']):
        raise AssertionError('Coverage block unexpectedly retained')
    print('Wrote', dest)

if __name__ == '__main__':
    main()
