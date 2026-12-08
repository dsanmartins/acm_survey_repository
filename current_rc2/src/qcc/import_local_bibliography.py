"""Explicit, read-only import of selected local bibliographic facts; never used by builds.

Usage: python -m qcc.import_local_bibliography --source-root <private repository>
Only derived bibliography files in the manuscript repository are written.
"""
import argparse,csv,hashlib,json,re,subprocess,unicodedata
from pathlib import Path
from .bibliography import ROOT,PRIORITY_IDS,csvtext,readrows,reproduce

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def normalized(s):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
def checked_pdf(p,expected,pid):
    buffered=digest(p)
    if expected and buffered!=expected:
        direct=subprocess.run(['dd','if='+str(p),'iflag=direct','bs=4096','status=none'],capture_output=True)
        if direct.returncode:classification='O_DIRECT_UNSUPPORTED_STOP'
        else:
            dh=hashlib.sha256(direct.stdout).hexdigest()
            classification=('BUFFERED_DIRECT_IO_DIVERGENCE' if dh==expected else 'POSSIBLE_PERSISTENT_CONTENT_CHANGE' if dh==buffered else 'PROTECTED_FILE_READ_PATH_INTEGRITY_UNRESOLVED')
        raise RuntimeError((classification,pid,buffered,hashlib.sha256(direct.stdout).hexdigest() if not direct.returncode else direct.stderr.decode(errors='replace'),expected,p.stat()))
    return buffered

