"""Read-only RQ2 association audit and explicitly derived preview material.

No cross-item join, reclassification, category activation, or scientific decision.
Generation is explicit; validation and protected-state checks never write files.
"""
from pathlib import Path
import collections,csv,hashlib,io,json
from .pipeline import ROOT,csvbytes,jsonbytes
from .effective_screening import pinned,validate as validate_screening
BASE='results/rq2_master'
PRESERVED='RQ2/aprobados/2026-10-29_rq2_scientific_preservation_v1'
AXES={'family':'technique_family','mode':'analysis_mode','level':'test_level'}
MODE=[('STATIC','Static'),('DYNAMIC','Dynamic'),('HYBRID','Hybrid'),('FORMAL','Formal')]
LEVEL=[('UNIT_TESTING','Unit'),('INTEGRATION_TESTING','Integration'),('SYSTEM_TESTING','System')]

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(raw):return hashlib.sha256(raw).hexdigest()
def js(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False)

def verify_sources(root=ROOT):
    """Verify historical seals before any dependent derivation; no repairs."""
    validate_screening(root)
    before=json.loads((root/BASE/'protected_before.json').read_text())
    for n,d in before.items():pinned(root,n,d['sha256'],d['size'])
    manifest=json.loads((root/BASE/'source_projection_manifest.json').read_text())
    for n,h in manifest['source_files'].items():pinned(root,n,h)
    for n,h in manifest['projection_files'].items():pinned(root/BASE,n,h)
    return len(before)

def source_material(root=ROOT):
    """Rebuild sanitized projections from the sealed public/preserved sources."""
    items=[r for r in read(root/'data/items.csv') if r['rq']=='RQ2']
    scopes={(r['item_id'],r['axis']):r for r in read(root/'data/scopes.csv') if r['rq']=='RQ2'}
    raw=read(root/PRESERVED/'reusable_indexes/approved_positive_mappings.csv')
    mappings={(r['source_item_id'],r['synthesis_dimension']):r for r in raw}
    native={(r['item_id'],r['dimension']):r for r in read(root/PRESERVED/'reusable_indexes/final_scope_inventory.csv')}
    public=[r for r in read(root/'data/memberships.csv') if r['rq']=='RQ2']
    key=lambda r:(r.get('source_item_id',r.get('item_id')),r.get('synthesis_dimension',r.get('axis')),r.get('synthesis_category_id',r.get('category_id')),r['category_version'])
    assert len(raw)==len(mappings)==len(public)==864
    assert {key(r) for r in raw}=={key(r) for r in public}
    records=[]
    for item in items:
        iid=item['item_id'];mode=mappings[iid,'analysis_mode']
        record=dict(item_id=iid,paper_id=item['paper_id'],source_row_sha256=item['source_row_sha256'],evidence_locator=item['evidence_locator'],raw_analysis_mode=mode['extracted_analysis_mode'],raw_test_level=mode['extracted_test_level'],source_table=mode['source_table'],source_table_sha256=mode['source_table_sha256'])
        for prefix,axis in AXES.items():
            s=scopes[iid,axis];n=native[iid,axis];m=mappings.get((iid,axis))
            assert n['scope_status']=='RESOLVED'
            record[prefix+'_preserved_locator']=''
            if m:
                assert m['paper_id']==item['paper_id'] and m['review_status'] in {'APPROVED','APPROVED_BY_RULE'}
                assert m['source_row_sha256']==item['source_row_sha256']
                assert m['locator']==item['evidence_locator'] or m['locator'].endswith(' | '+item['evidence_locator'])
                record[prefix+'_preserved_locator']=m['locator']
                assert m['extracted_analysis_mode']==record['raw_analysis_mode'] and m['extracted_test_level']==record['raw_test_level']
                assert n['mapping_id']==m['mapping_id'] and n['category_id']==m['synthesis_category_id']
            else:assert s['scientific_state']=='APPROVED_SCOPED_NONPOSITIVE' and not n['category_id']
            record.update({prefix+'_scope_id':s['scope_id'],prefix+'_state':s['scientific_state'],prefix+'_scope_status':n['scope_status'],prefix+'_authority_id':s['authority_id'],prefix+'_mapping_id':m['mapping_id'] if m else '',prefix+'_category_id':m['synthesis_category_id'] if m else '',prefix+'_category_version':m['category_version'] if m else '',prefix+'_review_status':m['review_status'] if m else 'APPROVED_SCOPED_NONPOSITIVE',prefix+'_review_ticket':m['review_ticket_id'] if m else '',prefix+'_nonpositive_authority':n['nonpositive_authority'] if not m else ''})
        records.append(record)
    registry=[];defs=read(root/PRESERVED/'reusable_indexes/exact_taxonomy_definitions.csv')
    for c in read(root/'taxonomies/categories.csv'):
        if c['rq']!='RQ2':continue
        n=next(r for r in defs if (r['category_id'],r['category_version'])==(c['category_id'],c['category_version']))
        assert all(c[k]==n[k] for k in ['category_name','category_version','definition'])
        registry.append(dict(**c,release_state=n['release_state'],membership_state=n['membership_state'],review_status=n['review_status'],inclusion_rule=n['inclusion_rule'],exclusion_rule=n['exclusion_rule'],scope_limitations=n['scope_limitations']))
    cb=read(root/PRESERVED/'original_paths/literature/extraction/protocol/frozen/data_extraction_codebook_qcc_de_1_0.csv')
    rules=dict(rules={r['field_name']:r for r in cb if r['field_name'] in ['analysis_mode','test_level']},scope_cardinality='SINGLE_LABEL',scientific_scope_status='RESOLVED',notes='Approved membership is distinct from release state; no inactive category is promoted. Original codes and open text remain unchanged.')
    return {'source_association_snapshot.csv':csvbytes(records),'category_registry_snapshot.csv':csvbytes(registry),'source_rules.json':jsonbytes(rules)},records,registry

