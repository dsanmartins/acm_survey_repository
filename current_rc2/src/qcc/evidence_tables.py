"""Reader-facing tables generated from consolidated-v1, preserving historical classifications."""
import csv,io,json
def rows(data,name):return list(csv.DictReader(io.StringIO(data[name].decode())))
def tex(s):
    return ''.join({'&':r'\&','_':r'\_','%':r'\%','#':r'\#'}.get(c,c) for c in str(s))
SPECS=[('rq1_phenomena','RQ1',['phenomenon_family','evidence_nature'],'Reported quality phenomena and evidence provenance','tab:rq1-phenomena'),
 ('rq2_distribution','RQ2',['technique_family','analysis_mode','test_level'],'Technique families, analysis modes, and test levels','tab:rq2-distribution'),
 ('rq3_representations','RQ3',['representation_family','representation_role'],'Representation families and roles','tab:rq3-representations'),
 ('rq4_conditions','RQ4',['constraint_content_domain','constraint_form_role','checkability_status'],'Validation conditions and reported checkability','tab:rq4-conditions'),
 ('rq5_candidates','RQ5',['candidate_provenance','operationalization_requirements','operationalization_pairing_provenance'],'Model-level checking candidates and information requirements','tab:rq5-candidates')]
LABELS={'phenomenon_family':'Phenomenon family','evidence_nature':'Evidence provenance','technique_family':'Technique family','analysis_mode':'Analysis mode','test_level':'Test level',
 'representation_family':'Representation family','representation_role':'Representation role','constraint_content_domain':'Condition content','constraint_form_role':'Formal role',
 'checkability_status':'Reported checkability','candidate_provenance':'Candidate provenance','operationalization_requirements':'Information requirements','operationalization_pairing_provenance':'Pairing provenance'}
def render(data):
    support=rows(data,'category_support.csv');coverage={r['rq']:r for r in rows(data,'coverage.csv')};axes={(r['rq'],r['axis']):r for r in rows(data,'axis_coverage.csv')}
    output={}
    for stem,rq,selected,title,label in SPECS:
        n,g=coverage[rq]['items'],coverage[rq]['evidence_groups']
        lines=[r'\begin{table}[htbp]',r'\centering\small',r'\caption{'+title+r' in the consolidated evidence.}',r'\label{'+label+'}',
          r'\begin{tabular}{>{\raggedright\arraybackslash}p{.66\linewidth}rr}',r'\toprule',r'Category & Items / $N$ & Groups / $G$ \\',r'\midrule']
        for axis in selected:
            a=axes[rq,axis]
            lines.append(r'\multicolumn{3}{l}{\emph{'+LABELS[axis]+f'; {a["resolved"]}/{a["scopes"]} classified'+r'}} \\')
            for c in sorted((c for c in support if c['rq']==rq and c['axis']==axis),key=lambda c:c['category_id']):
                name={'NR':'Not reported (NR)','NA':'Not applicable (NA)'}.get(c['category_name'], c['category_name'].replace('_',' ').capitalize() if c['category_name'].upper()==c['category_name'] else c['category_name'])
                lines.append(tex(name)+' & '+c['unique_items']+'/'+n+' & '+c['evidence_groups']+'/'+g+r' \\')
        note=(f'Counts use {n} extracted items and {g} evidence groups with items for this question. Two manifestations of the same study contribute once; both publications remain selected. '
              'Categories may overlap. A reviewed lack of category fit and an assessment awaiting resolution are different states. Remaining groups are not assumed to be independent studies.')
        if rq=='RQ5':note+=' The 58 proposed pairings remain undecided and are not counted as established relationships.'
        lines.extend([r'\bottomrule\end{tabular}',r'\par\smallskip{\footnotesize\raggedright '+note+r'\par}',r'\end{table}'])
        output['paper/tables/'+stem+'.tex']='\n'.join(lines)+'\n'
    lines=[r'\begin{table}[!htbp]',r'\centering\small',r'\caption{Evidence groups, extracted items, and classification coverage}',r'\label{tab:supp-coverage}',
      r'\begin{tabular}{@{}lrrrrrrrr@{}}',r'\toprule',r'RQ & $G$ & $I$ & Classified/all & Match & Nonmatch & Pending & Context & Memberships \\',r'\midrule']
    for rq,c in coverage.items():
        values=[rq,c['evidence_groups'],c['items'],c['resolved']+'/'+c['scopes'],c['positive_scopes'],c['scoped_nonpositive'],c['incomplete'],c['context'],c['memberships']]
        lines.append(' & '.join(values)+r' \\')
    lines.extend([r'\bottomrule\end{tabular}',r'\par\smallskip{\footnotesize\raggedright $G$: evidence groups with extracted items; $I$: extracted items. Match and nonmatch refer to reviewed classification assessments; pending denotes an unresolved assessment, and context denotes an unapplied proposal. A membership is an item--category assignment. Groups and categories overlap across questions. The bibliographic inventory retains 243 selected, 242 analytical, and 240 item-bearing records; the corresponding consolidated evidence counts are 242, 241, and 239 groups. The 58 proposed pairings remain undecided.\par}',r'\end{table}'])
    output['paper/supplements/classification_coverage.tex']='\n'.join(lines)+'\n'
    return output
