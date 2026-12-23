"""Ledger records for 21 Dec 2026: Inter-Rater Test #4 results, new issues TT-086..TT-090, status updates,
Direction Table v1, Dossier Brief v2 draft, and archive of Test #4 raw data."""
import json, os
OUT = '/home/claude/tt/ledger/out6'
for d in ('issues', 'amendments', 'archive', 'meta'): os.makedirs(f'{OUT}/{d}', exist_ok=True)
TODAY = '2026-12-21'

def issue(id, order, title, sev, area, st, what, why, root, fix, am, verification=''):
    d = dict(id=id, order=order, title=title, severity=sev, area=area, status=st, what=what, why=why, root_cause=root, fix=fix, amendment=am,
             documents=['instrument_v2_4', 'test4'], finding_count=1,
             findings=[dict(key='T4', source='Inter-Rater Test #4 analysis (21 Dec)', severity=sev, title=title, file='analysis_test4', line=None, quote='',
                            explanation=what, fix=fix, confidence='high')],
             opened=TODAY, fixed_proposed=(TODAY if st == 'Fixed (proposed)' else ''), verified='', verification=verification)
    json.dump(d, open(f'{OUT}/issues/{id}.json', 'w'), ensure_ascii=False)

issue('TT-086', 85, 'Density axis never scores Low (12 of 12 scorings High)', 'major', 'Measurement', 'In design',
 'In Tests #3 and #4 every system\'s official Density was ≥ 0.50 (range 0.50–0.75). With "0.50 = median peer" as the anchor, a representative sample should split. Either all six systems really are above their peer medians (possible: they are large incumbents) or raters avoid scoring below the median anchor.',
 'A constant axis carries no information (A-038): the Density half of the state map is untested.', 'Sample made only of large, prominent organisations; anchor never checked against a low-Density case.',
 'Test #5 uses a deliberately mixed sample (expected low-Density systems included) and dossier brief v2, whose Thread inventory and peer section give raters evidence for the comparison.', 'A-037')
issue('TT-087', 86, 'Abstention rate is high, so the entry target roughly doubles or triples', 'major', 'Validation', 'Open',
 'Under Direction Table v1, Test #4\'s official state sets gave s = 0 for 2 of 6 systems on deterioration questions, 2 of 6 on breakthrough and 4 of 6 on discontinuity. A-025 counts only signal-carrying entries, so 120 signal entries need about 180–360 entries.',
 'The empirical programme is two to three times longer than planned unless cut-off sensitivity falls.', 'Many systems sit near the 0.50 cut-offs, and state sets mix directions.',
 'Prefer deterioration (Type A) questions, which abstain least; keep working on TT-050 (cut-off robustness) to shrink state sets; report the abstention rate in every batch.', 'A-025')
issue('TT-088', 87, 'v3 already contains a timing prediction: the decay-speed ordering (H-6)', 'minor', 'Prediction', 'Hypothesis (needs data)',
 'v3 ranks collapse speed under high Flux: Baseline Decay fastest, then Entropic Dissolution, Spark Without Fuel, and Latent Decay slowest (L1174–L1180). The ledger had recorded "no timing model" (TT-028) without noticing this.',
 'A ready-made, testable ordinal prediction: λ_BD > λ_ED > λ_SWF > λ_LD in the hazard model (A-020).', 'Earlier audits read the decay section for definitions, not for predictions.',
 'Logged as H-6 in Direction Table v1; test on resolved decay-state entries and in the backtest.', 'A-020')
issue('TT-089', 88, 'Rupture flag never fired in Test #4', 'minor', 'State map', 'Open',
 'Across 18 scorings the flag (Φ > θ) never fired, even for Türkiye (Φ 0.20 vs θ 0.30). Φ ranged 0.20–0.43 while θ was 0.30–0.80.',
 'If the flag can almost never fire, the Rupture Law is untestable in practice; if rupture is genuinely rare, this is correct.', 'Unknown yet: Φ (share of novel claims) may be structurally low compared with θ.',
 'Watch item: include in Test #5 at least one system in visible crisis; if the flag still never fires, examine the Φ scale against θ.', '—')
issue('TT-090', 89, 'Divergence split on Walmart (0.40 vs 0.60): reference-frame ambiguity', 'minor', 'Measurement', 'Open',
 'Raters A and C scored Walmart D = 0.60 (retail plus e-commerce plus advertising plus membership as distinct logics); rater B 0.40 (one retail logic). Same dossier, same anchors.',
 'D failed the ±0.10 bar for the first time since October; Walmart\'s state flips with it.', 'Anchors do not say when a new revenue line counts as a distinct "logic".',
 'Proposed anchor rule: a component counts as a distinct logic only if it has its own customers, revenue model and decision-makers, and is at least 10% of revenue or budget.', '—')

