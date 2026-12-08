"""Read-only, self-contained validation of recovered method records."""
from pathlib import Path
import collections,csv,hashlib,json,re
ROOT=Path(__file__).resolve().parents[2]
def rows(root,name):
 with (root/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def validate(root=ROOT):
 m=root/'docs/methodology'
 manifest=json.loads((m/'SHA256_MANIFEST.json').read_text())
 for name,digest in manifest.items():
  p=m/name
  assert p.is_file() and p.resolve().is_relative_to(m.resolve())
  assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,('METHOD_INPUT_CHANGED',name)
 lineage=json.loads((m/'SOURCE_LINEAGE.json').read_text())
 for entry in lineage['imports']:
  if entry['transformation']=='byte-exact project-authored method authority':
   assert hashlib.sha256((m/entry['public_file']).read_bytes()).hexdigest()==entry['historical_sha256']
 runs=rows(m,'records/search_runs.csv');assert len(runs)==8
 expected={'Scopus':[206,91,50,25],'Web of Science':[83,57,21,16]}
 rendered=(m/'SEARCH_STRINGS.md').read_text();blocks=re.findall(r'```text\n(.*?)\n```',rendered,re.S)
 assert len(blocks)==8
 for run,block in zip(runs,blocks):
  n=int(run['search'][1:]);assert int(run['raw_occurrences'])==expected[run['database']][n-1]
  assert run['recorded_execution_date']==('2026-09-30' if n<4 else '2026-10-01')
  assert block==(m/run['query_file']).read_text().rstrip()
  assert ('TITLE-ABS-KEY' if run['database']=='Scopus' else 'TS=') in block.replace(' ','')
 assert sum(int(r['raw_occurrences']) for r in runs)==549
 inv=rows(m,'records/search_inventory.csv');ids={r['paper_id'] for r in inv};assert len(inv)==len(ids)==343
 assert collections.Counter(r['search_stage'] for r in inv)=={'PRIMARY':320,'SUPPLEMENTARY_ADDITION':23}
 dup=rows(m,'records/primary_duplicates.csv');assert len(dup)==188 and all(r['corpus_id'] in ids for r in dup)
 s4=rows(m,'records/s4_occurrences.csv');assert len(s4)==len({r['s4_occurrence_id'] for r in s4})==41
 assert len({r['s4_publication_id'] for r in s4})==26
 assert collections.Counter(r['relationship'] for r in s4)=={'s4_unique_representative':23,'cross_database_duplicate':15,'duplicate_of_primary':3}
 assert all(r['extended_corpus_id'] in ids for r in s4)
 ta=rows(m,'records/title_abstract.csv');assert len(ta)==len({r['paper_id'] for r in ta})==343 and {r['paper_id'] for r in ta}==ids
 assert collections.Counter(r['final_ta_decision'] for r in ta)=={'INCLUDE':255,'EXCLUDE':87,'UNCERTAIN':1}
 original=rows(m,'records/title_abstract_original.csv');assert len(original)==343 and {r['paper_id'] for r in original}==ids
 assert collections.Counter(r['original_decision'] for r in original)=={'INCLUDE':247,'EXCLUDE':60,'UNCERTAIN':36}
 assert collections.Counter(r['final_ta_decision_source'] for r in ta)=={'RECONCILED':43,'CODEX1_AUDIT_AGREEMENT':33,'CODEX1_NOT_AUDITED':267}
 assert collections.Counter(r['final_ta_primary_exclusion_code'] for r in ta if r['final_ta_decision']=='EXCLUDE')=={'E1':2,'E2':29,'E3':9,'E4':7,'E5':6,'E6':34}
 ft=rows(m,'records/fulltext.csv');assert len(ft)==len({r['paper_id'] for r in ft})==256
 assert {r['paper_id'] for r in ft}=={r['paper_id'] for r in ta if r['final_ta_decision']!='EXCLUDE'}
 assert collections.Counter(r['ft_decision'] for r in ft)=={'INCLUDE':243,'EXCLUDE':9,'UNCERTAIN':1,'':3}
 assert collections.Counter(r['full_text_status'] for r in ft)=={'AVAILABLE':253,'NOT_FOUND':2,'BIBLIOGRAPHIC_ISSUE':1}
 assert collections.Counter(r['final_source_layer'] for r in ft)=={'PILOT_RECONCILIATION':12,'BATCH_01_FINAL':30,'BATCH_02_FINAL':50,'BATCH_03_FINAL':70,'BATCH_04_FINAL':91,'RETRIEVAL_EXCEPTION':3}
 assert {r['paper_id']:r['ft_primary_exclusion_code'] for r in ft if r['ft_decision']=='EXCLUDE'}=={'LC0030':'E3','LC0036':'E2','LC0146':'E2','LC0156':'E3','LC0180':'E7','LC0186':'E4','LC0282':'E6','LC0314':'E3','LC0317':'E2'}
 for r in ft:
  assert bool(r['ft_primary_exclusion_code'])==(r['ft_decision']=='EXCLUDE')
  assert bool(r['ft_decision'])==(r['full_text_status']=='AVAILABLE')
 assert {r['paper_id'] for r in ft if r['ft_decision']=='UNCERTAIN'}=={'LC0297'}
 assert {r['paper_id']:r['full_text_status'] for r in ft if not r['ft_decision']}=={'LC0033':'NOT_FOUND','LC0254':'NOT_FOUND','LC0088':'BIBLIOGRAPHIC_ISSUE'}
 bridge=rows(m,'records/selection_inventory_bridge.csv');selected={r['paper_id'] for r in ft if r['ft_decision']=='INCLUDE'}
 assert len(bridge)==len({r['paper_id'] for r in bridge})==243 and {r['paper_id'] for r in bridge}==selected
 pubs={r['paper_id'] for r in rows(root,'data/publications.csv')};itempubs={r['paper_id'] for r in rows(root,'data/items.csv')}
 assert len(pubs)==242 and selected-pubs=={'LC0193'} and not pubs-selected
 assert len(itempubs)==240 and pubs-itempubs=={'LC0234','LC0299'}
 assert collections.Counter(r['frozen_extraction_status'] for r in bridge)=={'PILOT_FINAL_RECONCILED':20,'READY_FOR_EXTRACTION':222,'SOURCE_PROVENANCE_HOLD':1}
 for r in bridge:
  assert (r['in_public_publication_inventory']=='YES')==(r['paper_id'] in pubs)
  assert (r['has_normalized_rq_item']=='YES')==(r['paper_id'] in itempubs)
 de=(m/'originals/QCC-DE-1.0.md').read_text();rq=de.split('## Adopted research questions\n',1)[1].split('## Workflow and evidence recording',1)[0].strip()
 assert rq in (m/'research_questions_verbatim.md').read_text()
 questions=re.findall(r'### RQ[1-5].*?\n\n(.*?)(?=\n\n|$)',rq,re.S);assert len(questions)==5
 tex=(root/'paper/sections/03_methodology.tex').read_text()
 for question in questions:assert question in tex
 summary=json.loads((m/'records/historical_accounting.json').read_text());assert summary['final_ta']==dict(collections.Counter(r['final_ta_decision'] for r in ta))
 pilot=summary['ft_pilot'];matrix=pilot['confusion_rows_codex_columns_researcher'];assert sum(map(sum,matrix))==pilot['n']==12
 agreements=sum(matrix[i][i] for i in range(3));assert agreements==pilot['agreement_count']==11
 from fractions import Fraction
 pe=sum(sum(matrix[i])*sum(row[i] for row in matrix) for i in range(3))
 kappa=(Fraction(agreements,12)-Fraction(pe,144))/(1-Fraction(pe,144));assert str(kappa)==pilot['kappa_fraction']=='47/59'
 return dict(methodology='PASS',queries=8,candidates=343,selected_publications=243,public_publications=242,publications_with_rq_items=240,unresolved_ft=1,retrieval_or_identity_exceptions=3)
