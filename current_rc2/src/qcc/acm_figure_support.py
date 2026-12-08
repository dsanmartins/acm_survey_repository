"""Deterministic local TrueType drawing copies of installed Libertine CFF fonts.

The local CFF-to-TrueType drawing copy avoids PDF font-program mismatch warnings. Convert outlines in workspace cache, preserving the installed source;
this avoids Type 3 output and requires neither downloads nor font installation.
"""
from pathlib import Path
import hashlib
import subprocess
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen

ROOT=Path(__file__).resolve().parents[2]
FAMILY='QCC Libertine'
MAX_ERROR_FONT_UNITS=1.0


def drawing_fonts():
    records=[]
    for source_name,style in [('LinLibertine_R.otf','Regular'),('LinLibertine_RB.otf','Bold')]:
        source=Path(subprocess.check_output(['kpsewhich',source_name],text=True).strip())
        source_sha=hashlib.sha256(source.read_bytes()).hexdigest()
        target=ROOT/'.cache/qcc_figures/fonts'/f'{source_sha[:16]}-{style}-q1.ttf'
        if not target.exists():
            target.parent.mkdir(parents=True,exist_ok=True)
            original=TTFont(source)
            order=original.getGlyphOrder(); glyphset=original.getGlyphSet(); glyphs={}
            for name in order:
                pen=TTGlyphPen(None)
                conversion=Cu2QuPen(pen,max_err=MAX_ERROR_FONT_UNITS,reverse_direction=True)
                glyphset[name].draw(conversion)
                glyphs[name]=pen.glyph()
            fb=FontBuilder(original['head'].unitsPerEm,isTTF=True)
            fb.setupGlyphOrder(order)
            fb.setupCharacterMap(original.getBestCmap())
            fb.setupGlyf(glyphs)
            fb.setupHorizontalMetrics(original['hmtx'].metrics)
            fb.setupHorizontalHeader(ascent=original['hhea'].ascent,descent=original['hhea'].descent,lineGap=original['hhea'].lineGap)
            fb.setupNameTable(dict(familyName=FAMILY,styleName=style,fullName=FAMILY+' '+style,
                                  psName='QCCLibertine-'+style,uniqueFontIdentifier=source_sha+'-q1',
                                  version='Version 1.0; local review drawing copy',
                                  copyright=original['name'].getDebugName(0) or '',
                                  licenseDescription=original['name'].getDebugName(13) or '',
                                  licenseInfoURL=original['name'].getDebugName(14) or ''))
            oldos=original['OS/2']
            fb.setupOS2(sTypoAscender=oldos.sTypoAscender,sTypoDescender=oldos.sTypoDescender,
                        sTypoLineGap=oldos.sTypoLineGap,usWinAscent=oldos.usWinAscent,usWinDescent=oldos.usWinDescent,
                        usWeightClass=oldos.usWeightClass,fsSelection=32 if style=='Bold' else 64)
            fb.setupPost()
            fb.font['head'].macStyle=1 if style=='Bold' else 0
            fb.font['head'].created=fb.font['head'].modified=3029529600
            fb.save(target)
        records.append(dict(source=source_name,source_sha256=source_sha,
                            drawing_copy=str(target.relative_to(ROOT)),sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                            maximum_cubic_to_quadratic_error_font_units=MAX_ERROR_FONT_UNITS))
    return records


def configure(style):
    import os
    os.environ.setdefault('MPLCONFIGDIR', str(ROOT/'.cache/matplotlib'))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    records=[]
    if style['font_family']==FAMILY:
        records=drawing_fonts()
        for record in records:font_manager.fontManager.addfont(ROOT/record['drawing_copy'])
    plt.rcdefaults()
    plt.rcParams.update({'font.family':style['font_family'],'font.size':style['font_sizes']['base']*72/72.27,
                         'svg.fonttype':'none','svg.hashsalt':'qcc-acm-official-v2','pdf.fonttype':42})
    path=Path(font_manager.findfont(font_manager.FontProperties(family=style['font_family'])))
    records.append(dict(name=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    if style['font_family']=='cmr10':plt.rcParams['axes.formatter.use_mathtext']=True
    return plt,records


def text_inside_canvas(fig):
    import matplotlib.text
    fig.canvas.draw();renderer=fig.canvas.get_renderer();bounds=fig.bbox;outside=[]
    for text in fig.findobj(matplotlib.text.Text):
        if text.get_visible() and text.get_text():
            b=text.get_window_extent(renderer)
            if b.x0 < -.5 or b.y0 < -.5 or b.x1 > bounds.width+.5 or b.y1 > bounds.height+.5:outside.append(text.get_text())
    assert not outside,('FIGURE_TEXT_OUTSIDE_CANVAS',outside)
