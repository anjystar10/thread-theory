"""Builds the ledger documents for the 20 Dec 2026 session: new issues TT-051..TT-061, amendments A-019..A-025,
updates to existing amendments, and archive entries. Writes one JSON file per document under /home/claude/tt/ledger/out/."""
import json, os
OUT = '/home/claude/tt/ledger/out'
for d in ('issues', 'amendments', 'archive', 'log'): os.makedirs(f'{OUT}/{d}', exist_ok=True)
TODAY = '2026-12-20'

def issue(id, order, title, sev, area, status, what, why, root, fix, amend, docs, verification=''):
    d = dict(id=id, order=order, title=title, severity=sev, area=area, status=status, what=what, why=why,
             root_cause=root, fix=fix, amendment=amend, documents=docs, finding_count=1,
             findings=[dict(key='SA', source='Self-audit 20 Dec 2026', severity=sev, title=title, file='SELF_AUDIT_2026-12-20.md',
                            line=None, quote='', explanation=what, fix=fix, confidence='high')],
             opened=TODAY, fixed_proposed=(TODAY if status in ('Fixed (proposed)',) else ''), verified='', verification=verification)
    json.dump(d, open(f'{OUT}/issues/{id}.json', 'w'), ensure_ascii=False)

I = [
 ('TT-051', 'Seal-Grid average dropped v3\'s Minimum Viable Seal (regression I introduced)', 'major', 'Measurement', 'Fixed (proposed)',
  'v3 requires Seals 1 and 2 at all stages ("Minimum Viable Seal"; a system with contradictory core axioms cannot hold Ω_Q > 0.5). Instrument v2/v2.1 averaged all five seals, so Seal 1 = 0 with four perfect seals scored 0.80, "High".',
  'A system with incompatible core commitments could be classified Controlled or Stable.', 'The compensatory mean replaced v3\'s non-compensatory rule without checking it.',
  'Instrument v2.2: High Ω also requires Seal 1 ≥ 0.50 and Seal 2 ≥ 0.50 (MVS gate).', 'A-021', ['instrument_v2_2', 'v3.md']),
 ('TT-052', 'Density (Δ_sys) and current load (Φ_cur) overlap: one judgment counted twice', 'major', 'Measurement', 'Fixed (proposed)',
  'Both measured "how much new information is arriving". A news-heavy quarter raised both the Δ axis and the tempo.',
  'Partly double-counts one judgment across two outputs (state axis and rupture flag).', 'Φ_cur was defined as all current pressure, without a boundary.',
  'Instrument v2.2: Φ_cur scores only pressure from outside the declared boundary (new dossier section 8). Δ_sys stays the Node\'s own information novelty.', 'A-022', ['instrument_v2_2']),
 ('TT-053', 'Laminar/Controlled boundary (0.5 × θ) is an underived placeholder', 'minor', 'State map', 'Hypothesis (needs data)',
  'v3 splits Controlled (ω > 1) from Laminar (ω < 1) at the system\'s "natural rhythm". Instrument v2 keeps the order (Laminar < Controlled < rupture) but its 0.5 cut-off is not derived.',
  'The Controlled vs Laminar label is partly arbitrary.', 'No dimensionless counterpart of "natural rhythm" exists yet.',
  'Declared provisional in v2.2. Hypothesis H-4: Laminar systems show gradual outcomes and Controlled systems step-changes; calibrate the cut on resolved entries.', 'A-012', ['instrument_v2_2', 'v3.md']),
 ('TT-054', 'Dossier variance was never measured', 'major', 'Validation method', 'In design',
  'Tests #1 and #2 held the dossier fixed. Under the fixed-pool density rule the claim set is chosen by the dossier writer, so measurement variance moved from rater to writer, unmeasured.',
  'Reliability figures overstate how reproducible a real analysis is.', 'Test design varied only raters.',
  'Test #3 adds two independent duplicate dossiers (Apple, Türkiye) and reports cross-dossier spread separately.', 'A-024', ['test3']),
 ('TT-055', 'Reliability is not validity; every rater so far is one model family', 'major', 'Validation method', 'Blocked',
  'All tests show raters agree, not that the theory predicts. All raters are Claude models with shared priors, so agreement partly reflects shared model judgment.',
  'High agreement could coexist with zero predictive value.', 'The privacy rule limits judges to AI; only one AI family has been used.',
  'A-024 validity programme: (a) cross-family raters (open models on the author\'s Hugging Face account, needs go-ahead); (b) disguised known-outcome backtests with a recognition check; (c) 2027 register resolutions.', 'A-024', ['ledger']),
 ('TT-056', 'Edge band and Γ categories are not calibrated to observed noise', 'minor', 'State map', 'In design',
  'The ±0.05 edge band is narrower than single-rater noise (Test #2 spreads up to 0.15). A one-step Φ_env disagreement moves the High-Ω threshold by up to 0.27 (0.40 → 0.667).',
  'Systems near cut-offs can be misreported as a single state.', 'Band chosen before noise was measured.',
  'Set the band from measured median-of-three noise after Test #3; report Γ under the adjacent category when raters\' Φ_env differs.', 'A-018', ['instrument_v2_2']),
 ('TT-057', 'Seal ceiling rule and uncertainty rule could conflict', 'minor', 'Measurement', 'Fixed (proposed)',
  'v2.1 said "highest level whose criteria are ALL met" and also "midpoint when evidence fits two levels". With partly evidenced higher-level criteria, the two rules gave different scores.',
  'Rater-dependent seal scores.', 'Two rules written separately.',
  'v2.2 level rule: MET = every criterion evidenced; FAILED = any criterion contradicted; UNCERTAIN (midpoint) only when the next level is neither met nor failed.', 'A-023', ['instrument_v2_2']),
 ('TT-058', 'A-002 says Φ = N_new ÷ N_active, but no instrument counts it', 'minor', 'Consistency', 'Fixed (proposed)',
  'The amendment defines Φ as a count ratio, while the instrument scores Φ by anchored category.',
  'Amendment and instrument disagree.', 'The amendment was written before the instrument.',
  'A-002 text updated: Φ is estimated by anchored category until a counting protocol is defined and tested.', 'A-002', ['ledger']),
 ('TT-059', 'Condition 3 cannot attribute forecasting skill to Thread Theory', 'critical', 'Validation', 'Fixed (proposed)',
  'Register v1.1 sets P(TT) from rater agreement (0.75 for 3/3, 0.65 for 2/3), not from D, Δ or Ω. A Brier win would show that "agree-and-say-0.7" beats the baseline, not that the theory\'s variables carry information.',
  'The planned falsification test tests the wrong thing.', 'Probability layer never specified (TT-027).',
  'A-019: P_TT = σ(logit(p_base) + k·s), with s ∈ {−1, 0, +1} the direction implied by the official state set (set blind by three raters), and k = 0.5 pre-registered. Condition 3 becomes a test of whether the fitted k > 0.', 'A-019', ['register.md']),
 ('TT-060', 'Process: working files lived only in throwaway storage; 10 Nov work unlogged', 'major', 'Process', 'Fixed (proposed)',
  'The 10 Nov dossiers, Instrument v2.1 and Test #3 setup lived only in the session scratchpad. Raters were cut off by the spend limit, the environment was replaced, and everything was lost. The day was also never logged.',
  'Breaks "log everything"; work had to be redone.', 'No durable archive for intermediate artefacts.',
  'Every instrument version, brief, self-audit and test result is archived in the ledger database (collection "archive") the same day, and every session is logged.', '—', ['ledger']),
 ('TT-061', 'The falsification test is underpowered at 20 entries', 'critical', 'Validation', 'Fixed (proposed)',
  'Simulation (20 Dec, scripts/power_k.py, 4,000 runs per cell): if the true signal is k = 0.5 log-odds, a one-sided test finds it with 24% power at N = 20, 46% at 50, 77% at 120, 92% at 200. At k = 1.0: 59% at 20, 92% at 50. False-alarm rate stays about 5%.',
  'A "fail" at 20 entries would almost never be real evidence against the theory, and a pass would be weak.', 'N = 20 was chosen without a power calculation.',
  'A-025: two-sided decision rule. Supported if the 95% interval for k is entirely above 0; falsified if it is entirely below 0.25 (no useful signal); otherwise keep collecting. Production target: ≥ 50 resolved entries before any verdict, with ≥ 120 the goal.', 'A-025', ['scripts/power_k.py'],
  'Power table computed 20 Dec 2026.'),
]
for n, x in enumerate(I):
    issue(*x[:11], x[11], *(x[12:] if len(x) > 12 else []), ) if False else None
