"""Ledger records from the independent audit of Instrument v2.2 (IA-01..IA-45) and the v2.3 redesign.
Every one of the 45 findings is stored verbatim inside a master issue's findings list (nothing dropped)."""
import json, os
OUT = '/home/claude/tt/ledger/out4'
for d in ('issues', 'amendments', 'archive'): os.makedirs(f'{OUT}/{d}', exist_ok=True)
TODAY = '2026-12-20'
IA = json.load(open('/home/claude/tt/selfaudit/independent_audit.json'))
def f(n):
    x = IA[n - 1]
    return dict(key=f'IA-{n:02d}', source='Independent audit of Instrument v2.2 (20 Dec)', severity=x['severity'], title=x['title'],
                file=x['target'], line=None, quote=x.get('quote', '')[:300], explanation=x['explanation'], fix=x['suggested_fix'],
                confidence=x.get('confidence', ''))

G = [  # id, title, severity, area, status, what, why, root, fix, amendment, members
 ('TT-062', 'The "density" axis was measuring v3\'s Flux, not Density', 'critical', 'Measurement', 'Fixed (proposed)',
  'Instruments v2.1/v2.2 scored Δ_sys = novel claims ÷ claims. That is v3\'s Flux formula (v3 L579: Φ = N_new_active / N_total_active). v3 defines Density as the count of active Threads (L577), a stock. v3\'s library example (High Δ, Low Φ) would have scored Low Δ.',
  'Since October the state map\'s second axis has been measuring the wrong concept, and the "overlap" in TT-052 was the same quantity measured twice.',
  'The operational rule was built from what a dossier makes easy to count, then labelled with the v3 name without checking the v3 definition.',
  'Instrument v2.3: the novelty share is renamed Flux Φ and used in the tempo/rupture comparison, so Flux becomes a counted quantity. Density Δ gets its own anchored measure of the active-Thread stock relative to peers.',
  'A-026', [1, 2, 3, 41]),
 ('TT-063', 'Seal scoring was biased upward ("highest met level" picked the mildest deficit)', 'critical', 'Measurement', 'Fixed (proposed)',
  'Deficit levels overlapped: evidence meeting the 0.25 description also met 0.50, and the rule took the highest met level. Silence about the next level\'s criteria added +0.125 through the uncertainty midpoint. Some seals had no level for "no deviations" cases.',
  'Integrity scores were inflated by design and could be raised further by leaving facts out of a dossier.', 'Levels were written as overlapping descriptions and scored top-down.',
  'v2.3 scores bottom-up: the lowest evidenced deficit level caps the seal; positive levels need positive evidence; silence gives 0.625 flagged unknown (two unknowns = insufficient). Seal 1 and 2 levels use scope, not counts; Seal 3 is outside-view first; Seal 4 has a level for "no material deviation".',
  'A-027', [6, 7, 8, 14, 15, 16]),
 ('TT-064', 'My tempo rule contradicted v3 (Controlled relabelled as rupture)', 'major', 'State map', 'Fixed (proposed)',
  'v3 L1039: High D + High Δ + High Ω + ω > 1 → Controlled Outcome; rupture happens under Low Ω (L989). A-004/v2.2 turned ω > 1 into a "rupture flag" and invented a 0.5 Laminar boundary. Tempo was also set almost entirely by one category judgment (Φ_cur).',
  'Two best states were mislabelled; SA-03\'s claim that the ordering was preserved was false.', 'I redesigned tempo from the Rupture Law alone without re-reading the state map.',
  'v2.3: tempo ω = Φ ÷ θ with measured Φ. Under High Ω, ω ≥ 1 = Controlled (sudden), ω < 1 = Laminar. The rupture flag applies only under Low Ω. The 0.5 boundary is removed. This also reconciles v3\'s Rupture Law with its state map (TT-006).',
  'A-028', [4, 5, 32, 34]),
 ('TT-065', 'Minimum Viable Seal gate was weaker than v3 and could be tripped by self-correction', 'major', 'Measurement', 'Fixed (proposed)',
  'v3 requires Seals 1 and 2 "fully present"; the v2.2 gate passed at 0.50 (an unresolved conflict). A Seal 1 "public reversal" clause punished the self-correction Seal 4 rewards. A failed gate could not be on the Edge. θ used the ungated Ω_Q.',
  'Gate either too lenient or triggered by good behaviour.', 'First version of the gate written without its interactions.',
  'v2.3: gate at Seals 1 and 2 ≥ 0.75; "public reversal" removed from Seal 1; gate on the Edge when Seal 1 or 2 straddles 0.75; Ω_eff = min(Ω_Q, 0.49) when the gate fails. Consequence to watch: High Ω may become rare.',
  'A-021', [9, 10, 11, 12, 13]),
 ('TT-066', 'Claim (Flux) rules were self-contradictory and biased toward growing and high-inflation systems', 'major', 'Measurement', 'Fixed (proposed)',
  'First-fact vs whole-bullet contradiction (Apple: 0.39–0.44 vs 0.61, across the cut); "announcement" covered every result; steady-growth "records" counted as NOVEL; the ≥20% test counted inflation; multiple comparisons let the scorer pick; no dedupe or dating rule; the edge band was narrower than one claim.',
  'Flux could be moved across a cut-off by reading choices alone.', 'Rule written once without worked edge cases.',
  'v2.3 §3: first fact only; four tests in fixed order; routine disclosures are not events; records only against trend; real changes above 10% inflation; 3 pp for rates; materiality floor; YoY-first precedence; skip out-of-boundary, restated and annual-total bullets; edge band max(0.05, 1/N).',
  'A-030', [18, 19, 20, 21, 22, 23, 24, 33]),
 ('TT-067', 'Dossier writers and system declarations can steer results', 'major', 'Validation method', 'In design',
  'The dossier writer controls bullet order, splitting and comparisons, so they can move Flux. System declarations (boundary, reference frame, τ) are set by the author and cannot be challenged. Two duplicate dossiers cannot measure writer variance well.',
  'A motivated author could pick dossier style or boundaries to get a desired state.', 'Upstream inputs were never treated as part of the measurement.',
  'Constrain dossier writers (one fact per bullet, fixed comparison order, standard metric list per domain); measure with ≥ 3 dossiers per system on several systems; pre-register boundary declarations by rule and run one alternative-boundary sensitivity check per system.',
  'A-024', [25, 27]),
 ('TT-068', 'Divergence and capacity anchors were unanchored or size-biased', 'major', 'Measurement', 'Fixed (proposed)',
  'D had no anchors or evidence requirement and ignored the Manual\'s domain proxy. α̂ anchors rewarded absolute size and cash, double-favouring large cash-rich organisations.',
  'Unreproducible D; structural bias toward big companies in High Ω.', 'Anchors written for convenience.',
  'v2.3: D has five anchored levels relative to the median peer with two cited facts; α̂ is judged relative to the current pressures (can buffers absorb them without cutting commitments?).',
  'A-031', [26, 28]),
 ('TT-069', 'Official-score procedure was undefined (medians, spread, abstention)', 'major', 'Measurement', 'Fixed (proposed)',
  'Medians of derived quantities vs medians of inputs give different states; A-009\'s spread condition was not applied; near-cut-off systems could avoid falsifiable predictions through state sets.',
  'The official state depended on an unstated computation order; edge cases became escape hatches.', 'Procedure written in one line.',
  'v2.3 §7: per-input medians and per-claim majority votes, then recompute everything; Ω_Q spread > 0.10 = unverified and on the Edge; disagreeing state sets give s = 0 (abstention), which still counts and scores as the baseline.',
  'A-029', [29, 30, 31]),
 ('TT-070', 'Amendment records disagreed with the instrument', 'minor', 'Consistency', 'Fixed (proposed)',
  'A-005 (layer composites), A-008 (Structural Dissonance gate) and A-015 (over-divergence flag) were marked "Fixed (proposed)" but were not in the instrument; A-006 text contradicted the density rule; A-005 silently replaced v3\'s weighted average with equal weights. The auditor also reported A-019–A-024 missing from the ledger: that finding was stale (they were written earlier the same day, after the copy it read), and is recorded here as checked.',
  'The ledger overstated what was fixed.', 'Status set from design intent, not implementation.',
  'A-005 layer clause and A-008 set to "In design"; A-015 implemented in v2.3 §1 (flag at D ≥ 0.85); A-006 superseded by A-026; A-005 now states equal weights by choice with the MVS gate carrying Seal 1–2 priority.',
  '—', [17, 36, 37, 38, 39, 40]),
 ('TT-071', 'Grid cut-offs are applied identically across domains (untested assumption)', 'minor', 'Foundations', 'Hypothesis (needs data)',
  'A-013 says compare within domains, but the grid applies the same absolute cut-offs to companies and to a government programme.',
  'States may not mean the same thing across domains.', 'Domain invariance was assumed without being stated.',
  'v2.3 §0 states it as hypothesis H-5; test by comparing state base rates and outcome rates by domain once entries resolve.', 'A-013', [42]),
 ('TT-072', 'Stable Equilibrium needed distinct predictive content', 'minor', 'State map', 'Fixed (proposed)',
  'The new Lo/Lo/Hi cell made the grid non-monotone in D without saying how Stable Equilibrium differs from Latent Decay in what it predicts.',
  'Two states with no stated difference in outcome cannot both be tested.', 'Cell added without its implied dynamics.',
  'v2.3 §6: Stable Equilibrium = persistence without emergence; Latent Decay = slow decline unless Density rises.', 'A-004', [35]),
 ('TT-073', 'The k signal test and blinding needed tightening', 'major', 'Validation', 'Fixed (proposed)',
  'k was described as both pre-registered and fitted; the dossiers\' consensus-forecast section let raters see baseline-like forecasts, so "blind to p_base" was impossible.',
  'The A-019 test could be contaminated and its two uses of k confused.', 'Protocol drafted before the dossier format was checked.',
  'k = 0.5 is fixed for issuing probabilities; evaluation fits k̂ separately (A-025). Section 9 is stripped from every rater copy (done for Test #3).',
  'A-019', [43, 44]),
 ('TT-074', 'Self-audit example of the Γ jump was wrong', 'trivial', 'Editorial', 'Fixed (proposed)',
  'SA-06 said a one-step Φ_env change moves the High-Ω threshold by 0.27 (0.40 → 0.667). The threshold is max(0.50, Γ), so that step moves it by 0.167; the largest one-step move is 0.667 → 0.933 (turbulent → crisis with α̂ = 0.75).',
  'A wrong number in my own audit.', 'Ignored the max(0.50, ·) floor.', 'Corrected here; the conclusion (category disagreements move the threshold materially) stands.', '—', [45]),
]
for n, (id, title, sev, area, st, what, why, root, fix, am, mem) in enumerate(G):
    d = dict(id=id, order=61 + n, title=title, severity=sev, area=area, status=st, what=what, why=why, root_cause=root, fix=fix,
             amendment=am, documents=['instrument_v2_2', 'instrument_v2_3'], finding_count=len(mem), findings=[f(m) for m in mem],
             opened=TODAY, fixed_proposed=(TODAY if st == 'Fixed (proposed)' else ''), verified='', verification='')
    json.dump(d, open(f'{OUT}/issues/{id}.json', 'w'), ensure_ascii=False)