def derive(records,registry):
    families=[c for c in registry if c['axis']=='technique_family']
    assert len(families)==len({c['category_id'] for c in families})==15
    lookup={c['category_id']:c for c in registry}
    bycode={c['category_name']:c for c in registry if c['axis']!='technique_family'}
    assert {c['category_name'] for c in registry if c['axis']=='analysis_mode'}=={c for c,_ in MODE}
    assert {c['category_name'] for c in registry if c['axis']=='test_level'}=={c for c,_ in LEVEL}
    assert len(records)==len({r['item_id'] for r in records})==451
    allpub={r['paper_id'] for r in records};assert len(allpub)==182 and 'LC0297' not in allpub
    support=collections.defaultdict(lambda:collections.defaultdict(list))
    for r in records:
        for prefix in ['mode','level']:
            f,a=r['family_category_id'],r[prefix+'_category_id']
            if f and a:support[prefix,f,a][r['paper_id']].append(r)
    outputs={};support_rows=[];gaps=[];matrices={};marginals=[]
    for prefix,codes,filename in [('mode',MODE,'rq2_technique_analysis_mode_matrix.csv'),('level',LEVEL,'rq2_technique_test_level_matrix.csv')]:
        rows=[]
        for f in families:
            row=dict(family_id=f['category_id'],family_label=f['category_name'],family_version=f['category_version'])
            for code,label in codes:
                a=bycode[code];papers=support[prefix,f['category_id'],a['category_id']]
                # The observed zero support for levels does not establish an exhaustive joint classification.
                status='VERIFIED_OBSERVED' if prefix=='mode' else 'NOT_MAPPED'
                row[label]=len(papers) if prefix=='mode' else ''
                for pid,rr in sorted(papers.items()):
                    support_rows.append(dict(facet=prefix,family_id=f['category_id'],family_label=f['category_name'],family_version=f['category_version'],attribute_id=a['category_id'],attribute_label=label,attribute_original_label=code,attribute_version=a['category_version'],paper_id=pid,source_items_json=js(sorted(r['item_id'] for r in rr)),family_mapping_ids_json=js(sorted(r['family_mapping_id'] for r in rr)),attribute_mapping_ids_json=js(sorted(r[prefix+'_mapping_id'] for r in rr)),source_row_hashes_json=js(sorted({r['source_row_sha256'] for r in rr})),locators_json=js(sorted({r['evidence_locator'] for r in rr})),authority_ids_json=js(sorted({r['family_authority_id'] for r in rr}|{r[prefix+'_authority_id'] for r in rr})),aggregation='distinct paper_id; approved positive memberships on identical item_id'))
                if prefix=='level':gaps.append(dict(family_id=f['category_id'],family_label=f['category_name'],attribute_id=a['category_id'],attribute_label=label,status=status,observed_verified_publications=0,reported_matrix_value='',reason='No item has both an approved family membership and an approved test-level membership. Cross-item publication joins are prohibited.',required_researcher_decision='Whether a new evidence-backed relation grain/link is warranted; no current classification is changed.'))
            row.update(cell_status='VERIFIED_OBSERVED' if prefix=='mode' else 'NOT_MAPPED',aggregation='distinct paper_id per same-item association',provenance='rq2_publication_support_by_cell.csv; source_association_snapshot.csv')
            rows.append(row)
            pubs=set().union(*(set(support[prefix,f['category_id'],bycode[c]['category_id']]) for c,_ in codes))
            endpoint={r['paper_id'] for r in records if r['family_category_id']==f['category_id']}
            marginals.append(dict(facet=prefix,margin='row',category_id=f['category_id'],label=f['category_name'],joint_union_publications=len(pubs) if prefix=='mode' else '',joint_status='VERIFIED_OBSERVED' if prefix=='mode' else 'NOT_MAPPED',endpoint_publications=len(endpoint),denominator=182,denominator_population='distinct publications with RQ2 items',paper_ids_json=js(sorted(pubs)),endpoint_paper_ids_json=js(sorted(endpoint))))
        for code,label in codes:
            a=bycode[code];pubs=set().union(*(set(support[prefix,f['category_id'],a['category_id']]) for f in families))
            endpoint={r['paper_id'] for r in records if r[prefix+'_category_id']==a['category_id']}
            marginals.append(dict(facet=prefix,margin='column',category_id=a['category_id'],label=label,joint_union_publications=len(pubs) if prefix=='mode' else '',joint_status='VERIFIED_OBSERVED' if prefix=='mode' else 'NOT_MAPPED',endpoint_publications=len(endpoint),denominator=182,denominator_population='distinct publications with RQ2 items',paper_ids_json=js(sorted(pubs)),endpoint_paper_ids_json=js(sorted(endpoint))))
        matrices[prefix]=rows;outputs[filename]=csvbytes(rows)
    outputs['rq2_publication_support_by_cell.csv']=csvbytes(support_rows)
    outputs['rq2_marginal_counts.csv']=csvbytes(marginals)
    outputs['rq2_association_gaps.csv']=csvbytes(gaps)
    missing=[]
    for r in records:
        for prefix,axis in AXES.items():
            raw=r.get('raw_'+axis,'')
            rawstatus=({'NR':'UNREPORTED','NA':'NOT_APPLICABLE','NOT_APPLICABLE':'NOT_APPLICABLE','UNCLEAR':'UNKNOWN','':'MISSING'}.get(raw,'REPORTED') if prefix!='family' else 'NOT_A_RAW_ATTRIBUTE_AUDIT')
            missing.append(dict(item_id=r['item_id'],paper_id=r['paper_id'],axis=axis,raw_value=raw,raw_status=rawstatus,approved_scope_state=r[prefix+'_state'],scope_status=r[prefix+'_scope_status'],approved_category_id=r[prefix+'_category_id'],mapping_id=r[prefix+'_mapping_id'],scope_id=r[prefix+'_scope_id'],nonpositive_authority=r[prefix+'_nonpositive_authority'],family_attribute_relation=('VERIFIED_SAME_ITEM' if r['family_category_id'] and r[prefix+'_category_id'] else 'NOT_MAPPED') if prefix!='family' else 'NOT_APPLICABLE_TO_FAMILY_AXIS'))
    outputs['rq2_missingness_audit.csv']=csvbytes(missing)
    def count(predicate):
        rr=[r for r in records if predicate(r)];return dict(items=len(rr),distinct_publications=len({r['paper_id'] for r in rr}))
    summary=dict(status='BLOCKED',definitive_manuscript_integration='BLOCKED',unit='distinct bibliographic publication records, not independent studies',item_count=451,RQ2_publications=182,selected_corpus_denominator_used=False,mode_joint=count(lambda r:r['family_category_id'] and r['mode_category_id']),level_joint=count(lambda r:r['family_category_id'] and r['level_category_id']),family_classified=count(lambda r:r['family_category_id']),level_classified=count(lambda r:r['level_category_id']),level_raw_NR=count(lambda r:r['raw_test_level']=='NR'),level_positive_despite_raw_NR=count(lambda r:r['raw_test_level']=='NR' and r['level_category_id']),raw_test_level_codes=dict(sorted(collections.Counter(r['raw_test_level'] for r in records).items())),raw_mode_codes=dict(sorted(collections.Counter(r['raw_analysis_mode'] for r in records).items())),scope_states={axis:dict(collections.Counter(r[p+'_state'] for r in records)) for p,axis in AXES.items()},multiple_category_publications={axis:sum(len({r[p+'_category_id'] for r in records if r['paper_id']==pid and r[p+'_category_id']})>1 for pid in allpub) for p,axis in AXES.items()},cross_item_family_and_level_publications=len({r['paper_id'] for r in records if r['family_category_id']}&{r['paper_id'] for r in records if r['level_category_id']}),mode_positive_cells=sum(len(support['mode',f['category_id'],bycode[c]['category_id']])>0 for f in families for c,_ in MODE),mode_cell_publication_sum=len(support_rows),mode_union_publications=len({r['paper_id'] for r in support_rows}),level_not_mapped_cells=45,missingness_policy='Empty approved sets are scoped nonpositive outcomes, not raw NR/NA/UNCLEAR. Raw NR does not override approved memberships. Level matrix nulls denote missing authoritative joint links; observed verified support is separately zero.',hybrid_rule='Only explicit approved HYBRID memberships; no Static+Dynamic inference.',category_authority='Registered public projection and approved memberships; preserved historical definition release metadata is not a current activation decision. Preserved current-state note records six released and sixteen inactive categories; no category is activated.',FULL_PARTIAL_REVIEW='Native 1353 scopes are RESOLVED (FULL-equivalent); no new FULL/PARTIAL enum. Positive records are APPROVED or APPROVED_BY_RULE. Historical staging review/release metadata and finer provenance qualifications remain distinct from classification closure.')
    summary['facet_coverage']={axis:dict(positive=count(lambda r:bool(r[p+'_category_id'])),scoped_nonpositive=count(lambda r:not r[p+'_category_id'])) for p,axis in AXES.items()}
    summary['raw_attribute_status_counts']={axis:{status:dict(items=sum(r['axis']==axis and r['raw_status']==status for r in missing),distinct_publications=len({r['paper_id'] for r in missing if r['axis']==axis and r['raw_status']==status})) for status in ['REPORTED','UNREPORTED','NOT_APPLICABLE','UNKNOWN','MISSING']} for axis in ['analysis_mode','test_level']}
    assert summary['level_joint']=={'items':0,'distinct_publications':0}, 'LEVEL_RELATIONS_CHANGED_REVIEW_REQUIRED'
    outputs['audit_summary.json']=jsonbytes(summary)
    return outputs,summary

