"""Inter-Rater Test #3 analysis (Claude-family raters only).
1) Reliability of the raw inputs (D, Δ, Φ, seals, Ω_Q, categories) across raters A/B/C on six systems.
2) Writer (dossier) variance: Apple and Türkiye scored from two independent dossiers.
3) Official states under Instrument v2.3 as run, and recomputed under the v2.4 gate/rupture rules
   (gate = Seal1 ≥ 0.50 and Seal2 ≥ 0.50, rupture flag at any Ω when Φ > θ, tempo undetermined)."""
import json, statistics as st, sys
R = '/home/claude/tt/test3/raters/'
SYS = ['apple', 'pfizer', 'disney', 'nike', 'turkey', 'walmart']
ENV = {'stable': 0.1, 'normal': 0.3, 'turbulent': 0.5, 'crisis': 0.7}

def num(v, default=None):
    try: return float(v)
    except Exception:
        try: return float(str(v).split()[-1].strip('()'))
        except Exception: return default

def load(name):
    return {x['system']: x for x in json.load(open(R + name + '.json'))}

def spread(v): return round(max(v) - min(v), 3)

def grid(D, De, hiO):
    hd, hde = D >= 0.5, De >= 0.5
    return {(1,1,1): 'Controlled/Laminar (tempo undetermined)', (1,1,0): 'Novel Outcome', (1,0,1): 'Latent Decay', (0,1,1): 'Optimized Stagnation',
            (0,1,0): 'Entropic Dissolution', (1,0,0): 'Spark Without Fuel', (0,0,0): 'Baseline Decay', (0,0,1): 'Stable Equilibrium'}[(int(hd), int(hde), int(hiO))]

def official(xs, gate):
    """Per-input medians, then recompute (A-029). gate in {'0.75','0.50'}."""
    D = st.median(x['D'] for x in xs); De = st.median(x['Delta'] for x in xs)
    seals = {k: st.median(x['seals'][k]['score'] for x in xs) for k in ('s1','s2','s3','s4','s5')}
    oq = round(sum(seals.values()) / 5, 3)
    env = sorted(ENV[x['phi_env']['category']] for x in xs)[1]
    ah = st.median(x['alpha_hat']['value'] for x in xs)
    g = env / ah
    thr = 0.75 if gate == '0.75' else 0.50
    mvs = seals['s1'] >= thr and seals['s2'] >= thr
    hiO = mvs and oq >= max(0.5, g)
    oeff = oq if mvs else min(oq, 0.49)
    phis = [num(x['phi']) for x in xs]; phi = st.median(p for p in phis if p is not None)
    theta = oeff * ah
    rupt = phi > theta
    return dict(D=D, Delta=De, seals=seals, omega_q=oq, gamma=round(g, 3), mvs=mvs, hiO=hiO, phi=round(phi, 3), theta=round(theta, 3), rupture=rupt,
                state=grid(D, De, hiO))

if __name__ == '__main__':
    main = {r: load(r) for r in 'ABC' if __import__('os').path.exists(R + r + '.json')}
    raters = sorted(main)
    print('raters present:', raters)
    rows = []; P = dict(D=0, De=0, Phi=0, Om=0, n=0)
    print('\nsystem   | D A/B/C spr | Δ A/B/C spr | Φ A/B/C spr | Ω_Q A/B/C spr | env | α̂ | states (as run, v2.3)')
    for s in SYS:
        xs = [main[r][s] for r in raters]
        D = [x['D'] for x in xs]; De = [x['Delta'] for x in xs]; Ph = [num(x['phi'], float('nan')) for x in xs]; O = [x['omega_q'] for x in xs]
        P['n'] += 1; P['D'] += spread(D) <= 0.1; P['De'] += spread(De) <= 0.1; P['Phi'] += spread(Ph) <= 0.1; P['Om'] += spread(O) <= 0.1
        envs = [x['phi_env']['category'][:4] for x in xs]; ahs = [x['alpha_hat']['value'] for x in xs]
        print(f"{s:9}| {D} {spread(D)} | {De} {spread(De)} | {Ph} {spread(Ph)} | {O} {spread(O)} | {envs} | {ahs} | {[x['state'] for x in xs]}")
        rows.append((s, D, De, Ph, O, [x['state'] for x in xs]))
    print('\npass (spread ≤ 0.10):', P)
    print('mean Ω_Q by rater:', {r: round(st.mean(main[r][s]['omega_q'] for s in SYS), 3) for r in raters})
    print('mvs_pass count by rater:', {r: sum(bool(main[r][s]['mvs_pass']) for s in SYS) for r in raters})
    print('\nseal spreads per system (s1..s5):')
    for s in SYS: print(f"  {s:9}", [spread([main[r][s]['seals'][k]['score'] for r in raters]) for k in ('s1','s2','s3','s4','s5')],
                        'medians', [st.median(main[r][s]['seals'][k]['score'] for r in raters) for k in ('s1','s2','s3','s4','s5')])
    # Claim pools: did raters count the same bullets?
    print('\nclaim pools (counted bullets per rater, Jaccard of counted bullet numbers):')
    for s in SYS:
        sets = {r: {c['n'] for c in main[r][s]['claims'] if c.get('counted', True)} for r in raters}
        pairs = [(a, b) for i, a in enumerate(raters) for b in raters[i+1:]]
        jac = {f'{a}{b}': round(len(sets[a] & sets[b]) / max(1, len(sets[a] | sets[b])), 2) for a, b in pairs}
        print(f"  {s:9}", {r: len(v) for r, v in sets.items()}, jac)
    # Official states
    print('\nOFFICIAL (medians) under v2.3 gate 0.75  vs  v2.4 gate 0.50:')
    off = {}
    for s in SYS:
        xs = [main[r][s] for r in raters]
        a, b = official(xs, '0.75'), official(xs, '0.50')
        off[s] = (a, b)
        print(f"  {s:9} Ω_Q {a['omega_q']} Γ {a['gamma']} seals {list(a['seals'].values())} | v2.3: {a['state']} | v2.4: {b['state']}  rupture(Φ {b['phi']} > θ {b['theta']}): {b['rupture']}")
    # Writer variance
    print('\nWRITER VARIANCE (dossier a vs dossier b; medians of three raters each):')
    dup = {r: load('dup' + r) for r in 'ABC'}
    for s in ('apple', 'turkey'):
        a = official([main[r][s] for r in raters], '0.50'); b = official([dup[r][s] for r in 'ABC'], '0.50')
        for k in ('D', 'Delta', 'phi', 'omega_q', 'gamma'):
            print(f"  {s:7} {k:8} dossier-a {a[k]}  dossier-b {b[k]}  diff {round(abs(a[k]-b[k]),3)}")
        print(f"  {s:7} state    a: {a['state']}   b: {b['state']}")
    json.dump(dict(rows=rows, official={s: (off[s][0], off[s][1]) for s in off}), open('/home/claude/tt/test3/analysis_test3.json', 'w'), default=str, indent=1)