assigned = sorted(m for g in G for m in g[10]); assert assigned == list(range(1, 46)), assigned

A = [
 ('A-026', 'Density and Flux separated (supersedes A-006 and A-022)', 'Flux Φ = share of NOVEL claims about the current τ, counted by the claim rule (A-030); it feeds tempo and rupture. Density Δ = the stock of live, non-redundant, decision-relevant Threads relative to peers, scored on five anchors with three cited facts (v3 L577). The external-load category Φ_cur is withdrawn; the environment enters only through Γ.', ['TT-062', 'TT-052', 'TT-016'], 'Fixed (proposed)'),
 ('A-027', 'Bottom-up seal scoring (supersedes A-023)', 'Lowest evidenced deficit level caps each seal; positive levels need positive evidence; silence = 0.625 flagged unknown; contested facts = midpoint; two unknown seals = insufficient. Seal anchors rewritten by scope, outside-view Seal 3, Seal 4 window fixed at 4 τ.', ['TT-063', 'TT-057'], 'Fixed (proposed)'),
 ('A-028', 'Tempo restored to v3', 'ω = Φ ÷ θ, θ = Ω_eff × α̂. High Ω: ω ≥ 1 Controlled (sudden), ω < 1 Laminar (gradual). Rupture flag only under Low Ω with ω > 1. Reconciles the Rupture Law with the state map; removes the 0.5 boundary.', ['TT-064', 'TT-053', 'TT-006'], 'Fixed (proposed)'),
 ('A-029', 'Official scores', 'Per-input medians and per-claim majority votes, then recompute every derived value; Ω_Q spread > 0.10 marks integrity unverified and on the Edge; state sets that disagree on direction give s = 0, which still counts.', ['TT-069'], 'Fixed (proposed)'),
 ('A-030', 'Flux claim rule', 'First fact only; ordered tests (new event/commitment, reversal/threshold, ≥20% real change or ≥3 pp, else routine); skips for out-of-boundary, restated and annual-total bullets; cap 25; fewer than 8 claims = insufficient.', ['TT-066', 'TT-017'], 'Fixed (proposed)'),
 ('A-031', 'Divergence and capacity anchors', 'D: five anchors relative to the median peer, two cited facts, over-divergence flag at 0.85. α̂: judged against current pressures, not absolute size.', ['TT-068', 'TT-015'], 'Fixed (proposed)'),
 ('A-032', 'Rater blinding', 'Every rater copy of a dossier has the consensus-forecast section removed, so Thread Theory signals are set without sight of baseline-like forecasts.', ['TT-073'], 'Fixed (proposed)'),
]
for n, (i, t, x, r, s) in enumerate(A):
    json.dump(dict(id=i, order=25 + n, title=t, text=x, resolves=r, status=s, date=TODAY), open(f'{OUT}/amendments/{i}.json', 'w'), ensure_ascii=False)

def arch(id, title, path, kind):
    json.dump(dict(id=id, title=title, kind=kind, date=TODAY, text=open(path).read()), open(f'{OUT}/archive/{id}.json', 'w'), ensure_ascii=False)
arch('instrument-v2_3', 'Scoring Instrument v2.3', '/home/claude/tt/test3/instrument_v2_3.md', 'instrument')
arch('rater-brief-v2_3', 'Rater brief, Test #3 (Instrument v2.3)', '/home/claude/tt/test3/rater_brief_v2_3.md', 'brief')
arch('independent-audit-1', 'Independent audit of Instrument v2.2 (45 findings, JSON)', '/home/claude/tt/selfaudit/independent_audit.json', 'audit')
arch('backtest-protocol-v0_1', 'Disguised known-outcome backtest protocol v0.1', '/home/claude/tt/selfaudit/BACKTEST_PROTOCOL_v0_1.md', 'protocol')
print('ok', len(G), 'issues;', len(A), 'amendments')
