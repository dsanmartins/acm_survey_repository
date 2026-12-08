"""Render only the editable, source-scoped Figure 8 comparison.

No scientific data processing, inference, experiment or RQ join is performed.
Content/locators are separate JSON inputs; rendering needs no source PDFs/network.
Run with --output-dir to reproduce in isolation. Prior generator stays untouched.
"""
from pathlib import Path
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os

os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).resolve().parents[2] / 'work/phase8d_mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

STYLE = {
    'width_in': 5.83, 'font_family': 'DejaVu Sans', 'body_pt': 8.0,
    'panel_title_pt': 8.2, 'header_pt': 8.0, 'footer_pt': 8.0,
    'leading_pt': 9.4, 'cell_padding_pt': 2.5, 'panel_title_height_pt': 14.0,
    'header_height_pt': 22.0, 'panel_gap_pt': 3.0, 'footer_height_pt': 13.0,
    'column_fractions': [0.15, 0.29, 0.285, 0.275],
    'ink': '#203646', 'muted': '#536570', 'rule': '#C6D0D6',
    'source_fill': '#F1F6F8', 'interpretation_fill': '#F1F6F1',
    'white': '#FFFFFF', 'line_width_pt': 0.5, 'dpi': 300,
}
EPOCH = datetime(2026, 11, 30, tzinfo=timezone.utc)
HASH = lambda b: hashlib.sha256(b).hexdigest()


def render(content, output, style):
    plt.rcParams.update({'font.family': style['font_family'], 'pdf.fonttype': 42,
                         'ps.fonttype': 42, 'svg.fonttype': 'none',
                         'svg.hashsalt': 'assessment-evidence-profiles-v1'})
    row_heights = [[max(cell.count('\n') + 1 for cell in row) * style['leading_pt']
                    + 2 * style['cell_padding_pt'] for row in panel['rows']]
                   for panel in content['panels']]
    width = style['width_in'] * 72
    height = (style['header_height_pt'] + style['footer_height_pt']
              + len(content['panels']) * style['panel_title_height_pt']
              + sum(map(sum, row_heights))
              + (len(content['panels']) - 1) * style['panel_gap_pt'])
    fig, ax = plt.subplots(figsize=(style['width_in'], height / 72))
    fig.subplots_adjust(0, 0, 1, 1)
    fig.patch.set_facecolor(style['white'])
    ax.set(xlim=(0, width), ylim=(0, height)); ax.set_axis_off()
    bounds = []
    widths = [width * f for f in style['column_fractions']]
    xs = [sum(widths[:i]) for i in range(4)]

    def text_in_cell(x, y, w, h, text, size, weight='normal', color=None, left=True):
        pad = style['cell_padding_pt']
        artist = ax.text(x + pad if left else x + w / 2, y + h / 2, text,
                         va='center', ha='left' if left else 'center',
                         fontsize=size, fontweight=weight, color=color or style['ink'],
                         linespacing=style['leading_pt'] / size)
        bounds.append((artist, (x + 1, y + 1, x + w - 1, y + h - 1)))

    y = height - style['header_height_pt']
    for i, (x, w, label) in enumerate(zip(xs, widths, content['columns'])):
        ax.add_patch(Rectangle((x, y), w, style['header_height_pt'],
                     fc=style['source_fill'] if i < 2 else style['interpretation_fill'], ec='none'))
        text_in_cell(x, y, w, style['header_height_pt'], label, style['header_pt'], 'bold')

    for panel, heights in zip(content['panels'], row_heights):
        y -= style['panel_title_height_pt']
        ax.add_patch(Rectangle((0, y), width, style['panel_title_height_pt'],
                              fc=panel['accent'], ec='none'))
        text_in_cell(0, y, width, style['panel_title_height_pt'], panel['title'],
                     style['panel_title_pt'], 'bold', style['white'])
        for row, rh in zip(panel['rows'], heights):
            y -= rh
            for i, (x, w, cell) in enumerate(zip(xs, widths, row)):
                ax.add_patch(Rectangle((x, y), w, rh,
                         fc=style['source_fill'] if i < 2 else style['interpretation_fill'],
                         ec=style['rule'], lw=style['line_width_pt']))
                text_in_cell(x, y, w, rh, cell, style['body_pt'], 'bold' if i == 0 else 'normal')
        y -= style['panel_gap_pt']
    text_in_cell(0, 0, width, style['footer_height_pt'], content['footer'], style['footer_pt'])

    # Reject overflow; do not shrink text silently to force a successful render.
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    failures = []
    boxes = []
    for artist, rect in bounds:
        bb = artist.get_window_extent(renderer).transformed(ax.transData.inverted())
        boxes.append(bb)
        if bb.x0 < rect[0] or bb.y0 < rect[1] or bb.x1 > rect[2] or bb.y1 > rect[3]:
            failures.append({'text': artist.get_text(), 'box': list(bb.extents), 'cell': rect})
    for i, a in enumerate(boxes):
        for j, b in enumerate(boxes[:i]):
            if a.overlaps(b):
                failures.append({'overlapping_text_indices': [j, i]})
    if failures:
        raise ValueError(json.dumps(failures, indent=2))

    output.mkdir(parents=True, exist_ok=True)
    stem = output / 'assessment_evidence_profiles'
    fig.savefig(stem.with_suffix('.pdf'), metadata={
        'Title': 'Evidence and the scope of assessment conclusions',
        'Creator': 'Editable source-scoped assessment figure',
        'CreationDate': EPOCH, 'ModDate': EPOCH})
    fig.savefig(stem.with_suffix('.svg'), metadata={'Date': EPOCH.isoformat(),
                 'Title': 'Evidence and the scope of assessment conclusions'})
    fig.savefig(stem.with_suffix('.png'), dpi=style['dpi'],
                 metadata={'Software': 'Source-scoped assessment figure'})
    plt.close(fig)
    return {'width_in': style['width_in'], 'height_in': height / 72,
            'text_boxes_checked': len(bounds), 'overflow_or_overlap': [],
            'minimum_font_pt': min(style[k] for k in ['body_pt', 'panel_title_pt', 'header_pt', 'footer_pt']),
            'output_sha256': {p.name: HASH(p.read_bytes()) for p in
                              [stem.with_suffix(s) for s in ['.pdf', '.svg', '.png']]}}


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=here.parent / 'figures')
    parser.add_argument('--content', type=Path, default=here / 'assessment_evidence_profiles.json')
    args = parser.parse_args()
    content = json.loads(args.content.read_text())
    checks = render(content, args.output_dir, STYLE)
    font = Path(font_manager.findfont(STYLE['font_family'], fallback_to_default=False))
    provenance = {'role': content['status'], 'input_content_sha256': HASH(args.content.read_bytes()),
                  'generator_sha256': HASH(Path(__file__).read_bytes()), 'parameters': STYLE,
                  'source_identities_and_locators': content['sources'],
                  'matplotlib_version': matplotlib.__version__, 'font_sha256': HASH(font.read_bytes()),
                  'checks': checks, 'new_experiments': False, 'new_RQ_links': False,
                  'pending_pairings_approved': False}
    (args.output_dir / 'assessment_evidence_profiles.provenance.json').write_text(
        json.dumps(provenance, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps(checks, indent=2))


if __name__ == '__main__':
    main()