def validate_derived(outputs,records,registry):
    """Check support keys, exact sets, matrices and marginals independently."""
    rr=read_bytes(outputs['rq2_publication_support_by_cell.csv'])
    cat={r['category_id']:r for r in registry};item={r['item_id']:r for r in records}
    keys=[(r['facet'],r['family_id'],r['attribute_id'],r['paper_id']) for r in rr]
    assert len(keys)==len(set(keys))==276
    for r in rr:
        assert r['facet']=='mode' and r['family_id'] in cat and r['attribute_id'] in cat
        assert cat[r['family_id']]['category_version']==r['family_version']
        assert cat[r['attribute_id']]['category_version']==r['attribute_version']
        ids=json.loads(r['source_items_json']);assert ids and len(ids)==len(set(ids))
        for iid in ids:
            src=item[iid]
            assert (src['paper_id'],src['family_category_id'],src['mode_category_id'])==(r['paper_id'],r['family_id'],r['attribute_id'])
            assert src['family_mapping_id'] in json.loads(r['family_mapping_ids_json'])
            assert src['mode_mapping_id'] in json.loads(r['attribute_mapping_ids_json'])
            assert src['source_row_sha256'] in json.loads(r['source_row_hashes_json'])
    for prefix,codes,name in [('mode',MODE,'rq2_technique_analysis_mode_matrix.csv'),('level',LEVEL,'rq2_technique_test_level_matrix.csv')]:
        matrix=read_bytes(outputs[name]);assert len(matrix)==15
        assert len({r['family_id'] for r in matrix})==15
        for row in matrix:
            assert row['family_label']==cat[row['family_id']]['category_name']
            for code,label in codes:
                if prefix=='level':assert row[label]=='' and row['cell_status']=='NOT_MAPPED'
                else:
                    pubs={r['paper_id'] for r in rr if r['family_id']==row['family_id'] and r['attribute_original_label']==code}
                    assert int(row[label])==len(pubs)
    for m in read_bytes(outputs['rq2_marginal_counts.csv']):
        if m['facet']=='level':assert m['joint_union_publications']=='' and m['joint_status']=='NOT_MAPPED';continue
        pubs={r['paper_id'] for r in rr if r['family_id' if m['margin']=='row' else 'attribute_id']==m['category_id']}
        assert set(json.loads(m['paper_ids_json']))==pubs and int(m['joint_union_publications'])==len(pubs)
    gaps=read_bytes(outputs['rq2_association_gaps.csv']);assert len(gaps)==45
    assert all(r['reported_matrix_value']=='' and r['observed_verified_publications']=='0' for r in gaps)
    missing=read_bytes(outputs['rq2_missingness_audit.csv']);assert len(missing)==1353
    assert len({(r['item_id'],r['axis']) for r in missing})==1353

