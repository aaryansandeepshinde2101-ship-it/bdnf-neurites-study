"""Descriptive reanalysis. All treatment keys are panel-specific.
Only the standard library is needed for the numerical outputs.
"""
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations, product
from statistics import mean, stdev, median
from math import isfinite, isclose, sqrt
import hashlib, json, csv

ROOT = Path(__file__).resolve().parents[1]
DENSITY = ['2C','2E','2G','S2B','S2D','S2G']
CODES = {'2C':{1,3}, 'S2G':{1,3,4}, 'S2F':{1,2}, '4B':{1,3,4},
         '5G-H':{1,2,3}, '2E':{1,3,12,13}, '2G':{1,3,6,7},
         'S2B':{3,17,18,19,20}, 'S2D':{1,3,14}}
def require(ok,why):
    if not ok: raise ValueError(why)

def load(folder=ROOT/'data'):
    manifest=json.loads((folder/'manifest.json').read_text())
    require(set(manifest)==set(CODES),'Panel set')
    result={}
    for k,m in manifest.items():
        file=folder/(k+'.json')
        require(hashlib.sha256(file.read_bytes()).hexdigest()==m['json_sha256'], k+' input changed')
        header,*rows=json.loads(file.read_text())
        require(len(rows)==m['records'] and len(header)==m['columns'],k+' dimensions')
        require(set(int(r[4]) for r in rows)==CODES[k],k+' conditions')
        for i,r in enumerate(rows,2):
            require(len(r)==len(header) and int(r[2])==10*int(r[0])+int(r[1]) and
                    int(r[2]) in (11,13,14,16) and int(r[3])>=1, f'{k}:{i} IDs')
            for v in r[5:]:
                if k=='4B' and v in ('NA',None): continue
                require(isinstance(v,(float,int)) and isfinite(v) and v>=0,f'{k}:{i} invalid measurement')
        result[k]=rows
    return result

def cells(rows,index=5):
    # Batch numbers repeat across lines. No cell, well, image or ROI keys are available here.
    g=defaultdict(lambda: defaultdict(list))
    for r in rows:
        if r[index] not in ('NA',None):
            g[int(r[2]),int(r[3])][int(r[4])].append(r[index])
    return g

def summarize(g,arms=(1,3),stat=mean):
    """Within line and batch, compare arm summaries; average batches within each line."""
    contrasts={}; by_line=defaultdict(list)
    for key,groups in sorted(g.items()):
        if not all(groups.get(a) for a in arms): continue
        v=[stat(groups[a]) for a in arms]
        contrasts[key]=v
        by_line[key[0]].append(v)
    require(by_line,'No common support')
    line={i:list(map(mean,zip(*v))) for i,v in by_line.items()}
    overall=list(map(mean,zip(*line.values())))
    return contrasts,line,overall

def pool(rows,code,k=5):
    return [r[k] for r in rows if int(r[4])==code and r[k] not in (None,'NA')]
