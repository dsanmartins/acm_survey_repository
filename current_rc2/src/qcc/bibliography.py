"""Canonical bibliography and BibTeX reproduction from repository-local facts only."""
import collections,csv,hashlib,html,io,json,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
PRIORITY_IDS=('LC0019','LC0025','LC0031','LC0034','LC0040','LC0065','LC0075','LC0079','LC0084','LC0110','LC0175','LC0214','LC0219','LC0258','LC0277','LC0291','LC0315','LC0058','LC0060','LC0061','LC0152','LC0161','LC0278','LC0299','LC0046','LC0078','LC0103','LC0207','LC0212','LC0275','LC0330','LC0333')

def readrows(root,name):
    with (root/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def csvtext(records):
    out=io.StringIO(newline='');w=csv.DictWriter(out,fieldnames=list(records[0]),lineterminator='\n');w.writeheader();w.writerows(records);return out.getvalue()
def jsonread(root,name):return json.loads((root/name).read_text())

def build_inventory(root=ROOT):
    source=readrows(root,'data/bibliography/local_source_records.csv')
    checked={r['paper_id']:r for r in jsonread(root,'data/bibliography/local_verification.json')['records']}
    bridge={r['paper_id']:r for r in readrows(root,'docs/methodology/records/selection_inventory_bridge.csv')}
    bypub=collections.defaultdict(set)
    for r in readrows(root,'data/items.csv'):bypub[r['paper_id']].add(r['rq'])
    result=[]
    for s in source:
        pid=s['paper_id'];b=bridge[pid];v=checked.get(pid,{})
        record={k:s[k] for k in ['paper_id','title','authors','year','venue','doi','publication_type','volume','issue','pages','publisher']}
        # Only explicitly documented PDF-based bibliographic corrections are applied.
        record.update(v.get('bibliographic_overrides',{}))
        record.update(bibtex_key=pid,bibtex_included='YES' if pid in PRIORITY_IDS else 'NO',
            rq_membership=';'.join(sorted(bypub[pid])),selected_publication='YES',
            analytical_publication=b['in_public_publication_inventory'],has_normalized_rq_items=b['has_normalized_rq_item'],
            bibliographic_verification_status=v.get('status','LOCAL_METADATA_ONLY') if pid!='LC0193' else 'LOCAL_METADATA_ONLY_SOURCE_PROVENANCE_HOLD',
            venue_verification_status=v.get('venue_status','METADATA_RECORDED'),
            source_record_ref=s['source_record_ref'],original_source_record_ids_json=s['original_source_record_ids_json'],
            source_record_sha256=s['source_record_sha256'],
            pdf_provenance_ref='local_verification.json#'+pid if v else '',
            bibliographic_notes=v.get('notes',''))
        for optional in ['article_number','numpages']:record.setdefault(optional,'')
        result.append(record)
    return sorted(result,key=lambda r:r['paper_id'])

def tex(value):
    value=html.unescape(str(value)).replace('–','--').replace('—','---').replace('’',"'")
    escapes={'&':r'\&','%':r'\%','_':r'\_','#':r'\#','$':r'\$'}
    accents={'\u0301':"'",'\u0300':'`','\u0302':'^','\u0308':'"','\u0303':'~','\u0327':'c','\u030c':'v','\u0304':'='}
    out=''
    for char in value:
        if char in escapes:out+=escapes[char];continue
        seq=unicodedata.normalize('NFD',char)
        out+=('{\\'+accents[seq[1]]+'{'+seq[0]+'}}') if len(seq)==2 and seq[1] in accents else char
    return out

def render(root=ROOT):
    records=readrows(root,'data/bibliography/publications.csv')
    out=['% Generated offline from data/bibliography/publications.csv by python -m qcc.bibliography.',
         '% Stable LC keys; private PDFs and external metadata are not build dependencies.','']
    for r in records:
        if r['bibtex_included']!='YES':continue
        kind={'Article':'article','Review':'article','Conference paper':'inproceedings','Book chapter':'incollection'}.get(r['publication_type'])
        assert kind,(r['paper_id'],r['publication_type'])
        fields={'author':tex(r['authors']),'title':'{'+tex(r['title'])+'}','year':r['year']}
        if r['venue_verification_status']!='UNRESOLVED_CONTAINER':fields['journal' if kind=='article' else 'booktitle']=tex(r['venue'])
        for src,dst in [('volume','volume'),('issue','number'),('pages','pages'),('publisher','publisher'),('article_number','articleno'),('numpages','numpages')]:
            if kind=='incollection' and src in ['volume','issue']:continue
            if r.get(src):fields[dst]=tex(r[src]).replace('-','--') if src=='pages' else tex(r[src])
        if r['doi']:fields.update(doi=r['doi'],url='https://doi.org/'+r['doi'])
        # Verification gaps belong in internal provenance, never rendered reference text.
        out.append('@'+kind+'{'+r['bibtex_key']+',\n'+''.join('  '+k+' = {'+v+'},\n' for k,v in fields.items())+'}\n')
    return '\n'.join(out)+'\n'

def citation_occurrences(root=ROOT):
    out=[]
    for p in sorted([*(root/'paper/sections').glob('*.tex'),*(root/'paper/tables').glob('*.tex'),*(root/'paper/presentation_tables').glob('*.tex'),*(root/'paper/supplements').glob('*.tex')]):
        for n,line in enumerate(p.read_text().splitlines(),1):
            if line.lstrip().startswith('%'):continue
            for match in re.finditer(r'\\cite(?:author|year|t|p)?(?:\[[^\]]*\])*\{([^}]+)\}',line):
                for key in match[1].split(','):out.append((str(p.relative_to(root)),n,key.strip()))
    return out

def traceability(root=ROOT):
    inventory={r['paper_id']:r for r in readrows(root,'data/bibliography/publications.csv')}
    verification={r['paper_id']:r for r in jsonread(root,'data/bibliography/local_verification.json')['records']}
    context=jsonread(root,'data/manuscript/related_survey_comparison.json')
    for c in context:
        if c['source_id']=='CP019':
            inventory[c['citation_key']]={'paper_id':'CP019','source_record_ref':c['source_record_ref']}
            verification[c['citation_key']]={'pdf_sha256':c['pdf_sha256'],'bibliographic_locator':'PDF p. 1','claim_support_locator':'PDF pp. 19-21, Section 4; Tables 5-6','claim_support_basis':'LOCAL_CONTEXT_COMPARATOR_ONLY_OUTSIDE_SELECTED_CORPUS'}
    result=[]
    for section,line,key in citation_occurrences(root):
        r=inventory[key];v=verification[key]
        locator=v['claim_support_locator'];basis=v['claim_support_basis']
        if section=='paper/sections/05_results.tex' or section=='paper/tables/verdict_mechanisms.tex':
            byitem={i['item_id']:i for i in readrows(root,'data/items.csv')}
            if section.endswith('05_results.tex'):
                prefix='\n'.join((root/section).read_text().splitlines()[:line])
                marker=re.findall(r'% QCC-CLAIM: (\S+)',prefix)[-1]
                entry=next(c for c in jsonread(root,'data/manuscript/results_claims.json') if c['claim_id']==marker)
                ids=[i for i in entry['item_ids'] if byitem[i]['paper_id']==key]
            else:
                prefix='\n'.join((root/section).read_text().splitlines()[:line])
                marker=re.findall(r'% QCC-VERDICT-ROW: (\d+)',prefix)[-1]
                mechanism=jsonread(root,'data/manuscript/verdict_mechanisms.json')[int(marker)-1]
                assert mechanism['paper_id']==key,'VERDICT_ROW_CITATION_IDENTITY_MISMATCH'
                ids=mechanism['item_ids']
            assert ids,('RESULTS_CITATION_MISSING_EXACT_ITEM',section,line,key)
            locator='; '.join(i+': '+byitem[i]['evidence_locator'] for i in ids)
            basis='REUSED_FROZEN_SCIENTIFIC_ITEM_EVIDENCE; no new classification or independent replication'
        if section in ['paper/sections/06_cross_rq_synthesis.tex','paper/sections/07_discussion.tex','paper/presentation_tables/practical_implications.tex']:
            byitem={i['item_id']:i for i in readrows(root,'data/items.csv')}
            prefix='\n'.join((root/section).read_text().splitlines()[:line])
            marker=re.findall(r'% QCC-XRQ-CLAIM: (\S+)',prefix)[-1]
            entry=next(c for c in readrows(root,'paper/CROSS_RQ_CLAIM_EVIDENCE_MATRIX.csv') if c['claim_id']==marker)
            ids=[i for i in json.loads(entry['source_item_ids_json']) if byitem[i]['paper_id']==key]
            assert ids,('CROSS_RQ_CITATION_MISSING_EXACT_ITEM',section,line,key)
            locator='; '.join(i+': '+byitem[i]['evidence_locator'] for i in ids)
            basis=marker+'; RELATIONSHIP_TYPE_'+entry['relationship_type']+'; '+entry['relationship_basis']+'; no scientific pairing approval asserted'
        if section=='paper/supplements/research_agenda.tex':
            byitem={i['item_id']:i for i in readrows(root,'data/items.csv')}
            xr={c['claim_id']:c for c in readrows(root,'paper/CROSS_RQ_CLAIM_EVIDENCE_MATRIX.csv')}
            prefix='\n'.join((root/section).read_text().splitlines()[:line])
            marker=re.findall(r'% QCC-AGENDA: (\S+)',prefix)[-1]
            agenda=next(a for a in jsonread(root,'data/manuscript/research_agenda.json') if a['priority']==marker)
            ids=sorted({i for c in agenda['claims'] for i in json.loads(xr[c]['source_item_ids_json']) if byitem[i]['paper_id']==key})
            assert ids,('AGENDA_CITATION_MISSING_EXACT_ITEM',marker,key)
            locator='; '.join(i+': '+byitem[i]['evidence_locator'] for i in ids)
            basis=marker+'; REVIEWER_PROPOSAL; premises reused from exact Cross-RQ claim records; no pairing approval'
        if section=='paper/presentation_tables/related_surveys.tex' or (section=='paper/supplements/editorial_traceability.tex' and not re.search(r'LC\d{4}-RQ[1-5]-\d{3}',(root/section).read_text().splitlines()[line-1])):
            survey=next(c for c in context if c['citation_key']==key)
            locator='; '.join(survey['passages'].values());basis='LOCAL_FULL_TEXT_EDITORIAL_COMPARISON; artifact links not accessed'
        if section in ['paper/presentation_tables/representation_obligations.tex','paper/sections/04_taxonomies.tex']:
            byitem={i['item_id']:i for i in readrows(root,'data/items.csv')}
            ids=sorted({i for c in jsonread(root,'data/manuscript/representation_comparison.json') if c['paper_id']==key for i in c['item_ids']})
            if ids:locator='; '.join(i+': '+byitem[i]['evidence_locator'] for i in ids);basis='REUSED_FROZEN_SOURCE_ITEMS; no new cross-RQ mapping'
        if section=='paper/supplements/editorial_traceability.tex' and re.search(r'LC\d{4}-RQ[1-5]-\d{3}',(root/section).read_text().splitlines()[line-1]):
            byitem={i['item_id']:i for i in readrows(root,'data/items.csv')}
            ids=re.findall(r'LC\d{4}-RQ[1-5]-\d{3}',(root/section).read_text().splitlines()[line-1])
            assert ids and all(byitem[i]['paper_id']==key for i in ids), 'SUPPLEMENT_CITATION_ITEM_IDENTITY_MISMATCH'
            locator='; '.join(i+': '+byitem[i]['evidence_locator'] for i in ids)
            basis='EXACT_LISTED_SOURCE_ITEMS; editorial source correspondence, no new scientific link'
        result.append(dict(section=section,line_number=str(line),citation_key=key,paper_id=r['paper_id'],source_record_ref=r['source_record_ref'],pdf_sha256=v['pdf_sha256'],bibliographic_locator=v['bibliographic_locator'],claim_support_locator=locator,support_basis=basis))
    return result

def validate_records(records,root=ROOT):
    assert len(records)==243,'BIBLIOGRAPHY_SELECTED_COUNT'
    ids=[r['paper_id'] for r in records];keys=[r['bibtex_key'] for r in records]
    assert len(set(ids))==len(ids),'DUPLICATE_PUBLICATION_ID'
    assert len(set(keys))==len(keys),'DUPLICATE_BIBTEX_KEY'
    assert all(re.fullmatch('LC[0-9]{4}',pid) for pid in ids),'INVALID_PUBLICATION_ID'
    assert ids==keys,'UNSTABLE_BIBTEX_KEY'
    dois=[r['doi'].casefold().strip() for r in records if r['doi']]
    assert len(dois)==len(set(dois)),'DUPLICATE_DOI_REQUIRES_REVIEW'
    source=readrows(root,'data/bibliography/local_source_records.csv');assert {r['paper_id'] for r in source}==set(ids)
    selected={r['paper_id'] for r in readrows(root,'docs/methodology/records/selection_inventory_bridge.csv')}
    analytical={r['paper_id'] for r in readrows(root,'data/publications.csv')}
    item_rows=readrows(root,'data/items.csv');itempubs={r['paper_id'] for r in item_rows}
    assert set(ids)==selected and selected-analytical=={'LC0193'}
    assert sum(r['selected_publication']=='YES' for r in records)==243
    assert {r['paper_id'] for r in records if r['analytical_publication']=='YES'}==analytical and len(analytical)==242
    assert {r['paper_id'] for r in records if r['has_normalized_rq_items']=='YES'}==itempubs and len(itempubs)==240
    assert analytical-itempubs=={'LC0234','LC0299'}
    existing={r['paper_id']:r for r in readrows(root,'data/publications.csv')}
    for r in records:
        assert all(r[k] for k in ['title','authors','year','venue','source_record_ref','source_record_sha256'])
        assert r['rq_membership']==';'.join(sorted({i['rq'] for i in item_rows if i['paper_id']==r['paper_id']}))
        if r['paper_id'] in existing:
            assert all(r[k]==existing[r['paper_id']][k] for k in ['title','year','doi']),'FROZEN_IDENTITY_CHANGED'
    assert {r['paper_id'] for r in records if r['bibtex_included']=='YES'}==set(PRIORITY_IDS)
    return dict(selected_publications=243,analytical_publications=242,publications_with_rq_items=240,bibtex_records=len(PRIORITY_IDS))

def validate(root=ROOT):
    records=readrows(root,'data/bibliography/publications.csv');summary=validate_records(records,root)
    assert (root/'data/bibliography/publications.csv').read_text()==csvtext(build_inventory(root)),'CANONICAL_BIBLIOGRAPHY_DRIFT'
    assert (root/'paper/references.bib').read_text()==render(root),'BIBTEX_DRIFT'
    assert (root/'data/bibliography/citation_traceability.csv').read_text()==csvtext(traceability(root)),'CITATION_TRACEABILITY_DRIFT'
    included={r['bibtex_key'] for r in records if r['bibtex_included']=='YES'}
    used={key for _,_,key in citation_occurrences(root)}
    context_keys={c['citation_key'] for c in jsonread(root,'data/manuscript/related_survey_comparison.json') if c['source_id']=='CP019'}
    assert used<=included|context_keys,'UNRESOLVED_CITATION_KEY'
    bibkeys=re.findall(r'@\w+\{([^,]+),',render(root));assert len(bibkeys)==len(set(bibkeys))==len(PRIORITY_IDS) and set(bibkeys)==included
    assert not any((root/'data/bibliography').rglob('*.pdf')),'PRIVATE_PDF_IN_PUBLIC_INVENTORY'
    for p in (root/'data/bibliography').glob('*'):
        if p.is_file():assert (chr(47)+'home'+chr(47)) not in p.read_text(),'PRIVATE_FILESYSTEM_PATH'
    return dict(status='PASS',**summary,citation_occurrences=len(citation_occurrences(root)),network_access=False,private_pdf_dependency=False)

def reproduce(root=ROOT):
    (root/'data/bibliography/publications.csv').write_text(csvtext(build_inventory(root)),encoding='utf-8')
    (root/'paper/references.bib').write_text(render(root),encoding='utf-8')
    (root/'data/bibliography/citation_traceability.csv').write_text(csvtext(traceability(root)),encoding='utf-8')
    print(json.dumps(validate(root)))

if __name__=='__main__':reproduce()
