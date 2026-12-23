"""Official-score procedure for Instrument v2.7 (22 Dec 2026).
Differences from analyze_test4.official: (1) split gate = Edge (A-040); (2) the Ω_Q threshold and the gate are
flipped separately, so a gate Edge cannot make Ω High when Ω_Q is clearly below threshold (A-047); (3) the rupture
flag is not used in signals (uncalibrated); (4) Flux from the v2.7 flux block when present."""
import statistics as st, itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analyze_test4 import GRID, SIGN, ENV, spread, num, norm_state
def passes(x): return x['seals']['s1']['score'] >= .5 and x['seals']['s2']['score'] >= .5
def official27(xs):
    D = st.median(x['D'] for x in xs); De = st.median(x['Delta'] for x in xs)
    seals = {k: st.median(x['seals'][k]['score'] for x in xs) for k in ('s1','s2','s3','s4','s5')}
    hi = {k: st.median(x['seals'][k].get('high', x['seals'][k]['score']) for x in xs) for k in ('s1','s2')}
    lo = {k: st.median(x['seals'][k].get('low', x['seals'][k]['score']) for x in xs) for k in ('s1','s2')}
    oq = round(sum(seals.values()) / 5, 3)
    env = sorted(ENV[x['phi_env']['category']] for x in xs)[len(xs)//2]
    ah = st.median(x['alpha_hat']['value'] for x in xs); g = env / ah; thr = max(.5, g)
    gate = seals['s1'] >= .5 and seals['s2'] >= .5; above = oq >= thr
    k = sum(map(passes, xs)); o_sp = spread([x['omega_q'] for x in xs])
    eD = .45 <= D <= .55; eDe = .45 <= De <= .55
    eThr = abs(oq - thr) <= .05 or o_sp > .10
    eGate = (0 < k < len(xs)) or any(lo[q] < .5 <= hi[q] for q in ('s1','s2'))
    states = set()
    for d, de, ab, ga in itertools.product(*[(v, not v) if e else (v,) for v, e in ((D >= .5, eD), (De >= .5, eDe), (above, eThr), (gate, eGate))]):
        states.add(GRID[(int(d), int(de), int(ab and ga))])
    out = dict(D=D, Delta=De, seals=seals, omega_q=oq, omega_spread=o_sp, gamma=round(g, 3), gate=gate, gate_votes=k, hiO=above and gate,
               state=GRID[(int(D >= .5), int(De >= .5), int(above and gate))], state_set=sorted(states),
               edges=[n for n, e in (('D', eD), ('Delta', eDe), ('Omega', eThr), ('gate', eGate)) if e], theta=round((oq if gate else min(oq, .49)) * ah, 3))
    if all('flux' in x for x in xs):
        f = [x['flux'] for x in xs]; w = st.median(z['w'] for z in f); na = st.median(z['n_active'] for z in f)
        parts = [st.median(len(z[q]) for z in f) for q in ('new_activities', 'new_decision_makers', 'new_external')]
        ok = na >= 8 and all(num(z['phi']) is not None for z in f[:1]) and sum(num(z['phi']) is not None for z in f) * 2 > len(f)
        out.update(n_active=na, w=w, n_new_parts=parts, phi=round(sum(parts) / (na * w), 3) if ok else None, phi_int=round((parts[0] + parts[1]) / (na * w), 3) if ok else None, n_new_per_q=round(sum(parts) / w, 2))
    return out
def signal27(o, q):
    i = 'ABC'.index(q); s = {SIGN[x][i] for x in o['state_set']}
    return s.pop() if len(s) == 1 else 0
if __name__ == '__main__':
    from soft_state import cells
    from analyze_test4 import official, signal
    from gate_split_v26 import official_v26
    ab = [[0]*3 for _ in range(3)]; ch = 0
    for c, xs in cells.items():
        a = official_v26(xs); b = official27(xs)
        sa = [signal(a, q) for q in 'ABC']; sb = [signal27(b, q) for q in 'ABC']
        for i in range(3): ab[0][i] += sa[i] == 0; ab[1][i] += sb[i] == 0
        if a['state_set'] != b['state_set'] or sa != sb: ch += 1; print(c, a['state_set'], sa, '->', b['state_set'], sb)
    print('cells changed', ch, 'of', len(cells), '| abstentions A,B,C: v2.6 rule', ab[0], '| v2.7 rule (no rupture override)', ab[1])
    print('mean state-set size v2.6', round(st.mean(len(official_v26(xs)['state_set']) for xs in cells.values()), 2), 'v2.7', round(st.mean(len(official27(xs)['state_set']) for xs in cells.values()), 2))
