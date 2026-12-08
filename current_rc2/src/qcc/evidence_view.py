"""Versioned MorphQ++ evidence projection, consolidated-v1. Historical inputs are read-only.

No external packages, original PDF texts, network, inference or source writes.
All public display labels are supplied by presentation code, separately from IDs.
"""
from pathlib import Path
from collections import Counter,defaultdict
import argparse,csv,hashlib,io,json

def csvbytes(rows,fields=None):
    stream=io.StringIO(newline='')
    writer=csv.DictWriter(stream,fieldnames=fields or list(rows[0]))
    writer.writeheader();writer.writerows(rows)
    return stream.getvalue().encode()

def jsonbytes(value):return (json.dumps(value,sort_keys=True,indent=2)+'\n').encode()
INPUTS={'data/bibliography/publications.csv','data/items.csv','data/scopes.csv','data/memberships.csv',
        'taxonomies/categories.csv','data/authorities.csv','data/provenance/input_hashes.json','data/provenance/reference_totals.json'}

def build_view(root,relation):
    root=Path(root)
    assert relation['activation_authorized'] is True and relation['status']=='AUTHOR_AUTHORIZED_PHASE_3_4_SCENARIO_A','ACTIVATION_AUTHORITY_REQUIRED'
    assert relation['canonical']=='LC0173' and relation['alternative']=='LC0174','ONLY_AUTHORIZED_PAIR'
    assert relation['excluded_records']==[] and relation['selection_changed'] is False,'NO_ELIGIBILITY_CHANGE'
    assert relation['item_suffixes']==['RQ1-001','RQ2-001','RQ2-002','RQ4-001'],'EXACT_FOUR_PAIRS'
    assert set(relation['frozen_input_sha256'])==INPUTS,'COMPLETE_FROZEN_INPUT_SCOPE'
    for name,expected in relation['frozen_input_sha256'].items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==expected,('FROZEN_INPUT_CHANGED',name)
    def read(name):return list(csv.DictReader((root/name).open()))
    bibliography=read('data/bibliography/publications.csv')
    original={k:read('data/'+k+'.csv') for k in ['items','scopes','memberships']}
    categories=read('taxonomies/categories.csv')
    assert (len(bibliography),len(original['items']),len(original['scopes']),len(original['memberships']),len(categories))==(243,1558,5506,3707,86)
    assert all(r['selected_publication']=='YES' for r in bibliography)
    canonical,alternative='LC0173','LC0174'
    expected={alternative+'-'+s for s in relation['item_suffixes']}
    assert {r['item_id'] for r in original['items'] if r['paper_id']==alternative}==expected
    itemmap={r['item_id']:r for r in original['items']}
    aliases=[]
    for row in original['items']:
        source=row['item_id'];target=source.replace(alternative,canonical,1) if source in expected else source
        counterpart=itemmap[target]
        assert row['rq']==counterpart['rq']
        if source in expected:assert row['evidence_locator']==counterpart['evidence_locator']
        aliases.append(dict(original_item_id=source,representative_item_id=target,original_paper_id=row['paper_id'],
                            evidence_group_representative=counterpart['paper_id'],counted_as_representative=source==target,
                            original_source_row_sha256=row['source_row_sha256']))
    # Exact original canonical rows only. Never remap the alternative's categories.
    view={k:[r for r in rr if r['paper_id']!=alternative] for k,rr in original.items()}
    groups=defaultdict(list)
    for b in bibliography:groups[canonical if b['paper_id']==alternative else b['paper_id']].append(b)
    group_rows=[];bibmap=[]
    for representative,records in groups.items():
        b=next(r for r in records if r['paper_id']==representative)
        group_rows.append(dict(representative_paper_id=representative,manifestations_json=json.dumps([r['paper_id'] for r in records]),
             analytical=b['analytical_publication'],has_items=b['has_normalized_rq_items'],independent_study_asserted=False))
        bibmap.extend(dict(paper_id=r['paper_id'],representative_paper_id=representative,selected=r['selected_publication'],
                           doi=r['doi'],role='alternative manifestation' if r['paper_id']==alternative else 'representative') for r in records)
    coverage=[];axis_rows=[];support=[];cells=defaultdict(list)
    per_item=defaultdict(dict)
    for m in view['memberships']:
        if m['rq']=='RQ2':
            assert m['axis'] not in per_item[m['item_id']],'NO_NEW_MULTIPLE_RQ2_AXIS'
            per_item[m['item_id']][m['axis']]=m['category_id']
    catmap={c['category_id']:c for c in categories}
    for item,d in per_item.items():
        if 'technique_family' in d and 'analysis_mode' in d:cells[d['technique_family'],d['analysis_mode']].append(item)
    bubble=[]
    for (family,mode),ids in sorted(cells.items(),key=lambda kv:(kv[0][1],kv[0][0])):
        representatives=sorted({itemmap[i]['paper_id'] for i in ids})
        bubble.append(dict(analysis_mode=mode,analysis_mode_label=catmap[mode]['category_name'],technique_family=family,
          technique_family_label=catmap[family]['category_name'],distinct_evidence_groups=len(representatives),source_items=len(ids),
          item_ids_json=json.dumps(sorted(ids)),evidence_group_ids_json=json.dumps(representatives)))
    for rq in ['RQ1','RQ2','RQ3','RQ4','RQ5']:
        ii=[r for r in view['items'] if r['rq']==rq];ss=[r for r in view['scopes'] if r['rq']==rq];mm=[r for r in view['memberships'] if r['rq']==rq]
        states=Counter(r['scientific_state'] for r in ss)
        coverage.append(dict(rq=rq,evidence_groups=len({r['paper_id'] for r in ii}),items=len(ii),scopes=len(ss),
             resolved=states['APPROVED_POSITIVE']+states['APPROVED_SCOPED_NONPOSITIVE'],positive_scopes=states['APPROVED_POSITIVE'],
             scoped_nonpositive=states['APPROVED_SCOPED_NONPOSITIVE'],incomplete=states['INCOMPLETE'],context=states['CONTEXT_PROPOSAL_UNAPPLIED'],memberships=len(mm)))
        for axis in sorted({s['axis'] for s in ss}):
            aa=[s for s in ss if s['axis']==axis];states=Counter(s['scientific_state'] for s in aa)
            axis_rows.append(dict(rq=rq,axis=axis,scopes=len(aa),resolved=states['APPROVED_POSITIVE']+states['APPROVED_SCOPED_NONPOSITIVE'],
                 positive=states['APPROVED_POSITIVE'],nonpositive=states['APPROVED_SCOPED_NONPOSITIVE'],incomplete=states['INCOMPLETE'],context=states['CONTEXT_PROPOSAL_UNAPPLIED']))
        for c in [c for c in categories if c['rq']==rq]:
            cc=[m for m in mm if m['category_id']==c['category_id']]
            support.append(dict(**c,memberships=len(cc),unique_items=len({r['item_id'] for r in cc}),
                 evidence_groups=len({r['paper_id'] for r in cc}),item_denominator=len(ii),group_denominator=coverage[-1]['evidence_groups']))
    summary=dict(status='PASS_CONSOLIDATED_VIEW_V1',activation_authorized=True,
         bibliographic_selected=243,bibliographic_analytical=242,bibliographic_item_bearing=240,
         selected_evidence_groups=len(group_rows),analytical_evidence_groups=sum(r['analytical']=='YES' for r in group_rows),
         item_bearing_evidence_groups=sum(r['has_items']=='YES' for r in group_rows),items=len(view['items']),scopes=len(view['scopes']),
         memberships=len(view['memberships']),categories=len(categories),figure4_cells=len(bubble),figure4_items=sum(r['source_items'] for r in bubble),
         figure4_evidence_group_union=len({p for c in bubble for p in json.loads(c['evidence_group_ids_json'])}),
         independence_of_other_groups='NOT_ASSERTED',selection_decisions_changed=0,classification_transfers=0,category_changes=0)
    assert [summary[k] for k in ['selected_evidence_groups','items','scopes','memberships','categories','figure4_cells','figure4_items']]==[242,1554,5492,3700,86,28,381]
    scope_map={s['scope_id']:s for s in original['scopes']};scope_compare=[]
    for source in original['scopes']:
        if source['paper_id']!=alternative:continue
        target=scope_map[source['scope_id'].replace(alternative,canonical,1)]
        scope_compare.append(dict(alternative_scope=source['scope_id'],representative_scope=target['scope_id'],
            alternative_state=source['scientific_state'],representative_state=target['scientific_state'],
            alternative_approved_set=source['approved_set_json'],representative_approved_set=target['approved_set_json'],
            alternative_authority=source['authority_id'],representative_authority=target['authority_id'],memberships_transferred=False))
    outputs={k+'.csv':csvbytes(v) for k,v in view.items()}
    outputs.update({'bibliographic_records.csv':(root/'data/bibliography/publications.csv').read_bytes(),
         'categories.csv':(root/'taxonomies/categories.csv').read_bytes(),'bibliographic_to_evidence.csv':csvbytes(bibmap),
         'evidence_groups.csv':csvbytes(group_rows),'item_correspondence.csv':csvbytes(aliases),
         'scope_correspondence.csv':csvbytes(scope_compare),'coverage.csv':csvbytes(coverage),'axis_coverage.csv':csvbytes(axis_rows),
         'category_support.csv':csvbytes(support),'figure4.csv':csvbytes(bubble),'summary.json':jsonbytes(summary)})
    return outputs

