"""Bridge re-score (22 Dec 2026): three Fable raters vs the original Test #5 raters (A opus, B sonnet, C opus),
same six dossiers, same instrument (v2.5). All Claude-family. Official states by the v2.5 procedure (analyze_test4.official)
and by the v2.7 procedure (official_v27) for both panels."""
import json, statistics as st, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analyze_test4 import official, signal, spread, num, norm_state
from official_v27 import official27, signal27, passes
B='/home/claude/tt/'; SYS=['altria','conedison','rivian','boj','wbd','unilever']
def load(pat): return {r:{x['system']:x for x in json.load(open(B+pat%r))} for r in 'ABC'}
O=load('test5/raters/%s_main.json'); F=load('test5b/r%s/scores.json')
res={}
for name,M in (('orig',O),('fable',F)):
    P=dict(D=0,De=0,Phi=0,Om=0); un=0; print('==',name)
    for s in SYS:
        xs=[M[r][s] for r in 'ABC']
        D=[x['D'] for x in xs]; De=[x['Delta'] for x in xs]; Ph=[num(x['phi']) for x in xs]; Om=[x['omega_q'] for x in xs]
        P['D']+=spread(D)<=.1; P['De']+=spread(De)<=.1; P['Om']+=spread(Om)<=.1; P['Phi']+=(None not in Ph) and spread(Ph)<=.1 or all(p is None for p in Ph)
        sts=[norm_state(x['state']) for x in xs]; un+=len(set(sts))==1
        o=official(xs); o7=official27(xs)
        res[(name,s)]=dict(D=D,De=De,Ph=Ph,Om=Om,states=sts,gate=[passes(x) for x in xs],off=o['state'],set25=o['state_set'],set27=o7['state_set'],mD=o['D'],mDe=o['Delta'],mO=o['omega_q'],seals=o['seals'],gamma=o['gamma'],
              env=[x['phi_env']['category'] for x in xs],ah=[x['alpha_hat']['value'] for x in xs],s27=[signal27(o7,q) for q in 'ABC'])
        print(f"{s:9} D {D} | Δ {De} | Φ {Ph} | Ω {Om} sp {spread(Om)} | gate {res[(name,s)]['gate']} | env {res[(name,s)]['env']} α {res[(name,s)]['ah']} | {sts} | off {o['state']} set27 {o7['state_set']} s {res[(name,s)]['s27']}")
    print(' pass ≤0.10:',P,'unanimous',un,'/6 | mean Ω_Q by rater',{r:round(st.mean(M[r][s]['omega_q'] for s in SYS),3) for r in 'ABC'},
          '| mean D',{r:round(st.mean(M[r][s]['D'] for s in SYS),3) for r in 'ABC'},'| mean Δ',{r:round(st.mean(M[r][s]['Delta'] for s in SYS),3) for r in 'ABC'})
print('\n== PANEL DIFFERENCE (fable median − original median)')
for s in SYS:
    a,b=res[('orig',s)],res[('fable',s)]
    print(f"{s:9} D {b['mD']-a['mD']:+.3f} Δ {b['mDe']-a['mDe']:+.3f} Ω_Q {b['mO']-a['mO']:+.3f} | seals orig {a['seals']} fable {b['seals']} | state {a['off']} -> {b['off']} | set27 same: {a['set27']==b['set27']} | signals {a['s27']} -> {b['s27']}")
print('mean shift D',round(st.mean(res[('fable',s)]['mD']-res[('orig',s)]['mD'] for s in SYS),3),'Δ',round(st.mean(res[('fable',s)]['mDe']-res[('orig',s)]['mDe'] for s in SYS),3),'Ω_Q',round(st.mean(res[('fable',s)]['mO']-res[('orig',s)]['mO'] for s in SYS),3))
import math
def sd(M,f): return math.sqrt(st.mean(st.variance([f(M[r][s]) for r in 'ABC']) for s in SYS))
for nm,f in (('D',lambda x:x['D']),('Δ',lambda x:x['Delta']),('Ω_Q',lambda x:x['omega_q'])): print('within-panel SD',nm,'orig',round(sd(O,f),3),'fable',round(sd(F,f),3))
allF=[F[r][s] for r in 'ABC' for s in SYS]; allO=[O[r][s] for r in 'ABC' for s in SYS]
near=lambda x:(abs(x['D']-.5)<=.0501, abs(x['Delta']-.5)<=.0501)
print('near cut-off D, Δ: orig',[sum(n[i] for n in map(near,allO)) for i in (0,1)],'fable',[sum(n[i] for n in map(near,allF)) for i in (0,1)],'of 18')
json.dump({f'{k[0]}:{k[1]}':v for k,v in res.items()},open(B+'test5b/analysis_bridge.json','w'),indent=1,default=str)