def material(root=ROOT):
    protected=verify_sources(root);projections,records,registry=source_material(root)
    for n,b in projections.items():assert (root/BASE/n).read_bytes()==b,('SANITIZED_PROJECTION_NOT_REPRODUCIBLE',n)
    outputs,summary=derive(records,registry)
    # Cross-check every observed mode cell against the approved existing figure input.
    existing=read(root/'results/rq2_bubble.csv')
    support=read_bytes(outputs['rq2_publication_support_by_cell.csv'])
    for cell in existing:
        actual={r['paper_id'] for r in support if r['family_id']==cell['technique_family'] and r['attribute_original_label']==cell['analysis_mode_label']}
        assert actual==set(json.loads(cell['paper_ids_json']))
    assert len(existing)==summary['mode_positive_cells']==28
    validate_derived(outputs,records,registry)
    checks={name:'PASS' for name in ['source_seals','effective_E8_243_10_0','selected_243_IDs_unchanged','no_LC0297','15_unique_families','exact_15x4_and_15x3_dimensions','canonical_IDs_versions_definitions','864_approved_mapping_keys','same_item_only_no_cartesian_join','distinct_paper_per_cell','support_row_foreign_keys_and_provenance','union_marginals','missingness_not_converted_to_zero','explicit_Hybrid_only','mode_agrees_existing_28_cells','sanitized_source_reproduction','protected_scientific_state']}
    checks.update(test_level_joint_associations='BLOCKED',definitive_two_panel_figure='BLOCKED',manuscript_integration='BLOCKED')
    validation=dict(status='BLOCKED',checks=checks,protected_files_verified=protected,summary=summary)
    outputs['validation.json']=jsonbytes(validation)
    return outputs,validation

