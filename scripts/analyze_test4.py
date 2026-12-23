"""Inter-Rater Test #4 analysis (Claude-family raters only; Instrument v2.4, same dossiers as Test #3).
Reports input reliability, claim-pool agreement, official states (A-029 procedure: per-bullet majority, per-input medians,
then recompute), the degenerate-axis check (A-038), state agreement, and the A-019 signal under Direction Table v1."""
import json, statistics as st, os
R4 = '/home/claude/tt/test3/raters4/'; R3 = '/home/claude/tt/test3/raters/'
SYS = ['apple', 'pfizer', 'disney', 'nike', 'turkey', 'walmart']
ENV = {'stable': 0.1, 'normal': 0.3, 'turbulent': 0.5, 'crisis': 0.7}
GRID = {(1,1,1): 'Emergent', (1,1,0): 'Novel Outcome', (1,0,1): 'Latent Decay', (0,1,1): 'Optimized Stagnation',
        (0,1,0): 'Entropic Dissolution', (1,0,0): 'Spark Without Fuel', (0,0,0): 'Baseline Decay', (0,0,1): 'Stable Equilibrium'}
SIGN = {  # Direction Table v1: (Type A, Type B, Type C)
 'Emergent': (-1, 1, 0), 'Optimized Stagnation': (-1, -1, -1), 'Stable Equilibrium': (-1, -1, -1), 'Latent Decay': (0, -1, 0),
 'Novel Outcome': (1, 1, 1), 'Entropic Dissolution': (1, -1, 1), 'Spark Without Fuel': (1, -1, 0), 'Baseline Decay': (1, -1, 1)}

def norm_state(s):
    s = str(s)
    return 'Emergent' if s.startswith('Emergent') or 'Controlled' in s or 'Laminar' in s else s.split(' (')[0].split(' —')[0].strip()

def num(v):
    try: return float(v)
    except Exception: return None

def spread(v): return round(max(v) - min(v), 3)

def official(xs):
    # claims: majority on counted, then class among counters
    n_max = max(max((c['n'] for c in x['claims']), default=0) for x in xs)
    nov = cnt = 0
    for n in range(1, n_max + 1):
        cs = [next((c for c in x['claims'] if c['n'] == n), None) for x in xs]
        counted = [c for c in cs if c and c.get('counted', True)]
        if len(counted) * 2 > len(xs):
            cnt += 1
            nov += sum(c['class'] == 'novel' for c in counted) * 2 > len(counted)
    phi = round(nov / cnt, 3) if cnt >= 8 else None
    D = st.median(x['D'] for x in xs); De = st.median(x['Delta'] for x in xs)
    seals = {k: st.median(x['seals'][k]['score'] for x in xs) for k in ('s1','s2','s3','s4','s5')}
    hi = {k: st.median(x['seals'][k].get('high', x['seals'][k]['score']) for x in xs) for k in ('s1','s2')}
    lo = {k: st.median(x['seals'][k].get('low', x['seals'][k]['score']) for x in xs) for k in ('s1','s2')}
    oq = round(sum(seals.values()) / 5, 3)
    env = sorted(ENV[x['phi_env']['category']] for x in xs)[1]
    ah = st.median(x['alpha_hat']['value'] for x in xs)
    g = env / ah
    gate = seals['s1'] >= 0.5 and seals['s2'] >= 0.5
    thrO = max(0.5, g); hiO = gate and oq >= thrO
    theta = (oq if gate else min(oq, 0.49)) * ah
    rupt = (phi > theta) if phi is not None else None
    state = GRID[(int(D >= 0.5), int(De >= 0.5), int(hiO))]
    # Edge axes
    edges = []
    if 0.45 <= D <= 0.55: edges.append('D')
    if 0.45 <= De <= 0.55: edges.append('Delta')
    o_sp = spread([x['omega_q'] for x in xs])
    firm_fail = hi['s1'] < 0.5 or hi['s2'] < 0.5
    if (abs(oq - thrO) <= 0.05 or o_sp > 0.10) and not firm_fail: edges.append('Omega')
    if any(lo[k] < 0.5 <= hi[k] for k in ('s1','s2')): edges.append('gate')
    states = set()
    for mask in range(1 << len(edges)):
        d, de, o = D >= 0.5, De >= 0.5, hiO
        for i, e in enumerate(edges):
            if mask >> i & 1:
                if e == 'D': d = not d
                elif e == 'Delta': de = not de
                else: o = not o
        states.add(GRID[(int(d), int(de), int(o))])
    return dict(D=D, Delta=De, phi=phi, n_claims=cnt, seals=seals, omega_q=oq, omega_spread=o_sp, gamma=round(g, 3), gate=gate,
                hiO=hiO, theta=round(theta, 3), rupture=rupt, state=state, state_set=sorted(states), edges=edges)

