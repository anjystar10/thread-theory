"""Inter-Rater Test #5 analysis (Claude-family raters only; Instrument v2.5, dossier brief v2, mixed sample).
Reuses the official-score procedure from analyze_test4 (A-029) and adds writer variance across three independent
dossiers for Altria and Con Edison."""
import json, os, sys, statistics as st
sys.path.insert(0, os.path.dirname(__file__))
from analyze_test4 import official, signal, spread, num, norm_state

R = '/home/claude/tt/test5/raters/'
MAIN = ['altria', 'conedison', 'rivian', 'boj', 'wbd', 'unilever']

def load(tag):
    out = {}
    for r in 'ABC':
        p = f'{R}{r}_{tag}.json'
        if os.path.exists(p): out[r] = {x['system']: x for x in json.load(open(p))}
    return out

if __name__ == '__main__':
    M = load('main'); raters = sorted(M)
    print('main raters:', raters)
    P = dict(D=0, De=0, Phi=0, Om=0); un = 0
    for s in MAIN:
        xs = [M[r][s] for r in raters]
        D = [x['D'] for x in xs]; De = [x['Delta'] for x in xs]; Ph = [num(x['phi']) for x in xs]; O = [x['omega_q'] for x in xs]
        P['D'] += spread(D) <= .1; P['De'] += spread(De) <= .1; P['Om'] += spread(O) <= .1
        P['Phi'] += (None not in Ph) and spread(Ph) <= .1
        sts = [norm_state(x['state']) for x in xs]; un += len(set(sts)) == 1
        print(f"{s:9} D {D} {spread(D)} | Δ {De} {spread(De)} | Φ {Ph} | Ω {O} {spread(O)} | gate {[x['mvs_pass'] for x in xs]} | rupt {[x.get('rupture_flag') for x in xs]} | {sts}")
    print('pass ≤0.10:', P, '| unanimous state:', un, '/ 6')
    print('mean Ω_Q by rater:', {r: round(st.mean(M[r][s]['omega_q'] for s in MAIN), 3) for r in raters})
    print('\nOFFICIAL (dossier set a):')
    off = {s: official([M[r][s] for r in raters]) for s in MAIN}
    for s, o in off.items():
        print(f"  {s:9} D {o['D']} Δ {o['Delta']} Φ {o['phi']} (n {o['n_claims']}) Ω {o['omega_q']} (spr {o['omega_spread']}) Γ {o['gamma']} gate {o['gate']} θ {o['theta']} rupture {o['rupture']} | {o['state']} | set {o['state_set']} | s(A,B,C) {[signal(o, q) for q in 'ABC']}")
    print('\nDEGENERATE-AXIS CHECK (A-038):')
    for ax, key in (('D', 'D'), ('Delta', 'Delta')):
        hi = sum(off[s][key] >= .5 for s in MAIN); print(f'  {ax}: High {hi} / Low {6-hi}', '→ DEGENERATE' if hi in (0, 6) else '')
    hi = sum(off[s]['hiO'] for s in MAIN); print(f'  Omega: High {hi} / Low {6-hi}', '→ DEGENERATE' if hi in (0, 6) else '')
    print('  rupture flag set (official):', sum(bool(off[s]['rupture']) for s in MAIN), '/ 6')
    print('abstentions per question type:', {q: sum(signal(off[s], q) == 0 for s in MAIN) for q in 'ABC'})
    # Writer variance
    print('\nWRITER VARIANCE (official medians from three independent dossiers each):')
    sets = {'a': M, 'b': load('b'), 'c': load('c')}
    wv = {}
    for s in ('altria', 'conedison'):
        rows = {}
        for tag, data in sets.items():
            rr = [r for r in sorted(data) if s in data[r]]
            if len(rr) == 3: rows[tag] = official([data[r][s] for r in rr])
        wv[s] = rows
        for k in ('D', 'Delta', 'phi', 'omega_q', 'gamma'):
            vals = [rows[t][k] for t in sorted(rows) if rows[t][k] is not None]
            print(f"  {s:9} {k:8} {[(t, rows[t][k]) for t in sorted(rows)]} spread {spread(vals) if vals else 'n/a'}")
        print(f"  {s:9} states   {[(t, rows[t]['state'], rows[t]['state_set']) for t in sorted(rows)]}")
    json.dump(dict(official=off, writer=wv), open('/home/claude/tt/test5/analysis_test5.json', 'w'), indent=1, default=str)
