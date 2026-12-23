"""v2.6 rule (A-040): if the three scorers split on the MVS gate, the gate is on the Edge (integrity can be Hi or Lo).
Recomputes official state sets/signals for all Test #4/#5 cells under the old and new rule."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from analyze_test4 import official, signal, GRID, spread
from soft_state import cells
INV={v:k for k,v in GRID.items()}
def passes(x): return x['seals']['s1']['score']>=.5 and x['seals']['s2']['score']>=.5
def official_v26(xs):
    o=official(xs); k=sum(map(passes,xs))
    if 0<k<len(xs):
        o['edges']=sorted(set(o['edges'])|{'gate'})
        o['state_set']=sorted(set(o['state_set'])|{GRID[(a,b,1-c)] for a,b,c in (INV[s] for s in o['state_set'])})
    return o
if __name__=='__main__':
    ab={0:[0]*3,1:[0]*3}
    for c,xs in cells.items():
        a,b=official(xs),official_v26(xs); sa,sb=[[signal(o,q) for q in 'ABC'] for o in (a,b)]
        for i in range(3): ab[0][i]+=sa[i]==0; ab[1][i]+=sb[i]==0
        k=sum(map(passes,xs))
        if k%3: print(c,'gate passes',k,'/3',a['state_set'],sa,'->',b['state_set'],sb)
    print('abstentions A,B,C over',len(cells),'cells: old',ab[0],'new',ab[1])
