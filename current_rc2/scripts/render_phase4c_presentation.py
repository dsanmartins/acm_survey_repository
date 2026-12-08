"""Reproduce Phase 4C reader-facing labels and traceability, without data changes.

python -B scripts/render_phase4c_presentation.py [--check | --output-dir DIRECTORY]
The native generators and frozen category values are unchanged. Presentation
recipes are in paper/editorial/phase4c_presentation.json. No validator or seal is
modified; output is restricted to the registered editorial tables/notes.
"""
from pathlib import Path
import argparse,hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from qcc.acm_editorial_tables import table,tex
from qcc.evidence_tables import render
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def calculate():
 reg=json.loads((ROOT/'paper/editorial/phase4c_presentation.json').read_text());out={};audit=[]
 def get(rel):
  r=reg['templates'][rel];p=ROOT/r['template'];assert h(p)==r['sha256'],('EDITORIAL_TEMPLATE_DRIFT',rel);return p.read_text()
 def edits(rel,pairs):
  s=get(rel)
  for a,b in pairs:
   assert s.count(a)==1,(rel,a,s.count(a));s=s.replace(a,b);audit.append({'path':rel,'before':a,'after':b})
  out[rel]=s
 # Table 5 uses the original editable scientific row register and existing table renderer.
 spec=reg['table5'];rows=[]
 for i,(row,keys) in enumerate(zip(spec['rows'],spec['citation_keys'],strict=True),1):
  keys=list(dict.fromkeys(keys));rows.append([r'\textbf{RQ'+str(i)+r'.} '+tex(row[0])+r'~\cite{'+','.join(keys)+'}']+[tex(v) for v in row[1:]])
 rel='paper/presentation_tables/practical_implications.tex'
 previous=table(5,spec['previous_caption'],spec['previous_headers'],rows,spec['fractions'],spec['previous_note'])
 assert previous==get(rel),'REGISTER_DOES_NOT_REPRODUCE_PREVIOUS_TABLE5'
 for edit in spec.get('row_text_edits',[]):
  i,j=edit['row']-1,edit['column']-1
  before,after=tex(edit['before']),tex(edit['after'])
  assert rows[i][j].count(before)==1,('AUTHORIZED_ROW_TEXT_DRIFT',edit)
  rows[i][j]=rows[i][j].replace(before,after)
 out[rel]=table(5,spec['caption'],spec['headers'],rows,spec['fractions'],spec['note'])
 audit.append({'path':rel,'before':spec['previous_caption'],'after':spec['caption'],'meaning':'Caption/header/note and registered author-approved provenance wording only; recommendations and generation metadata unchanged.'})
 # Reproduce S4/S5 from exact consolidated CSVs, then change display labels only.
 data={n:(ROOT/'results/consolidated/v1'/n).read_bytes() for n in reg['consolidated_inputs']}
 for n,v in reg['consolidated_inputs'].items():assert hashlib.sha256(data[n]).hexdigest()==v
 native=render(data)
 for name in ['rq4_conditions','rq5_candidates']:
  rel='paper/tables/'+name+'.tex';s=native[rel];assert hashlib.sha256(s.encode()).hexdigest()==reg['templates'][rel]['native_generated_sha256']
  replacements=[('Not reported (NR) &','Not reported &')] if name=='rq4_conditions' else [('Reviewer derived &','Proposed by the survey authors &'),('Source explicit &','Explicitly reported in the source &'),('Source-explicit rule with reviewer-derived mutation/benchmark &','Source-explicit rule with mutation or benchmark proposed by the survey authors &')]
  for a,b in replacements:assert s.count(a)==1;s=s.replace(a,b);audit.append({'path':rel,'before':a,'after':b})
  out[rel]=s
 edits('paper/supplements/consolidated_scope_notes.tex',[
  ('the 45 unavailable joint cells remain NOT\\_MAPPED rather than observed zero frequencies. Approved scope states do not replace raw NR/NA/UNCLEAR descriptors.','the 45 joint cells have no approved same-item family--level assignment. They are unestablished associations, not observed zero-frequency combinations. Approved classification decisions remain distinct from source information that is not reported, not applicable, or unclear.'),
  ('YES 263, NO 1, NR 100, and UNCLEAR 7. YES denotes source-reported checkability, not independent execution or correctness validation; NR and UNCLEAR remain distinct from NO.','Yes 263, No 1, Not reported 100, and Unclear 7. Yes denotes source-reported checkability, not independent execution or correctness validation; Not reported and Unclear remain distinct from No.'),
  ('29 reviewer-derived and 18 source-explicit items.','29 items proposed by the survey authors and 18 explicitly stated in the sources.'),
  ('Pairing provenance has 4 positive historical anchors, 42 unapplied contextual proposals, and 1 incomplete scope.','The classification of pairing provenance retains 4 positive historical assignments, 42 proposals not applied as classification decisions, and 1 unresolved assessment.'),
  ('The model-observability axis has 47 unapplied contextual proposals. These 89 contextual proposals and three evidence-blocked scopes are not approved empty sets. Four source-rule/reviewer-scenario anchors do not establish validated operationalization chains;','The model-observability axis has 47 proposals not applied as classification decisions. These 89 proposals and three unresolved assessments are not approved empty sets. The four historical assignments record a source-explicit rule and a scenario proposed by the survey authors, not a validated checking chain;')])
 edits('paper/supplements/rq_counting_details.tex',[
  ('the 89 unapplied contextual proposals','the 89 proposals not applied as classification decisions')
 ] if 'the 89 unapplied contextual proposals' in get('paper/supplements/rq_counting_details.tex') else [])
 edits('paper/supplements/operational_category_definitions.tex',[('Checkability: Not reported (NR)','Checkability: Not reported')])
 # Reader-facing source correspondence: citations and original locators remain; technical keys move below.
 rel='paper/supplements/editorial_traceability.tex';old=get(rel);s=old
 s=s.replace('p{.18\\linewidth}>{\\raggedright\\arraybackslash}p{.13\\linewidth}>{\\raggedright\\arraybackslash}p{.64\\linewidth}','p{.22\\linewidth}>{\\raggedright\\arraybackslash}p{.73\\linewidth}',1)
 s=s.replace('Review & Stable ID & Recorded passage evidence','Review & Recorded passage evidence')
 s=re.sub(r' & (?:LC\d{4}|CP019) & ', ' & ',s)
 s=s.replace('\\noindent CP019 is contextual only.','\\noindent The comparison by Serrano et al. is contextual only.').replace('Exact item identities, modes and locators','Assessment descriptions, modes and source locations')
 s=s.replace('Exact item / approved mode','Assessment / analysis mode')
 # Work only within the assessment table's explicit item column, not citation keys or source locators.
 def assessment(m):
  modes={'RQ2':'Assessment mechanism','RQ3':'Representation description','RQ4':'Validation condition','RQ5':'Candidate checking condition'}
  return ' & '+modes[m.group(1)]+(m.group(2) or '')+' & '
 s=re.sub(r' & LC\d{4}-(RQ[2-5])-\d{3}(; (?:Static|Dynamic|Formal))? & ',assessment,s)
 s=s.replace('Twist (a), (b), (c) preserve items 001, 002, 003 and Static, Dynamic, Formal respectively.',"Twist's rows (a), (b), and (c) distinguish static typing, runtime assertions, and formal reasoning.")
 s=s.replace('Interpretation and proposal ownership','Interpretation and origin of proposals').replace('Existing claim key','Interpretive focus').replace('Exact source items / locators','Sources and passage locations')
 focuses={'XR-KF1-D':'Problem provenance','XR-KF2-D':'Assessment premises','XR-KF3-D':'Represented information','XR-KF4-D':'Condition requirements','XR-KF5-D':'Candidate checking opportunities'}
 for key,label in focuses.items():s=s.replace(' & '+key+' & ',' & '+label+' & ')
 # Stable source keys inside provenance strings become ordinary bibliographic references.
 s=re.sub(r'\b(LC\d{4})-RQ[1-5]-\d{3}:',lambda m:r'\citep{'+m.group(1)+'}:',s)
 s=s.replace('All five claim keys are D reviewer interpretations.','All five summaries are interpretations by the survey authors (type D in the technical register).').replace('approve B item-level relations','approve source-item associations (type B in the technical register)')
 out[rel]=s;audit.append({'path':rel,'meaning':'Reader tables retain references and passage locators; all displaced item/claim/publication keys are preserved in explained technical correspondence.'})
 # Agenda cells and source citations stay the same; operational keys have a dedicated correspondence.
 rel='paper/supplements/research_agenda.tex';s=get(rel);agenda_keys=[]
 for row in re.finditer(r'(RA[1-6]):[^\n]+',s):
  suffix=re.search(r'\\par (G[^\n]+?) (?:\\\\|\\\\\[)',row.group())
  if suffix:agenda_keys.append((row.group(1),suffix.group(1)))
 s=re.sub(r'\\par G[^\n]*?(?= \\\\)', '',s)
 s=s.replace('Reviewer-derived structural scenarios','Structural scenarios proposed by the survey authors')
 note='Priorities are reviewer interpretations, ordered by evaluation dependency rather than measured importance.'
 s=s.replace(note,'Priorities are interpretations by the survey authors, ordered by evaluation dependency rather than measured importance.')
 a='G identifiers refer to the documented gap register; the supplementary traceability tables list source-item identifiers and locators for selected claims; the extended cross-RQ claim register is preserved in the private research records, not in this compact reviewer package. LC identifiers denote publication records, not independent studies. The agenda register also retains existing scientific claim identifiers.'
 b='The technical correspondence appendix preserves the original gap and claim-register keys for every agenda row. Bibliographic references identify the source publications; their evidence is distinct from the evaluations proposed here.'
 assert a in s;s=s.replace(a,b);out[rel]=s;audit.append({'path':rel,'meaning':'Agenda propositions and citations retained, internal G/XR references moved to technical correspondence; survey-author attribution clarified.'})
 # An unnumbered technical appendix preserves all displaced keys exactly once by role.
 esc=tex
 def longtable(title,headers,rows,widths):
  cols=''.join(r'>{\raggedright\arraybackslash}p{'+str(x)+r'\linewidth}' for x in widths)
  return '\n'.join([r'\subsection*{'+title+'}',r'\begin{longtable}{@{}'+cols+'@{}}',r'\toprule '+' & '.join(headers)+r'\\\midrule\endfirsthead',r'\toprule '+' & '.join(headers)+r'\\\midrule\endhead']+[a+r' \\[4pt]' for a in rows]+[r'\bottomrule\end{longtable}'])
 appendix=[r'\clearpage\section*{Technical correspondence for reproducibility}',
  r'The keys below identify retained records, not additional scientific findings. Publication keys (LC) identify bibliographic records; item keys identify source-located findings; XR keys identify interpretive claims, and G keys identify research-gap records. They are retained for exact lookup in the companion data and claim/agenda registers. Co-occurring keys do not establish an approved scientific association. The reader-facing tables above use bibliographic references and source locations.',
  r'In the classification files, NR means Not reported, NA means Not applicable, and UNCLEAR means Unclear. NOT\_MAPPED records that the required association has not been established; it is not an observed zero or an approved negative assignment. Unresolved assessments, unapplied proposals and reviewed decisions not to assign a category remain distinct.',
  r'Presentation labels Proposed by the survey authors and Explicitly reported in the source correspond, respectively, to the unchanged candidate-provenance values REVIEWER\_DERIVED and SOURCE\_EXPLICIT. The positive pairing-provenance category retains its distinct meaning: a source-explicit rule with a mutation or benchmark proposed by the survey authors, not an implemented and validated checker.']
 bibliog=[]
 for key in sorted(set(re.findall(r'LC\d{4}|CP019',old+'\n'+get('paper/supplements/research_agenda.tex')))):bibliog.append(esc(key)+' & '+r'\citep{'+('Serrano2022Components' if key=='CP019' else key)+'}')
 appendix.append(longtable('Publication-key correspondence',['Original key','Publication reference'],bibliog,[.23,.70]))
 itemrows=[]
 for line in old.splitlines():
  m=re.search(r'^(.*?) & (LC\d{4}-RQ[1-5]-\d{3})(; (?:Static|Dynamic|Formal))? & (.*?)(?: \\\\)',line)
  if m:itemrows.append(esc(m.group(2))+' & '+m.group(1)+' & '+m.group(4))
 appendix.append(longtable('Exact source-item lookup',['Original item key','Reader-table entry','Original source locator'],itemrows,[.23,.28,.44]))
 claimrows=[]
 for line in old.splitlines():
  m=re.match(r'(RQ[1-5]) & (XR-KF\d-D) & (.*) \\\\',line)
  if m:claimrows.append(esc(m.group(2))+' & '+m.group(1)+' & '+esc('; '.join(re.findall(r'LC\d{4}-RQ[1-5]-\d{3}',m.group(3)))))
 appendix.append(longtable('Interpretation-register correspondence',['Original claim key','Question','Original source-item keys (traceability only)'],claimrows,[.19,.10,.66]))
 appendix.append(longtable('Research-agenda key correspondence',['Agenda row','Original gap and claim-register keys'],[a+' & '+esc(b) for a,b in agenda_keys],[.18,.77]))
 out['paper/supplements/phase4c_identifier_correspondence.tex']='\n\n'.join(appendix)+'\n'
 assert len(agenda_keys)==6 and len(itemrows)==22 and len(claimrows)==5,(len(agenda_keys),len(itemrows),len(claimrows))
 return out,audit
if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--check',action='store_true');ap.add_argument('--output-dir',type=Path);args=ap.parse_args();outputs,audit=calculate()
 if args.check:
  for n,s in outputs.items():assert (ROOT/n).read_text()==s,('PRESENTATION_OUTPUT_DRIFT',n)
 else:
  target=args.output_dir.resolve() if args.output_dir else ROOT
  for n,s in outputs.items():p=target/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
 print(json.dumps({'status':'PASS','outputs':len(outputs),'scientific_data_modified':False,'mode':'check' if args.check else 'generate'}))