def read_bytes(raw):return list(csv.DictReader(io.StringIO(raw.decode())))

def generate(root=ROOT):
    outputs,result=material(root)
    for n,b in outputs.items():(root/BASE/n).write_bytes(b)
    inputs=['data/items.csv','data/scopes.csv','data/memberships.csv','taxonomies/categories.csv','data/authorities.csv','data/provenance/input_lineage.json','data/provenance/input_hashes.json','results/rq2_bubble.csv','src/qcc/rq2_master_data.py',BASE+'/source_projection_manifest.json',BASE+'/protected_before.json']
    manifest=dict(status='BLOCKED',inputs={n:sha((root/n).read_bytes()) for n in inputs},outputs={BASE+'/'+n:sha(b) for n,b in outputs.items()},source_projections=json.loads((root/BASE/'source_projection_manifest.json').read_text()),aggregation='Within identical item_id, pair approved memberships; count distinct paper_id per cell. Marginals use unions, never sums.')
    (root/BASE/'manifest.json').write_bytes(jsonbytes(manifest));return result

def check(root=ROOT):
    outputs,result=material(root)
    for n,b in outputs.items():assert (root/BASE/n).read_bytes()==b,('DERIVED_OUTPUT_DRIFT',n)
    return result

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--generate',action='store_true');args=parser.parse_args()
    print(json.dumps(generate() if args.generate else check(),sort_keys=True,indent=2))
