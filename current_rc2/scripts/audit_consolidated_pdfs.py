#!/usr/bin/env python3
"""Whole-document identifier, reference, and protected-section audit via Poppler."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,unicodedata,difflib
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output-dir',type=Path,default=ROOT/'docs/m7_integration_2026-11-18')
OUT=parser.parse_args().output_dir
OUT.mkdir(parents=True,exist_ok=True)
BUILD=ROOT/'paper/build_consolidated/v1'
def clean(s):
    lines=[]
    for line in s.splitlines():
        t=line.strip()
        if t=='Manuscript submitted to ACM':continue
        if re.match(r'^Quantum Software Quality:',t):continue
        if re.match(r'^\d+\s+.*(?:San Mart|San Martín|Leger|Daniel)',t):continue
        lines.append(line)
    return '\n'.join(lines)
def letters(s):return ''.join(c for c in unicodedata.normalize('NFKC',s).casefold() if c.isalnum())
guard=json.loads((ROOT/'docs/phase3_3_preparation/section_3_5_guard.json').read_text())
method=(ROOT/guard['path']).read_text()
section=re.search(r'\\subsection\{AI-assisted research activities and researcher oversight\}.*?(?=\\subsection\{)',method,re.S)[0]
assert len(section.encode())==1759 and hashlib.sha256(section.encode()).hexdigest()==guard['sha256']
body=re.sub(r'\\(?:subsection|label)\{[^}]*\}','',section).strip()
pattern=re.compile(r'\b(?:LC\s*\d{4}|CP\s*\d{3}|SYN[\s_-]*RQ[1-5][\s_-]*C\d|AUTH[\s_-]*RQ|SA01[\s_-]*staging|XR[\s_-]*KF\d|STAGING[\s_-]*NOT[\s_-]*ACTIVE|PENDING[\s_-]*RESEARCHER|SCIENTIFIC[\s_-]*APPROVAL[\s_-]*ONLY|PRESERVED[\s_-]*RQ|registered\s+authority|frozen\s+public\s+projection|calibration[\s_-]*01[\s_-]*proposal|QCC[\s_-]*(?:SYN|FT|DE)[\s_-]*1)',re.I)
report={};ai={};texts={}
for stem in ['main','supplement']:
    pdf=BUILD/(stem+'.pdf')
    text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True);texts[stem]=text
    (OUT/(stem+'_candidate.txt')).write_text(text)
    matches=[dict(value=m.group(),context=text[max(0,m.start()-90):m.end()+90]) for m in pattern.finditer(text)]
    joined=re.sub(r'\s+','',text)
    identifiers=list(pattern.finditer(joined))
    log=(BUILD/(stem+'.log')).read_text()
    aux=(BUILD/(stem+'.aux')).read_text()
    cites={k for line in re.findall(r'\\citation\{([^}]+)\}',aux) for k in line.split(',')}
    bib=set(re.findall(r'\\bibcite\{([^}]+)\}',aux));missing=sorted(cites-bib)
    info=subprocess.check_output(['pdfinfo',str(pdf)],text=True)
    report[stem]=dict(status='PASS' if not matches and not identifiers and not missing else 'FAIL',
      sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),pages=int(re.search(r'^Pages:\s+(\d+)',info,re.M)[1]),bibliography_entries=len(bib),
      internal_identifier_matches=matches,joined_text_internal_identifier_matches=[m.group() for m in identifiers],
      cited_keys=len(cites),missing_bibkeys=missing,canonical_cited='LC0173' in cites,alternative_listed='LC0174' in bib,
      overfull=log.count('Overfull'),underfull=log.count('Underfull'),
      undefined_or_rerun=bool(re.search(r'undefined references|undefined citations|Rerun to get cross-references right|Please rerun',log,re.I)))
    if stem=='main':
        from check_main_page_limit import inspect_pdf
        report[stem]['page_limit']=inspect_pdf(pdf)
        if report[stem]['page_limit']['status']!='PASS':report[stem]['status']='FAIL'
    assert not report[stem]['undefined_or_rerun']
    if stem=='supplement':
        report[stem]['both_dois_present']=all(doi in joined for doi in ['10.1145/3691621.3694959','10.1145/3695750.3695823'])
        assert len(bib)==243 and {'LC0173','LC0174'}<=bib and report[stem]['both_dois_present']
main=clean(texts['main'])
match=re.search(r'3\.5\s+AI-assisted research activities and researcher oversight(.*?)3\.6\s+Evidence boundaries and reproducibility',main,re.S)
assert match,'SECTION_3_5_NOT_IN_EXPECTED_POSITION'
assert letters(body)==letters(match[1]),'RENDERED_SECTION_3_5_CONTENT_CHANGED'
oldpdf=ROOT/'.cache/phase3_4_implementation/v5_verified/paper/build/main.pdf'
oldtext=subprocess.check_output(['pdftotext','-layout',str(oldpdf),'-'],text=True)
oldmatch=re.search(r'3\.5\s+AI-assisted research activities and researcher oversight(.*?)3\.6\s+Evidence boundaries and reproducibility',clean(oldtext),re.S)
assert oldmatch,'V5_SECTION_MISSING'
oldbody,newbody=letters(oldmatch[1]),letters(match[1])
float_evidence=None
if oldbody!=newbody:
    operations=[(tag,oldbody[i:j],newbody[k:l]) for tag,i,j,k,l in difflib.SequenceMatcher(None,oldbody,newbody,autojunk=False).get_opcodes() if tag!='equal']
    asset=ROOT/'paper/figures/study_selection_clean.pdf'
    previous_asset=ROOT/'.cache/phase3_4_implementation/v5_verified/paper/figures/study_selection_clean.pdf'
    assert asset.read_bytes()==previous_asset.read_bytes(),'FIGURE_1_CHANGED'
    asset_text=subprocess.check_output(['pdftotext','-layout',str(asset),'-'],text=True)
    caption=re.search(r'\\caption\{(Study selection.*?)\}',method,re.S)[1]
    expected=letters(asset_text)+'fig1'+letters(caption)
    assert len(operations)==1 and operations[0]==('delete',expected,''),'UNEXPLAINED_V5_SECTION_DIFFERENCE'
    assert oldbody.replace(expected,'',1)==newbody
    float_evidence=dict(kind='Unchanged Figure 1 and caption interleaved in V5 section by LaTeX float placement',
        normalized_characters=len(expected),normalized_sha256=hashlib.sha256(expected.encode()).hexdigest(),
        graphic_sha256=hashlib.sha256(asset.read_bytes()).hexdigest(),source_AI_text_not_modified=True)

ai=dict(status='PASS',source_bytes=1759,source_sha256=guard['sha256'],source_subsection_order_unchanged=re.findall(r'\\subsection\{([^}]+)\}',method)==guard['subsections'],
        rendered_heading='3.5',between='3.4 and 3.6; no structural relocation',PDF_body_matches_source=True,PDF_body_matches_V5=True,
        normalization='NFKC alphanumeric sequence; repeating page headers/footers removed. Source bytes additionally compared exactly.', V5_float_evidence=float_evidence,
        candidate_heading_physical_page=next(i+1 for i,p in enumerate(texts['main'].split('\f')) if re.search(r'3\.5\s+AI-assisted',p)),
        V5_heading_physical_page=next(i+1 for i,p in enumerate(oldtext.split('\f')) if re.search(r'3\.5\s+AI-assisted',p)))
(OUT/'pdf_audit.json').write_text(json.dumps(dict(documents=report,section_3_5=ai,scope='All pages and bibliography of both PDFs; legitimate criterion codes, RQ/RA labels and scientific abbreviations retained'),indent=2)+'\n')
assert all(r['status']=='PASS' for r in report.values()),report
print(json.dumps(dict(documents=report,section_3_5=ai),indent=2))
