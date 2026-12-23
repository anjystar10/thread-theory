"""Power analysis for Amendment A-019 (Thread Theory signal as a log-odds shift on the baseline forecast).

Model: P_TT = sigmoid(logit(p_base) + k * s), s in {-1, 0, +1} is Thread Theory's directional signal.
Question: if Thread Theory truly carries a signal of strength k_true, how many resolved entries N
are needed before a one-sided test of k > 0 (alpha = 0.05) detects it?

Each simulated entry: p_base ~ Uniform(0.10, 0.90); s = +1 or -1 (TT always takes a side here; a 0 adds no information);
outcome ~ Bernoulli(sigmoid(logit(p_base) + k_true * s)).
k is fitted by maximum likelihood with logit(p_base) as a fixed offset (Newton's method), and tested with a Wald z-test.
"""
import math, random, sys

def sig(x): return 1 / (1 + math.exp(-x))
def logit(p): return math.log(p / (1 - p))

def fit_k(rows):
    k = 0.0
    for _ in range(50):
        g = h = 0.0
        for off, s, y in rows:
            p = sig(off + k * s)
            g += s * (y - p)
            h += s * s * p * (1 - p)
        if h == 0: return 0.0, float('inf')
        step = g / h
        k += step
        if abs(step) < 1e-9: break
        if abs(k) > 20: break
    h = sum(s * s * sig(off + k * s) * (1 - sig(off + k * s)) for off, s, _ in rows)
    return k, (1 / math.sqrt(h) if h > 0 else float('inf'))

def power(n, k_true, sims=4000, seed=1):
    rnd = random.Random(seed)
    hits = 0
    for _ in range(sims):
        rows = []
        for _ in range(n):
            p = rnd.uniform(0.10, 0.90); s = rnd.choice((-1, 1)); off = logit(p)
            y = 1 if rnd.random() < sig(off + k_true * s) else 0
            rows.append((off, s, y))
        k, se = fit_k(rows)
        if se < float('inf') and k / se > 1.645: hits += 1
    return hits / sims

if __name__ == '__main__':
    print('N    k=0 (false-alarm rate)  k=0.5   k=1.0   k=1.5')
    for n in (10, 20, 30, 50, 80, 120, 200):
        row = [power(n, k) for k in (0.0, 0.5, 1.0, 1.5)]
        print(f'{n:<5}' + '  '.join(f'{x:6.3f}' for x in row))
        sys.stdout.flush()