def delta(v): return v[1]-v[0]
def fnum(x): return format(x,'.12g') if isinstance(x,float) else x
def save(out,name,fields,rows):
    with (out/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        for row in rows: w.writerow([fnum(x) for x in row])

def audit(D,out):
    # Multiset, NOT set: e.g. three zeros vs two zeros can match only twice.
    def sig(r): return (int(r[2]),int(r[3]),int(r[4]),r[5])
    pairs=[]; coverage=[]; audit_rows=[]
    for p in DENSITY:
        for code in sorted(CODES[p]):
            vals=pool(D[p],code)
            coverage.append([p,code,len(vals),mean(vals),stdev(vals),median(vals)])
    for a,b in combinations(DENSITY,2):
        x,y=[Counter(map(sig,D[p])) for p in (a,b)]
        both=x & y
        pairs.append([a,b,x.total(),y.total(),both.total()])
        for (line,batch,code),n in sorted(Counter(k[:3] for k in both.elements()).items()):
            audit_rows.append([a,b,line,batch,code,n])
    # One anchor for control and 24 h. Other tables retain their source records.
    anchor=Counter(map(sig,D['2C']))
    detailed=[]; counts={}
    for panel in DENSITY[1:]:
        available=anchor.copy()
        arm=[sig(r) for r in D[panel] if int(r[4]) in (1,3)]
        counts[panel]=[len(arm),(Counter(arm)&anchor).total()]
        for j,r in enumerate(D[panel],2):
            key=sig(r)
            if key[2] not in (1,3):continue
            hit=available[key]>0
            if hit:available[key]-=1
            detailed.append([panel,j,*key,int(hit)])
    save(out,'panel_means','panel code n_rows mean sd median',coverage)
    save(out,'overlap','panel_A panel_B n_A n_B exact_matches',pairs)
    save(out,'overlap_by_group','panel_A panel_B line batch code matches',audit_rows)
    save(out,'anchor_matches','panel source_row line batch code density matched_to_2C',detailed)
    return counts

def primary(D,out):
    x=D['2C']
    g=cells(x)
    paired,lines,overall=summarize(g)
    ctr=pool(x,1); psi=pool(x,3)
    checks=[]
    for code,v,n,m,s in [(1,ctr,613,1.5,1.2),(3,psi,529,2.6,1.9)]:
        ok=len(v)==n and round(mean(v),1)==m and round(stdev(v),1)==s
        require(ok,'Figure 2C transcript check')
        checks.append(['2C',code,n,len(v),m,mean(v),s,stdev(v),'yes'])
    batch_table=[]; donor_table=[]
    for (i,b),d in sorted(g.items()):
        a=d.get(1,[]);t=d.get(3,[])
        batch_table.append([i,b,len(a),len(t),mean(a) if a else None,mean(t) if t else None,
                            mean(t)-mean(a) if t and a else None,'both' if t and a else 'unmatched'])
    save(out,'batches','line batch n_control n_24 mean_control mean_24 delta status',batch_table)
    for i,v in lines.items():
        donor_table.append([i,sum(k[0]==i for k in paired),*v,delta(v)])
    save(out,'donors','line matched_batches control h24 delta',donor_table)
    diff=[delta(t) for t in lines.values()]
    loo=[]
    for unit in ['donor','batch']:
        for omit in (lines if unit=='donor' else paired):
            sub={k:v for k,v in g.items() if (k[0] if unit=='donor' else k)!=omit}
            subpairs,sublines,est=summarize(sub)
            loo.append([unit,omit if unit=='donor' else omit[0],None if unit=='donor' else omit[1],
                        len(sublines),len(subpairs),delta(est)])
    save(out,'influence','omit_type line batch lines_left batches_left delta',loo)
    all_matched=[r for r in x if (int(r[2]),int(r[3])) in paired]
    # These answer different questions. Only the balanced donor version is primary.
    weights=[]
    for name,z in [('all_rows',x),('matched_rows',all_matched)]:
        weights.append([name,mean(pool(z,1)),mean(pool(z,3))])
    weights.extend([['equal_batch',*map(mean,zip(*paired.values()))],
                    ['equal_donor',*overall],['within_batch_median',*summarize(g,stat=median)[2]]])
    weights=[row+[row[2]-row[1]] for row in weights]
    save(out,'weights','rule control h24 delta',weights)
    # Enumerate signs, not fake data. A symmetry / resolution check, not a design p-value.
    signs=[[*s,mean(a*b for a,b in zip(s,diff))] for s in product((-1,1),repeat=len(diff))]
    save(out,'sign_reference',' '.join(['sign_'+str(i) for i in lines]+['signed_mean']),signs)
    extreme=sum(abs(r[-1])>=abs(mean(diff))-1e-12 for r in signs)
    s2=cells(D['S2G'])
    # A single control code was supplied. Match group keys, never individual segments.
    support,time_lines,across=summarize(s2,(1,3,4))
    ttable=[]
    for (i,b),v in sorted(s2.items()):
        vals=[mean(v[a]) if v.get(a) else None for a in (1,3,4)]
        ttable.append([i,b,*[len(v.get(a,[])) for a in (1,3,4)],*vals,
                       'complete' if (i,b) in support else 'incomplete'])
    save(out,'time_coverage','line batch n_control n_24 n_48 control h24 h48 coverage',ttable)
    trajectory=[]
    for level,mapping in [('batch',support),('donor',time_lines),('balanced',{'all':across})]:
        for k,v in mapping.items():
            i,b=k if level=='batch' else (k,None)
            trajectory.append([level,i,b,*v,v[1]-v[0],v[2]-v[0],v[2]-v[1]])
    save(out,'time','level line batch control h24 h48 d24 d48 d48_minus_24',trajectory)
    # Separate a change in available groups from a comparison on common support.
    common_lines=set(time_lines)
    eligible=[v for key,v in lines.items() if key in common_lines]
    restricted=list(map(mean,zip(*eligible)))
    stages=[
        ['full_24h',len(lines),len(paired),delta(overall)],
        ['same_lines_24h',len(eligible),sum(i in common_lines for i,b in paired),delta(restricted)],
        ['same_batches_24h',len(time_lines),len(support),delta(across)],
        ['same_batches_48h',len(time_lines),len(support),across[2]-across[0]]]
    save(out,'coverage_steps','step donors matched_batches delta change_from_previous',
         [r+[None if i==0 else r[-1]-stages[i-1][-1]] for i,r in enumerate(stages)])
    # Normal-model sensitivity, not an assumption-free population interval.
    require(len(lines)==4,'The t critical value below requires four donor scores')
    half=3.182446305284263*stdev(diff)/sqrt(len(lines))
    save(out,'donor_uncertainty','lines mean sd se t95_low t95_high',
         [[len(lines),mean(diff),stdev(diff),stdev(diff)/sqrt(len(lines)),mean(diff)-half,mean(diff)+half]])
    summary={'coverage_steps':stages,'mean_difference' :delta(overall),'batch_differences':[delta(t) for t in paired.values()],
        'pooled':weights[0][-1], 'primary_weights':weights, 'line_deltas':dict(zip(lines,diff)),
        'omit_line':[v[-1] for v in loo if v[0]=='donor'],
        'omit_batch':[v[-1] for v in loo if v[0]=='batch'],
        'sign_reference':[extreme,len(signs)],'sd_lines':stdev(diff),
        'time':across,'time_deltas':[delta(across),across[2]-across[0],across[2]-across[1]],
        'time_groups':[list(k) for k in support], 'pooled_time':[mean(pool(D['S2G'],j)) for j in (1,3,4)]}
    return summary,checks

def morphology(D,out,checks):
    """Orthogonal endpoints. No cross-assay row joins."""
    s=D['S2F']
    norm=[]; spot=[]
    for label,n,l,y in [('MAP2',7,5,9),('Tau',8,6,10)]:
        for i,r in enumerate(s,2):
            require(r[l]>0 and int(r[n])==r[n],'S2F count or length')
            calc=r[n]/r[l]
            require(isclose(calc,r[y],rel_tol=1e-10,abs_tol=1e-10),'S2F ratio')
            spot.append([i,r[2],r[3],r[4],label,r[n],r[l],calc,r[y],abs(calc-r[y])])
        for b in (1,2,'both'):
            z=[r for r in s if b=='both' or r[3]==b]
            avg=[mean(pool(z,a,y)) for a in (1,2)]
            length=[sum(pool(z,a,n))/sum(pool(z,a,l)) for a in (1,2)]
            norm.append([label,b,*avg,delta(avg),*length,delta(length)])
    save(out,'compartments','marker batch c_roi p_roi delta_roi c_length p_length delta_length',norm)
    save(out,'recalculated','source_row line batch code marker count length_um computed supplied abs_error',spot)
    # Exploratory endpoint: Sholl totals. Treat NA as unknown, not an observed zero.
    sh=D['4B']
    flags=[]
    for i,r in enumerate(sh,2):
        known=[v for v in r[6:11] if v not in (None,'NA')]
        require(sum(known)==r[12] and r[12]*25==r[13],'Sholl derived column')
        if len(known)<5: flags.append([i,r[2],r[3],r[4],len(known),r[12],r[13],
                                     'partial' if known else 'no_radius'])
    save(out,'sholl_flags','source_row line batch code observed_radii recorded_sum estimated_length_um status',flags)
    miss=[]; structural=[]
    for a in (1,3,4):
        z=[r for r in sh if r[4]==a]
        miss.append([a,len(z),*[len(pool(z,a,j)) for j in range(6,11)],len(pool(z,a,11)),
                     sum(not any(u not in (None,'NA') for u in r[6:11]) for r in z)])
    save(out,'sholl_coverage','code rows R1 R2 R3 R4 R5 length_field all_radii_missing',miss)
    for name,data in [('recorded',sh),('any_radius',[r for r in sh if any(v not in (None,'NA') for v in r[6:11])])]:
        for code in (1,3,4):
            v=pool(data,code,12)
            structural.append([name,code,len(v),mean(v),stdev(v),mean(pool(data,code,13))])
    save(out,'sholl_sensitivity','rule arm n intersections sample_sd calculated_um',structural)
    # Retain each marker separately. Use endpoint names from the paper.
    syn=D['5G-H']; ratios=[(7,6,13),(9,8,14),(10,5,15),(11,5,16),(12,5,17)]
    for r in syn:
        for n,l,y in ratios:
            require(r[l]>0 and isclose(r[n]/r[l],r[y],rel_tol=1e-10,abs_tol=1e-10),'Marker ratio')
    secondary=[]
    for panel,rows,indices,conditions in [('4B',[r for r in sh if r[6] not in (None,'NA')],[(6,'25um'),(7,'50um')],(1,3,4)),
                         ('5G-H',syn,[(15,'synapsin'),(16,'PSD95'),(17,'colocalized')],(1,2,3))]:
        for j,label in indices:
            gg=cells(rows,j)
            for a in conditions[1:]:
                bs,ls,avg=summarize(gg,(conditions[0],a))
                for (i,b),v in bs.items():
                    secondary.append([panel,label,a,i,b,len(gg[i,b][conditions[0]]),len(gg[i,b][a]),*v,delta(v)])
    save(out,'other_batches','panel endpoint arm line batch n_control n_arm control exposed difference',secondary)
    # Figure 4B: published means of observed intersections, at two radii.
    for j,mapping in [(6,[(1,48,4.1,2.1),(3,48,5.4,3.7),(4,35,5.5,2.4)]),
                      (7,[(1,47,2.7,1.4),(3,48,4.0,2.3),(4,34,3.9,1.8)])]:
        for arm,n,m,sd in mapping:
            v=pool(sh,arm,j)
            ok=len(v)==n and round(mean(v),1)==m and round(stdev(v),1)==sd
            checks.append(['4B_'+str((j-5)*25)+'um',arm,n,len(v),m,mean(v),sd,stdev(v),'yes' if ok else 'review'])
    exported=[[j,int(r[2]),int(r[3]),int(r[4]),r[5],r[6],r[7],r[8],r[9],r[10]] for j,r in enumerate(s,2)]
    save(out,'roi_walkthrough','source_row line batch code length_MAP2 length_Tau n_MAP2 n_Tau density_MAP2 density_Tau',exported)
    return {'s2f':norm,'compartment_ratios':len(spot),'max_error_S2F':max(i[-1] for i in spot),
            'sholl':structural,'radii_counts':miss,'marker_ratios':len(syn)*len(ratios),
            'other_summary':[[panel,endpoint,a,len(v),sum(t>0 for t in v),mean(v)] for (panel,endpoint,a),v in group_extra(secondary).items()]}

def group_extra(records):
    # Each secondary endpoint gets its own units and support. Never pool densities with intersections.
    g=defaultdict(list)
    for panel,label,a,*rest in records: g[panel,label,a].append(rest[-1])
    return g

def run(out=ROOT/'results'):
    out.mkdir(parents=True,exist_ok=True)
    D=load()
    matches=audit(D,out)
    s,checks=primary(D,out)
    s.update(morphology(D,out,checks))
    s.update({'total_source_rows':sum(map(len,D.values())),'anchor':matches})
    save(out,'published_check','endpoint arm n_target n_seen mean_target mean_seen sd_target sd_seen rounding_match',checks)
    (out/'summary.json').write_text(json.dumps(s,indent=2,allow_nan=False)+'\n')
    return s
