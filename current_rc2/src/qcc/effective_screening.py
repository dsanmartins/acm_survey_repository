"""Additive LC0297/E8 effective screening; historical authorities stay immutable.

--generate writes only the three explicitly derived files. --check/validate is
strictly read-only. Normal operation needs public repository inputs only.
"""
from pathlib import Path
import argparse,collections,csv,hashlib,io,json,subprocess
from .pipeline import ROOT,jsonbytes,csvbytes
from .figure_data import selection_payload as historical_selection_payload,SELECTION_INPUTS as HISTORICAL_SELECTION_INPUTS
from .workspace_integrity import historical_path,validate_current
BUNDLE='docs/methodology/addenda/QCC-FT-1.1-ADD-01'
EFFECTIVE='results/effective_screening/fulltext_effective_256.csv'
STATISTICS='results/effective_screening/study_selection_statistics.json'
PROVENANCE='results/effective_screening/provenance.json'
AUTHORITIES=[BUNDLE+'/'+n for n in ['addendum.md','LC0297_resolution.json','historical_evidence.json','FT_I2_NO_precedence_review.json','original_authority_verification.json','protected_before.json','authority_manifest.json']]
SELECTION_INPUTS=HISTORICAL_SELECTION_INPUTS+AUTHORITIES+[EFFECTIVE,STATISTICS,PROVENANCE,'src/qcc/effective_screening.py']
EXPECTED_EVENT=dict(event_id='LC0297-E8-RESOLUTION-001',paper_id='LC0297',historical_decision='UNCERTAIN',effective_decision='EXCLUDE',primary_exclusion_code='E8',secondary_exclusion_codes='',basis='FT-I2=NO / category NONE',authority='RESEARCHER_AUTHORIZED',amendment='QCC-FT-1.1-ADD-01',historical_screening_date='2026-10-09',historical_source_layer='BATCH_04_FINAL',new_source_assessment_performed=False)

def digest(raw):return hashlib.sha256(raw).hexdigest()
def load(root,name):return json.loads((root/name).read_text())
def readrows(root,name):
 with (root/name).open(encoding='utf-8-sig',newline='') as stream:return list(csv.DictReader(stream))