for n, x in enumerate(I):
    id, title, sev, area, st, what, why, root, fix, am, docs = x[:11]
    ver = x[11] if len(x) > 11 else ''
    issue(id, 50 + n, title, sev, area, st, what, why, root, fix, am, docs, ver)

A = [
 ('A-019', 'Probability layer: Thread Theory as a shift on the baseline',
  'Each entry\'s probability is P_TT = σ(logit(p_base) + k·s). p_base is the blind baseline forecaster\'s probability; s ∈ {−1, 0, +1} is the direction the official state set implies for the question (0 if the states in the set disagree), fixed by majority of three blind raters BEFORE they see p_base; k = 0.5 log-odds, pre-registered for v1.2 entries. The theory\'s predictive claim reduces to one number: is the fitted k above 0?',
  ['TT-027', 'TT-059'], 'Fixed (proposed)'),
 ('A-020', 'Timing hypothesis (hazard model)',
  'Hypothesis H-2 restated: the chance that a state-implied transition happens within n cycles is 1 − e^(−λn), with λ = λ0 × tempo ω. λ0 is unknown and is fitted on resolved entries; until then, horizons stay fixed at 2–4 τ.',
  ['TT-028'], 'Hypothesis (needs data)'),
 ('A-021', 'Minimum Viable Seal gate', 'High Ω requires Ω_Q ≥ max(0.50, Γ) AND Seal 1 ≥ 0.50 AND Seal 2 ≥ 0.50. Restores v3\'s non-compensatory rule (v3 L265, L301).', ['TT-051'], 'Fixed (proposed)'),
 ('A-022', 'Current load is external only', 'Φ_cur scores pressure from outside the declared boundary in the current τ; the Node\'s own news belongs to Δ_sys.', ['TT-052'], 'Fixed (proposed)'),
 ('A-023', 'Seal level rule', 'MET = every criterion evidenced. FAILED = any criterion contradicted. Score = highest MET level; midpoint with the next level only when that level is neither MET nor FAILED.', ['TT-057'], 'Fixed (proposed)'),
 ('A-024', 'Validity programme', '(a) Duplicate dossiers to measure writer variance (started in Test #3). (b) Cross-family raters using open models (needs the author\'s go-ahead: runs on his Hugging Face account). (c) Disguised known-outcome backtests: historical systems scored from dossiers cut at a past date, with a check that raters cannot name the case. (d) 2027 register resolutions.',
  ['TT-054', 'TT-055'], 'In design'),
 ('A-025', 'Decision rule and entry target for Condition 3',
  'Supported: 95% interval for k entirely above 0. Falsified: interval entirely below 0.25. Otherwise inconclusive; keep collecting. No verdict before 50 resolved v1.2+ entries; target 120 (power 77% at k = 0.5; 99.9% at k = 1.0).',
  ['TT-061', 'TT-023', 'TT-025'], 'Fixed (proposed)'),
]
for n, (i, t, x, r, s) in enumerate(A):
    json.dump(dict(id=i, order=18 + n, title=t, text=x, resolves=r, status=s, date=TODAY), open(f'{OUT}/amendments/{i}.json', 'w'), ensure_ascii=False)

def arch(id, title, path, kind):
    json.dump(dict(id=id, title=title, kind=kind, date=TODAY, text=open(path).read()), open(f'{OUT}/archive/{id}.json', 'w'), ensure_ascii=False)
arch('instrument-v2_2', 'Scoring Instrument v2.2', '/home/claude/tt/test3/instrument_v2_2.md', 'instrument')
arch('rater-brief-test3', 'Rater brief, Inter-Rater Test #3', '/home/claude/tt/test3/rater_brief.md', 'brief')
arch('dossier-brief-test3', 'Dossier brief, Test #3 (20 Dec)', '/home/claude/tt/test3/dossier_brief.md', 'brief')
arch('self-audit-2026-12-20', 'Self-audit of Batch 1 and Instrument v2.1', '/home/claude/tt/selfaudit/SELF_AUDIT_2026-12-20.md', 'audit')
arch('power-k-script', 'Power analysis script for Condition 3', '/home/claude/tt/scripts/power_k.py', 'script')
print(sorted(os.listdir(f'{OUT}/issues')), sorted(os.listdir(f'{OUT}/amendments')), sorted(os.listdir(f'{OUT}/archive')))
