"""Shared deterministic exports and CLI styling, with no scientific aggregation."""
import argparse, copy, hashlib, json, os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]

def arguments(description, views=None):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('--output-dir', type=Path, default=ROOT/'paper/figures')
    parser.add_argument('--width', type=float, help='Canvas width in inches')
    parser.add_argument('--height', type=float, help='Canvas height in inches; overrides automatic tree height')
    parser.add_argument('--font-family', help='Matplotlib font family; default DejaVu Sans')
    parser.add_argument('--font-scale', type=float, default=1., help='Multiply all configured font sizes')
    parser.add_argument('--dpi', type=int, help='Raster resolution; PDF/SVG remain vector graphics')
    parser.add_argument('--formats', nargs='+', choices=['pdf','svg','png'], help='Output formats; default PDF SVG PNG')
    parser.add_argument('--fixed-canvas', action='store_true', help='Disable tight cropping to preserve exact canvas dimensions')
    if views: parser.add_argument('--view', choices=views, default='all')
    return parser.parse_args()

def parameters(defaults, args):
    style = copy.deepcopy(defaults)
    style['formats'] = args.formats or style.get('formats', ['pdf','svg','png'])
    for key in ['width','height','font_family','dpi']:
        value = getattr(args, key)
        if value is not None: style[key] = value
    assert style['width'] > 0 and (style['height'] is None or style['height'] > 0)
    assert style['dpi'] > 0 and args.font_scale > 0
    style['font_sizes'] = {key: value*args.font_scale for key,value in style['font_sizes'].items()}
    style['bbox_inches'] = None if args.fixed_canvas else 'tight'
    return style

def plotting(style):
    os.environ.setdefault('MPLCONFIGDIR', str(ROOT/'.cache/matplotlib'))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcdefaults()
    plt.rcParams.update({'font.family':style['font_family'], 'font.size':style['font_sizes']['base'],
        'svg.fonttype':'none', 'svg.hashsalt':'qcc-editable-figures-v1', 'pdf.fonttype':42,
        'axes.unicode_minus':False})
    return plt, matplotlib

def export(fig, name, output_dir, style, input_names, generator, extra=None):
    """Export all three formats and a local-path-free, independently useful manifest."""
    output_dir.mkdir(parents=True,exist_ok=True)
    hashes = {}
    metadata_by_format = dict(pdf={'CreationDate':None,'ModDate':None,'Creator':'QCC Python scientific figures'},
        svg={'Date':None,'Creator':'QCC Python scientific figures'},
        png={'Software':'QCC Python scientific figures'})
    for ext in style['formats']:
        metadata = metadata_by_format[ext]
        path = output_dir/(name+'.'+ext)
        fig.savefig(path, metadata=metadata, dpi=style['dpi'], bbox_inches=style['bbox_inches'], pad_inches=style['padding'])
        hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
    import matplotlib
    scripts = [generator,'src/qcc/figure_data.py','src/qcc/figure_utils.py','src/qcc/pipeline.py','src/qcc/manuscript_figures.py','src/qcc/methodology.py']
    manifest = dict(generator=generator,code_sha256={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in scripts},
        inputs={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in input_names},
        visualization_parameters=style,canvas_inches=list(fig.get_size_inches()),output_sha256=hashes,
        matplotlib_version=matplotlib.__version__,scientific_decisions_changed=0,
        F4='PENDING_RESEARCHER_APPROVAL', **(extra or {}))
    (output_dir/(name+'.provenance.json')).write_text(json.dumps(manifest,sort_keys=True,indent=2)+'\n')
    return hashes