def row_digest(row):return digest(json.dumps(row,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())

def pinned(root,name,expected,size=None):
    p=historical_path(root,name);raw=p.read_bytes();actual=digest(raw)
    if actual!=expected:
        stat=p.stat();direct=subprocess.run(['dd','if='+str(p),'iflag=direct','bs=4096','status=none'],capture_output=True)
        info=dict(file=name,buffered=actual,authoritative=expected,size=stat.st_size,device=stat.st_dev,inode=stat.st_ino,mtime_ns=stat.st_mtime_ns,ctime_ns=stat.st_ctime_ns)
        if direct.returncode:raise AssertionError(('PROTECTED_DIRECT_IO_UNAVAILABLE_STOP',info,direct.stderr.decode(errors='replace')))
        info['direct']=digest(direct.stdout)
        kind=('BUFFERED_DIRECT_IO_DIVERGENCE' if info['direct']==expected else 'PROTECTED_FILE_READ_PATH_INTEGRITY_UNRESOLVED') if actual!=info['direct'] else 'POSSIBLE_PERSISTENT_CONTENT_CHANGE'
        raise AssertionError((kind,info,'STOP; no repair authorized'))
    if size is not None:assert len(raw)==size,('PROTECTED_SIZE_CHANGED',name)
    return raw

def check_authorities(root=ROOT):
    validate_current(root)
    manifest=load(root,BUNDLE+'/authority_manifest.json')
    for name,h in manifest.items():pinned(root,BUNDLE+'/'+name,h)
    before=load(root,BUNDLE+'/protected_before.json')
    for name,identity in before.items():pinned(root,name,identity['sha256'],identity['size'])
    event=load(root,BUNDLE+'/LC0297_resolution.json');snapshot=load(root,BUNDLE+'/historical_evidence.json')
    assert event['amendment_sha256']==digest((root/BUNDLE/'addendum.md').read_bytes())
    assert event['evidence_snapshot_sha256']==digest((root/BUNDLE/'historical_evidence.json').read_bytes())
    assert event['recorded_at_utc'].startswith('2026-11-05T'), 'RESOLUTION_RECORDING_DATE_DRIFT'
    assert event['recorded_at_utc'][:10]>event['historical_screening_date']
    historical=readrows(root,'docs/methodology/records/fulltext.csv')
    original=next(r for r in historical if r['paper_id']=='LC0297')
    assert row_digest(original)==event['historical_public_row_sha256']
    source=snapshot['historical_record']
    assert all(source[k]==v for k,v in original.items()), 'HISTORICAL_PROJECTION_MISMATCH'
    assert source['full_text_status']=='AVAILABLE' and source['evidence_ft_i2'] and source['uncertainty_reason']
    assert 'pp. 6' in source['evidence_ft_i2'] and source['ft_i2_categories_detail']==''
    assert 'None of the frozen E1-E7' in source['uncertainty_reason']
    lineage=load(root,'docs/methodology/SOURCE_LINEAGE.json')
    entry=next(r for r in lineage['imports'] if r['public_file']=='records/fulltext.csv')
    assert entry['source_sha256'][snapshot['source_file']]==snapshot['source_sha256']
    comparators=load(root,BUNDLE+'/FT_I2_NO_precedence_review.json')['comparators']
    byid={r['paper_id']:r for r in historical}
    assert {r['paper_id']:r['ft_primary_exclusion_code'] for r in comparators}=={'LC0030':'E3','LC0156':'E3','LC0186':'E4','LC0282':'E6','LC0314':'E3'}
    assert {r['paper_id'] for r in historical if r['ft_i2']=='NO' and r['paper_id']!='LC0297'}=={r['paper_id'] for r in comparators}
    for row in comparators:
        assert all(byid[row['paper_id']][k]==row[k] for k in ['ft_decision','ft_primary_exclusion_code','ft_i1','ft_i2','ft_i2_category','ft_i3'])
    return historical,event

def derive(historical,event):
    """Apply the one exact authorized event; no generic automatic reclassification."""
    assert all(event.get(k)==v for k,v in EXPECTED_EVENT.items()), 'UNAUTHORIZED_RESOLUTION_EVENT'
    assert len(historical)==len({r['paper_id'] for r in historical})==256
    assert event['historical_public_row_sha256']==row_digest(next(r for r in historical if r['paper_id']=='LC0297'))
    effective=[]
    for original in historical:
        row=dict(original)
        row.update(historical_ft_decision=original['ft_decision'],effective_resolution_id='',effective_amendment='',effective_authority='',resolution_recorded_at_utc='')
        if row['paper_id']=='LC0297':
            assert (row['ft_decision'],row['ft_primary_exclusion_code'],row['ft_secondary_exclusion_codes'],row['ft_i1'],row['ft_i2'],row['ft_i2_category'],row['ft_i3'])==('UNCERTAIN','','','YES','NO','NONE','YES')
            row.update(ft_decision='EXCLUDE',ft_primary_exclusion_code='E8',effective_resolution_id=event['event_id'],effective_amendment=event['amendment'],effective_authority=event['authority'],resolution_recorded_at_utc=event['recorded_at_utc'])
        effective.append(row)
    return effective

def material(root=ROOT):
    historical,event=check_authorities(root);effective=derive(historical,event)
    summary={decision:sum(r['ft_decision']==decision for r in effective) for decision in ['INCLUDE','EXCLUDE','UNCERTAIN','']}
    assert summary=={'INCLUDE':243,'EXCLUDE':10,'UNCERTAIN':0,'':3}
    differences=[]
    for old,new in zip(historical,effective):
        diff={k for k in old if old[k]!=new[k]}
        if diff:differences.append((old['paper_id'],sorted(diff)))
        assert bool(new['ft_primary_exclusion_code'])==(new['ft_decision']=='EXCLUDE')
        if new['ft_decision']=='EXCLUDE':assert new['ft_primary_exclusion_code'] in {'E'+str(i) for i in range(1,9)}
    assert differences==[('LC0297',['ft_decision','ft_primary_exclusion_code'])],differences
    main=[r for r in effective if r['final_source_layer'].startswith('BATCH_')]
    assert len(main)==241 and collections.Counter(r['ft_decision'] for r in main)=={'INCLUDE':234,'EXCLUDE':7}
    pilot=[r for r in effective if r['final_source_layer']=='PILOT_RECONCILIATION']
    assert collections.Counter(r['ft_decision'] for r in pilot)=={'INCLUDE':9,'EXCLUDE':3}
    old_selected={r['paper_id'] for r in historical if r['ft_decision']=='INCLUDE'}
    selected={r['paper_id'] for r in effective if r['ft_decision']=='INCLUDE'}
    assert selected==old_selected and len(selected)==243
    authority=load(root,BUNDLE+'/original_authority_verification.json')
    assert selected==set(authority['original_extraction_worklist']['selected_ids'])
    bridge=readrows(root,'docs/methodology/records/selection_inventory_bridge.csv')
    assert selected=={r['paper_id'] for r in bridge}
    inventory={r['paper_id'] for r in readrows(root,'data/publications.csv')}
    items={r['paper_id'] for r in readrows(root,'data/items.csv')}
    assert (len(inventory),len(items))==(242,240) and selected-inventory=={'LC0193'} and inventory-items=={'LC0234','LC0299'}
    assert not inventory-selected and not items-inventory and 'LC0297' not in selected|inventory|items
    for name in ['data/items.csv','data/scopes.csv','data/memberships.csv','data/rq5_item_references.csv','data/claim_links.csv','data/bibliography/publications.csv']:
        assert 'LC0297' not in json.dumps(readrows(root,name)),('LC0297_IN_ACCEPTED_SCIENTIFIC_DATA',name)
    ta=readrows(root,'docs/methodology/records/title_abstract.csv')
    assert {r['paper_id'] for r in effective}=={r['paper_id'] for r in ta if r['final_ta_decision']!='EXCLUDE'}
    assert collections.Counter(r['final_ta_decision'] for r in ta)=={'INCLUDE':255,'EXCLUDE':87,'UNCERTAIN':1}
    stats=historical_selection_payload()
    stats['historical_ft']=dict(stats['ft']);stats['ft']={k:summary[k] for k in ['INCLUDE','EXCLUDE','UNCERTAIN']};stats['ft']['NO_DECISION']=summary['']
    stats.update(screening_authority='RESEARCHER_AUTHORIZED_EFFECTIVE_LAYER',amendment=event['amendment'],resolution_event_id=event['event_id'],resolution_paper_id='LC0297',resolution_exclusion_code='E8',main_ft=dict(INCLUDE=234,EXCLUDE=7,UNCERTAIN=0))
    outputs={EFFECTIVE:csvbytes(effective),STATISTICS:jsonbytes(stats)}
    inputs=['docs/methodology/records/fulltext.csv','docs/methodology/SHA256_MANIFEST.json','docs/methodology/records/title_abstract.csv','docs/methodology/records/selection_inventory_bridge.csv','data/publications.csv','data/items.csv',*AUTHORITIES,'src/qcc/effective_screening.py','src/qcc/pipeline.py','src/qcc/figure_data.py','src/qcc/manuscript_figures.py','src/qcc/methodology.py']
    # Replay the historical materialization's code identity, not a claim that
    # today's executable is the old code. validate_current() separately checks
    # the running derived validator and documentary transition manifest.
    provenance=dict(status='PASS',amendment=event['amendment'],resolution_event_id=event['event_id'],recorded_at_utc=event['recorded_at_utc'],inputs={n:digest(historical_path(root,n).read_bytes()) for n in inputs},outputs={n:digest(content) for n,content in outputs.items()},historical=dict(INCLUDE=243,EXCLUDE=9,UNCERTAIN=1,retrieval_identity_exceptions=3),effective=dict(INCLUDE=243,EXCLUDE=10,UNCERTAIN=0,retrieval_identity_exceptions=3,total=256),main_ft=dict(INCLUDE=234,EXCLUDE=7,UNCERTAIN=0,total=241),selected_publications=243,analytical_publications=242,item_bearing_publications=240,changed_original_cells=differences,unrelated_original_records_exact=255,unrelated_rows_sha256_before=digest(jsonbytes([r for r in historical if r['paper_id']!='LC0297'])),unrelated_rows_sha256_after=digest(jsonbytes([{k:r[k] for k in historical[0]} for r in effective if r['paper_id']!='LC0297'])),LC0297_in_accepted_scientific_data=False,new_screening=False,RQ_scientific_mutations=0,pending_pairing_proposals=58)
    outputs[PROVENANCE]=jsonbytes(provenance)
    return outputs,provenance

def validate(root=ROOT):
    """Read-only: compare reproducible materialization and all protected pre-state pins."""
    outputs,provenance=material(root)
    for name,expected in outputs.items():pinned(root,name,digest(expected),len(expected))
    return {k:provenance[k] for k in ['status','historical','effective','main_ft','selected_publications','analytical_publications','item_bearing_publications','unrelated_original_records_exact','LC0297_in_accepted_scientific_data','RQ_scientific_mutations']}

def selection_payload():
    validate(ROOT)
    return load(ROOT,STATISTICS)

def generate(root=ROOT):
    # Once sealed, a mismatch must stop before any attempted regeneration/repair.
    seal=root/'results/effective_screening/artifact_hashes.json'
    if seal.exists():
        identities=json.loads(seal.read_text())['artifacts']
        for name in [EFFECTIVE,STATISTICS,PROVENANCE]:
            if (root/name).exists():pinned(root,name,identities[name]['sha256'],identities[name]['size'])
    outputs,_=material(root)
    for name,content in outputs.items():
        p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(content)
    return validate(root)

def main():
    parser=argparse.ArgumentParser(description=__doc__);group=parser.add_mutually_exclusive_group()
    group.add_argument('--generate',action='store_true');group.add_argument('--check',action='store_true');args=parser.parse_args()
    print(json.dumps(generate() if args.generate else validate(),sort_keys=True))
if __name__=='__main__':main()