def bubble_payload(root,relation):
    out=build_view(root,relation)
    cells=list(csv.DictReader(io.StringIO(out['figure4.csv'].decode())))
    return dict(cells=cells,joint_items=381,observed_cells=28,total_items=449,excluded_items=68)

def load_relation(root):return json.loads((Path(root)/'config/morphq_manifestations.json').read_text())

def level_payload(root,relation):
    data=build_view(root,relation)
    members=list(csv.DictReader(io.StringIO(data['memberships.csv'].decode())))
    scopes=list(csv.DictReader(io.StringIO(data['scopes.csv'].decode())))
    levels=[]
    for cid,label in [('SYN-RQ2-C0021','Unit'),('SYN-RQ2-C0022','Integration'),('SYN-RQ2-C0023','System')]:
        mm=[m for m in members if m['rq']=='RQ2' and m['axis']=='test_level' and m['category_id']==cid]
        levels.append(dict(label=label,category_id=cid,items=len({m['item_id'] for m in mm}),
                           evidence_groups=len({m['paper_id'] for m in mm}),item_ids=sorted({m['item_id'] for m in mm}),
                           evidence_group_ids=sorted({m['paper_id'] for m in mm})))
    assert [r['items'] for r in levels]==[16,8,6]
    return dict(levels=levels,positive_items=30,evidence_group_union=21,full_items=449,full_evidence_groups=181,
                scoped_nonpositive=sum(r['rq']=='RQ2' and r['axis']=='test_level' and r['scientific_state']=='APPROVED_SCOPED_NONPOSITIVE' for r in scopes),
                family_level='NOT_MAPPED')

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--root',type=Path,required=True);ap.add_argument('--relation',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();root=args.root.resolve();out=args.output.resolve()
    assert out==root/'results/consolidated/v1' or out.is_relative_to(root/'.cache/consolidated_v1'),'VERSIONED_OUTPUT_ONLY'
    data=build_view(root,json.loads(args.relation.read_text()));out.mkdir(parents=True,exist_ok=True)
    for name,b in data.items():(out/name).write_bytes(b)
    manifest={n:hashlib.sha256(b).hexdigest() for n,b in data.items()}
    (out/'manifest.json').write_bytes(jsonbytes(manifest))
    print(data['summary.json'].decode())

if __name__=='__main__':main()
