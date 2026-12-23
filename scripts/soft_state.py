"""Soft state membership (candidate A-040) vs the hard state/abstention rule, on all v2.4/v2.5 scorings (Tests #4, #5).
Each axis gets P(High) from its distance to the cut-off and the measured rater SD; signal = expected Direction Table sign.
All raters are Claude models. SDs are estimated on the same data: exploratory, not confirmatory."""
import json, math, itertools, statistics as st, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analyze_test4 import official, SIGN, GRID, ENV, signal, num, norm_state
B='/home/claude/tt/'
def load(p): return {x['system']: x for x in json.load(open(p))}
cells={}
for t,pat in (('T4','test3/raters4/%s.json'),('T5a','test5/raters/%s_main.json'),('T5b','test5/raters/%s_b.json'),('T5c','test5/raters/%s_c.json')):
    M={r:load(B+pat%r) for r in 'ABC'}
    for s in M['A']: cells[(t,s)]=[M[r][s] for r in 'ABC']
def psd(f, cs):
    v=[]
    for xs in cs:
        z=[f(x) for x in xs]
        if None not in z: v.append(st.variance(z))
    return math.sqrt(sum(v)/len(v))
def sds(cs): return dict(D=psd(lambda x:x['D'],cs),De=psd(lambda x:x['Delta'],cs),O=psd(lambda x:x['omega_q'],cs),
    Phi=psd(lambda x:num(x['phi']),cs))
N=lambda z:.5*(1+math.erf(z/math.sqrt(2)))
def soft(xs, sd, n_eff=1):
    """n_eff: 1 = conservative (no credit for averaging correlated raters)."""
    o=official(xs if len(xs)==3 else xs*3)
    pD=N((o['D']-.5+.0)/sd['D']); pDe=N((o['Delta']-.5)/sd['De'])
    k=sum(x['seals']['s1']['score']>=.5 and x['seals']['s2']['score']>=.5 for x in xs); pg=(k+.5)/(len(xs)+1)
    pO=pg*N((o['omega_q']-max(.5,o['gamma']))/sd['O'])
    pr=0 if o['phi'] is None else N((o['phi']-o['theta'])/math.hypot(sd['Phi'],sd['O']))
    P={GRID[k3]:(pD if k3[0] else 1-pD)*(pDe if k3[1] else 1-pDe)*(pO if k3[2] else 1-pO) for k3 in GRID}
    S=[]
    for i,q in enumerate('ABC'):
        t=0
        for s,p in P.items():
            v=SIGN[s][i]; r=1 if (q=='C' or (q=='A' and s!='Emergent')) else v
            t+=p*((1-pr)*v+pr*r)
        S.append(t)
    return P,S,pr
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); d=math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/d if d else float('nan')
if __name__=='__main__':
    sd=sds(list(cells.values())); print('within-dossier rater SD',{k:round(v,3) for k,v in sd.items()}, 'cells',len(cells))
    allx=[x for xs in cells.values() for x in xs]
    near=lambda a,c:abs(a-c)<=.0501
    print('scorings',len(allx),'within .05 of cut: D',sum(near(x['D'],.5) for x in allx),'Delta',sum(near(x['Delta'],.5) for x in allx),
      'Omega',sum(near(x['omega_q'],max(.5,x['gamma'])) for x in allx),'any',sum(near(x['D'],.5) or near(x['Delta'],.5) or near(x['omega_q'],max(.5,x['gamma'])) for x in allx))
    gs=sum(0<sum(x['mvs_pass'] for x in xs)<3 for xs in cells.values()); print('gate split cells',gs)
    print('unanimous',sum(len({norm_state(x['state']) for x in xs})==1 for xs in cells.values()),'/',len(cells))
    print('\nOFFICIAL hard vs soft')
    for c,xs in cells.items():
        o=official(xs); P,S,pr=soft(xs,sd); top=sorted(P.items(),key=lambda t:-t[1])[:3]
        print(c,o['state'],'|',[signal(o,q) for q in 'ABC'],'| soft',[round(v,2) for v in S],'| Prupt',round(pr,2),'|',[(k,round(v,2)) for k,v in top])
    print('\nRATER AGREEMENT on signal, single raters (leave-cell-out SDs)')
    H={q:[[],[]] for q in 'ABC'}; F={q:[[],[]] for q in 'ABC'}; flipH=flipF=0; n=0; absH=0; tot=0; s2h={q:0 for q in 'ABC'}; s2f={q:0 for q in 'ABC'}
    for c,xs in cells.items():
        sdl=sds([v for k,v in cells.items() if k[1]!=c[1]])
        h=[]; f=[]
        for x in xs:
            ox=official([x]*3); h.append([signal(ox,q) for q in 'ABC']); f.append(soft([x],sdl)[1])
        for i,j in itertools.permutations(range(3),2):
            for qi,q in enumerate('ABC'):
                H[q][0].append(h[i][qi]);H[q][1].append(h[j][qi]);F[q][0].append(f[i][qi]);F[q][1].append(f[j][qi])
                if i<j:
                    n+=1; flipH+=h[i][qi]*h[j][qi]<0; flipF+=(f[i][qi]*f[j][qi]<0 and min(abs(f[i][qi]),abs(f[j][qi]))>.2)
        o=official(xs); so=soft(xs,sdl)[1]
        for qi,q in enumerate('ABC'): s2h[q]+=signal(o,q)**2; s2f[q]+=so[qi]**2
    for q in 'ABC': print(q,'r hard',round(corr(*H[q]),2),'r soft',round(corr(*F[q]),2),'| mean s^2 hard',round(s2h[q]/len(cells),2),'soft',round(s2f[q]/len(cells),2))
    print('sign flips hard',flipH,'/',n,'; soft with both |s|>.2',flipF)
    ph=[(num(x['phi']),x['theta'],c) for c,xs in cells.items() for x in xs if num(x['phi']) is not None and x['rupture_flag'] is not None]
    print('\nFlux: n',len(ph),'max',max(p[0] for p in ph),'fired',[(c[1],p,t) for p,t,c in ph if p>t])