meta = dict(order=4, title='Inter-Rater Test #4 (Claude-family raters only) — Instrument v2.4, same dossiers as Test #3',
 summary='Fresh blind Claude raters (A opus, B sonnet, C opus). Pass = spread ≤ 0.10: D 5/6 (Walmart 0.20), Density 6/6, Flux 6/6 (Türkiye claim pool now agrees), Ω_Q 5/6 (Nike 0.125). No rater offsets (means 0.575/0.567/0.550). Integrity axis live: 5 High, 1 Low (gate passed 15/18, against 0/18 in Test #3). Unanimous state 3/6, all disagreements at cut-off edges. Density degenerate: High for all six (TT-086). Rupture flag never fired (TT-089). Abstentions under Direction Table v1: Type A 2/6, Type B 2/6, Type C 4/6 (TT-087).',
 columns=['System', 'D A/B/C', 'Δ A/B/C', 'Φ A/B/C', 'Ω_Q A/B/C (spr)', 'States as rated', 'Official state (median)', 'State set', 's (A/B/C)'],
 rows=[
  ['Apple', '0.40/0.40/0.40', '0.60/0.65/0.60', '0.333/0.400/0.333', '0.650/0.650/0.600 (0.05)', 'Opt. Stagnation ×3', 'Optimized Stagnation', 'Optimized Stagnation', '−1 / −1 / −1'],
  ['Pfizer', '0.40/0.50/0.50', '0.70 ×3', '0.267/0.313/0.250', '0.650/0.725/0.650 (0.075)', 'Opt. Stag. ×1, Emergent ×2', 'Emergent', 'Emergent, Optimized Stagnation', '−1 / 0 / 0'],
  ['Disney', '0.70 ×3', '0.70 ×3', '0.357 ×3', '0.550/0.550/0.500 (0.05)', 'Emergent ×3', 'Emergent', 'Emergent, Novel Outcome', '0 / +1 / 0'],
  ['Nike', '0.30/0.35/0.30', '0.50/0.60/0.50', '0.20 ×3', '0.550/0.425/0.550 (0.125)', 'Opt. Stag. ×2, Entropic ×1', 'Optimized Stagnation', 'Baseline Decay, Entropic Dissolution, Optimized Stagnation, Stable Equilibrium', '0 / −1 / 0'],
  ['Türkiye', '0.60/0.55/0.50', '0.70 ×3', '0.273/0.222/0.200', '0.400/0.375/0.400 (0.025)', 'Novel ×3', 'Novel Outcome', 'Entropic Dissolution, Novel Outcome', '+1 / 0 / +1'],
  ['Walmart', '0.60/0.40/0.60', '0.70 ×3', '0.429/0.357/0.429', '0.650/0.675/0.600 (0.075)', 'Emergent ×2, Opt. Stag. ×1', 'Emergent', 'Emergent', '−1 / +1 / 0'],
 ],
 caveats='All raters are Claude models: this is agreement within one model family, not independent reliability, and says nothing about whether the states are true. Same dossiers as Test #3, so writer variance is not re-measured here. Official states use per-bullet majority and per-input medians (A-029).')
json.dump(meta, open(f'{OUT}/meta/test4.json', 'w'), ensure_ascii=False)

def arch(id, title, path, kind):
    json.dump(dict(id=id, title=title, kind=kind, date=TODAY, text=open(path).read()), open(f'{OUT}/archive/{id}.json', 'w'), ensure_ascii=False)
arch('direction-table-v1', 'State → direction table v1 (pre-registered)', '/home/claude/tt/selfaudit/DIRECTION_TABLE_v1.md', 'protocol')
arch('dossier-brief-v2-draft', 'Dossier brief v2 (draft, A-037)', '/home/claude/tt/selfaudit/DOSSIER_BRIEF_v2.md', 'brief')
arch('analysis-test4-script', 'Analysis script, Inter-Rater Test #4', '/home/claude/tt/scripts/analyze_test4.py', 'script')
for r in 'ABC':
    arch(f'test4-rater-{r}', f'Test #4 raw scores, rater {r} (Claude-family)', f'/home/claude/tt/test3/raters4/{r}.json', 'test data')

A = [('A-039', 'Direction Table v1 (pre-registered)', 'Maps each state to a sign for three question types (A deterioration, B breakthrough, C discontinuity), each row grounded in v3\'s own state description; rupture-flag and state-set rules; hypothesis H-6 (decay-speed ordering, v3 L1174–L1180). Full text in the Archive.', ['TT-027', 'TT-059', 'TT-088'], 'Fixed (proposed)')]
for n, (i, t, x, r, s) in enumerate(A):
    json.dump(dict(id=i, order=38 + n, title=t, text=x, resolves=r, status=s, date=TODAY), open(f'{OUT}/amendments/{i}.json', 'w'), ensure_ascii=False)
print('ok')