def run(source_root,root=ROOT):
    source_root=source_root.resolve();metadata=source_root/'literature/metadata/corpus_extended.csv'
    raw=readrows(source_root,'literature/metadata/corpus_extended.csv');byid={r['corpus_id']:r for r in raw}
    assert len(raw)==len(byid)==343
    selected={r['paper_id'] for r in readrows(root,'docs/methodology/records/selection_inventory_bridge.csv')};assert len(selected)==243 and selected<=byid.keys()
    retrieval=readrows(source_root,'literature/screening/fulltext/retrieval/main_ft_retrieval_qcc_ft_1_1_current.csv')
    pilot=readrows(source_root,'literature/screening/fulltext/pilot/codex_ft1_identity_mapping.csv')
    retrieval={r['paper_id']:r for r in retrieval};pilot={r['paper_id']:r for r in pilot}
    projection=[]
    for pid in sorted(selected):
        r=byid[pid]
        row=dict(paper_id=pid,**{k:r[k] for k in ['title','authors','year','venue','doi']},publication_type=r['document_type'],**{k:r[k] for k in ['volume','issue','pages','publisher']})
        row.update(source_record_ref='literature/metadata/corpus_extended.csv#'+pid,
            representative_record_id=r['representative_record_id'],original_source_record_ids_json=r['source_record_ids_json'],
            source_record_sha256=hashlib.sha256(json.dumps(r,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest())
        projection.append(row)
    verification=[]
    # These are local-PDF facts, not values taken from the historical external snapshot.
    article_ids={'LC0034':'11794','LC0075':'39','LC0291':'111458','LC0061':'132809','LC0152':'126199','LC0278':'111682','LC0299':'107525'}
    # Confirm identifiers in the PDF text before admitting them; uncertain ones are omitted.
    for pid in PRIORITY_IDS:
        r=byid[pid];v=retrieval.get(pid) or pilot[pid]
        filename=v.get('full_text_filename') or v['relative_path'];p=source_root/filename
        assert p.is_file() and p.resolve().is_relative_to((source_root/'literature/papers').resolve())
        sha=checked_pdf(p,v.get('full_text_sha256') or v.get('pdf_sha256'),pid)
        text=subprocess.check_output(['pdftotext','-f','1','-l','2','-raw',str(p),'-'],text=True)
        flags=dict(title=normalized(r['title']) in normalized(text),authors=all(normalized(a.split(',')[0]) in normalized(text) for a in r['authors'].split(' and ')),doi=normalized(r['doi']) in normalized(text),year=r['year'] in text)
        assert flags['title'] and flags['authors'] and flags['doi'],('LOCAL_PDF_IDENTITY_REQUIRES_REVIEW',pid,flags)
        overrides={};notes=[];status='LOCAL_METADATA_AND_PDF_IDENTITY_VERIFIED';venue_status='LOCAL_METADATA_RECORDED_PDF_CONTEXT_CHECKED'
        if pid in article_ids or r['venue']=='Proceedings of the ACM on Programming Languages' or pid=='LC0040':
            if r['venue']=='Proceedings of the ACM on Programming Languages' or pid=='LC0040':
                # ACM Article N is explicitly labeled; a coincidental integer is insufficient.
                match=re.search(r'Article\s+(\d+)',text)
                if match:overrides['article_number']=match[1]
            elif article_ids[pid] in text:overrides['article_number']=article_ids[pid]
        pagecount=re.search(r'(\d+)\s+pages\.',text)
        if pagecount and overrides.get('article_number'):overrides['numpages']=pagecount[1]
        if pid=='LC0060':
            assert 'Fernando Betanzo Sánchez' in unicodedata.normalize('NFC',text)
            notes.append('Local metadata and PDF p. 1 agree on the accented surname Sánchez; supersedes the prior malformed external author field.')
        if pid=='LC0075':notes.append('Local PDF p. 1 identifies Automated Software Engineering (2026) 33:39; retain recorded 2026 year. An original alternate metadata record gives 2025; it is not substituted for the issue year.')
        if pid=='LC0019':notes.append('Local PDF is Corrected Version of Record V.1.1, published April 15, 2025; retain NSAD 2024 bibliographic identity and year, as recorded in the existing pilot identity mapping.')
        if pid=='LC0161':
            terminal=subprocess.check_output(['pdftotext','-f','27','-l','28','-raw',str(p),'-'],text=True)
            assert '271' in terminal
            venue_status='UNRESOLVED_CONTAINER';status='LOCAL_IDENTITY_VERIFIED_CONTAINER_UNRESOLVED'
            notes.append('Local metadata records book title Quantum Computing and pp. 245-271. PDF pp. 1 and 27 confirm the chapter and printed endpoint 271; p. 28 is blank. The chapter PDF does not establish the book title or publication year. Retain metadata year 2024; omit disputed booktitle and generic volume from BibTeX. Prior external container/page fields are not authoritative.')
        if not flags['year']:notes.append('Publication year is supported by the local bibliographic record, not by the inspected PDF opening pages.')
        verification.append(dict(paper_id=pid,status=status,venue_status=venue_status,pdf_sha256=sha,
            private_pdf_reference='sha256:'+sha,bibliographic_locator='PDF pp. 1-2'+('; terminal p. 27, blank p. 28' if pid=='LC0161' else ''),
            local_metadata_match=flags,bibliographic_overrides=overrides,
            claim_support_locator='PDF pp. 1-2, abstract/introduction',
            claim_support_basis='LOCAL_PASSAGE_SCOPE_CHECK; broad section-1/2 examples only; no new scientific classification',notes=' '.join(notes)))
    # No writes occur until all 24 identity and historical PDF-hash checks have passed.
    out=root/'data/bibliography';out.mkdir(parents=True,exist_ok=True)
    (out/'local_source_records.csv').write_text(csvtext(projection),encoding='utf-8')
    provenance=dict(source_policy='OFFLINE_FIRST_READ_ONLY',original_metadata_reference='literature/metadata/corpus_extended.csv',original_metadata_sha256=digest(metadata),original_metadata_records=343,selected_projection_records=243,private_pdf_files_copied=0,external_source_queries=0,records=verification)
    (out/'local_verification.json').write_text(json.dumps(provenance,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
    reproduce(root)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--source-root',required=True,type=Path);args=parser.parse_args();run(args.source_root)