def signal(o, qtype):
    i = 'ABC'.index(qtype)
    signs = set()
    for s in o['state_set']:
        v = SIGN[s][i]
        if o['rupture']:
            if qtype == 'C': v = 1
            if qtype == 'A' and s != 'Emergent': v = 1
        signs.add(v)
    return signs.pop() if len(signs) == 1 else 0

if __name__ == '__main__':
    raters = [r for r in 'ABC' if os.path.exists(R4 + r + '.json')]
    M = {r: {x['system']: x for x in json.load(open(R4 + r + '.json'))} for r in raters}
    print('raters:', raters)
    P = dict(D=0, De=0, Phi=0, Om=0); un = 0
    for s in SYS:
        xs = [M[r][s] for r in raters]
        D = [x['D'] for x in xs]; De = [x['Delta'] for x in xs]; Ph = [num(x['phi']) for x in xs]; O = [x['omega_q'] for x in xs]
        P['D'] += spread(D) <= .1; P['De'] += spread(De) <= .1; P['Om'] += spread(O) <= .1
        P['Phi'] += (None not in Ph) and spread(Ph) <= .1
        sts = [norm_state(x['state']) for x in xs]; un += len(set(sts)) == 1
        print(f"{s:8} D {D} {spread(D)} | Δ {De} {spread(De)} | Φ {Ph} | Ω {O} {spread(O)} | gate {[x['mvs_pass'] for x in xs]} | {sts}")
    print('pass ≤0.10:', P, '| unanimous state:', un, '/ 6')
    print('mean Ω_Q by rater:', {r: round(st.mean(M[r][s]['omega_q'] for s in SYS), 3) for r in raters})
    print('\nOFFICIAL:')
    off = {s: official([M[r][s] for r in raters]) for s in SYS}
    for s, o in off.items():
        print(f"  {s:8} D {o['D']} Δ {o['Delta']} Φ {o['phi']} (n {o['n_claims']}) Ω {o['omega_q']} (spr {o['omega_spread']}) Γ {o['gamma']} gate {o['gate']} θ {o['theta']} rupture {o['rupture']} | {o['state']} | set {o['state_set']} | edges {o['edges']} | s(A,B,C) {[signal(o, q) for q in 'ABC']}")
    print('\nDEGENERATE-AXIS CHECK (A-038), official medians:')
    for ax, key, cut in (('D', 'D', .5), ('Delta', 'Delta', .5)):
        hi = sum(off[s][key] >= cut for s in SYS); print(f'  {ax}: High {hi} / Low {6-hi}', '→ DEGENERATE' if hi in (0, 6) else '')
    hi = sum(off[s]['hiO'] for s in SYS); print(f'  Omega: High {hi} / Low {6-hi}', '→ DEGENERATE' if hi in (0, 6) else '')
    ab = {q: sum(signal(off[s], q) == 0 for s in SYS) for q in 'ABC'}
    print('abstentions per question type (of 6):', ab)
    json.dump(off, open('/home/claude/tt/test3/analysis_test4.json', 'w'), indent=1, default=str)
