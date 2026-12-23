"""Ledger records from the second independent audit (IB-01..IB-25 plus its verdicts on IA-01..IA-45),
Inter-Rater Test #3 results, and Instrument v2.4. Every IB finding is stored inside a master issue."""
import json, os, glob
OUT = '/home/claude/tt/ledger/out5'
for d in ('issues', 'amendments', 'archive', 'meta'): os.makedirs(f'{OUT}/{d}', exist_ok=True)
TODAY = '2026-12-20'
AU = json.load(open('/home/claude/tt/selfaudit/independent_audit_2.json'))
NEW, PRIOR = AU['new'], {p['id']: p for p in AU['prior']}

def ib(n):
    x = NEW[n - 1]
    return dict(key=f'IB-{n:02d}', source='Second independent audit, of Instrument v2.3 (20 Dec)', severity=x['severity'], title=x['title'], file='instrument_v2_3',
                line=None, quote=x.get('quote', '')[:300], explanation=x['explanation'], fix=x['suggested_fix'], confidence=x.get('confidence', ''))
def pv(i):
    p = PRIOR[i]
    return dict(key=f'{i}-recheck', source='Second audit verdict on a first-audit finding', severity='major', title=f'{i}: {p["verdict"]}', file='instrument_v2_3',
                line=None, quote='', explanation=p['note'], fix='', confidence='')

G = [
 ('TT-075', 'My "tempo restored to v3" was a second misreading of v3', 'critical', 'State map', 'Fixed (proposed)',
  'v2.3 set tempo ω = Φ ÷ θ and used θ as the line between Controlled and Laminar. In v3, ω = Φ/τ is measured against "one Thread per cycle" (L1003–L1015); Controlled and Laminar must BOTH clear θ (L4009–L4011); and the Rupture Law applies at any integrity level (L2826). Checked against the v3 text on 20 Dec: the auditor is right.',
  'Two of the best states were defined by the wrong comparison, and the A-028 changelog stated something false.', 'I designed from the Rupture Law and the state-map line, without reading the ω section and the outcome classification together.',
  'v2.4: the Controlled vs Laminar split is reported as undetermined ("Emergent: Controlled or Laminar") until v3\'s tempo has a scale-free measure (hypothesis H-4); the rupture flag Φ > θ is applied at every integrity level.',
  'A-033', [('ib', 1), ('ib', 2), ('ib', 25), ('pv', 'IA-04')]),
 ('TT-076', 'The 0.75 gate collapsed the integrity axis (Test #3: 18 of 18 failures)', 'critical', 'Measurement', 'Fixed (proposed)',
  'With the gate at Seals 1 and 2 ≥ 0.75, every one of 18 rater-system scorings in Test #3 failed the gate, including Pfizer at Ω_Q 0.725, so every system was "Low integrity" and Apple came out as Entropic Dissolution. Main cause: Seal 2 scored 0.625 ("silent") on four systems because dossiers rarely document pay or mandates.',
  'An axis that is always Low carries no information; five of nine states became unreachable, and predictions would pile into decay states, biasing the k test against the theory.',
  'I took v3\'s "fully present" (L301) literally without checking how often real evidence meets it; v3\'s operative claim (L265) is about fundamentally contradictory load-bearing axioms.',
  'v2.4: gate at Seal 1 ≥ 0.50 and Seal 2 ≥ 0.50; under the current anchors ≤ 0.25 means a conflict touching a core commitment, which is v3\'s L265 failure. Gate Edge only when a seal straddles 0.50; spread check never revives a firmly failed gate.',
  'A-034', [('ib', 3), ('ib', 4), ('ib', 5), ('ib', 21), ('pv', 'IA-10'), ('pv', 'IA-30')]),
 ('TT-077', 'Bottom-up seal scoring created a documentation-driven downward bias', 'major', 'Measurement', 'Fixed (proposed)',
  'One fact could set a deficit, with no materiality floor; Seal 4\'s late-correction deficit had no window; positive levels presupposed a problem, so a clean Node could score below a flawed-but-acknowledged one; "core" and "unresolved" were undefined; generic disclosure scored below silence on Seal 3.',
  'Scores tracked how much the dossier said, not the system.', 'Fix for the upward bias (TT-063) overshot.',
  'v2.4: materiality rule; definitions of core and unresolved; "no deficit evidenced" = 0.75 (dossiers must search for tensions), 1.00 needs positive evidence, unknown level withdrawn; Seal 3 defined by unhedged dependencies; Seal 4 late correction within the last 8 τ.',
  'A-035', [('ib', 6), ('ib', 7), ('ib', 8), ('ib', 9), ('pv', 'IA-06')]),
 ('TT-078', 'Density cannot yet be scored reproducibly from the dossiers', 'major', 'Measurement', 'In design',
  'Density is scored against peers, but dossiers contain no peer data and the rater brief declared a reference frame only for D; raters must use outside knowledge or default to 0.50. v3 defines Density as a count of active Threads, which the anchor does not count. D\'s 0.50 = "median peer" makes High D depend on the author-chosen peer set.',
  'Δ agreement in Test #3 (6/6) may rest on shared outside knowledge of Claude raters, not on the dossier.', 'The dossier format was designed before Density had its own measure.',
  'v2.4 lets raters use general knowledge of the peer set for the comparison only and say so. Next: dossier brief v2 with a peer-comparison section (three named peers, same metrics) and a Thread inventory (A-037).',
  'A-037', [('ib', 10), ('ib', 11), ('ib', 24)]),
 ('TT-079', 'Flux claim-rule gaps (public programmes, periods, guidance, rates, leakage)', 'major', 'Measurement', 'In design',
  'Skip rule (b) stripped macro data from Türkiye\'s pool (rater A counted 6 claims, others 10: the only claim-pool disagreement in Test #3); "previous period" was undefined; "target hit" vs "outside guided range" overlap; the end of the "first fact" is undefined; the 3 pp rule is level-biased; consensus figures leaked into comparisons.',
  'Flux was rater-dependent for public programmes and partly exposed raters to baseline-like forecasts.', 'Rules were written with companies in mind.',
  'v2.4 fixes the macro skip (the policy authority\'s own target indicators count), defines the comparison period (year-on-year first, then own guidance) and bans consensus as a comparison. Still open: target vs guidance overlap, first-fact boundary, level-relative rate threshold.',
  'A-036', [('ib', 12), ('ib', 15), ('ib', 16), ('ib', 17), ('ib', 18), ('ib', 19)]),
 ('TT-080', 'Downstream and official-score procedures were incomplete', 'major', 'Measurement', 'Fixed (proposed)',
  '"Insufficient" Φ and Ω_Q had no consequences; medians and majority votes were not defined when scorers\' claim pools differ; "every axis uses the same window" contradicted the 8 τ seal windows.',
  'Official states could not be computed unambiguously.', 'Procedure written before a real disagreement occurred.',
  'v2.4: insufficient Φ → rupture flag n/a; insufficient Ω_Q → no state, s = 0; majority vote per bullet on skip/count then class; medians of seal low/high carried for the Edge rule. Window wording to be tidied (seals legitimately look back 8 τ).',
  'A-029', [('ib', 13), ('ib', 14), ('ib', 22)]),
 ('TT-081', 'Power target ignored abstentions', 'major', 'Validation', 'Fixed (proposed)',
  'A-025\'s 50–120 entry target assumed every entry carries a signal, but state sets near cut-offs produce s = 0 abstentions, which add no information.',
  'The real number of entries needed is higher, by the abstention rate.', 'Power calculation done before the abstention rule existed.',
  'A-025 now counts only non-abstaining entries toward the target, and every report shows the abstention rate.', 'A-025', [('ib', 20)]),
 ('TT-082', 'Capacity α̂ = 0.75 can double-count evidence that also lowers Seal 1', 'minor', 'Measurement', 'Open',
  'Commitments cut for lack of capacity lower α̂ and can also be scored as a Seal 1 conflict.', 'The same fact lowers two inputs.', 'Overlapping definitions.',
  'Proposed: a fact used for α̂ = 0.75 cannot also set a Seal 1 deficit unless the dossier shows a separate conflict.', '—', [('ib', 23)]),
 ('TT-083', 'Writer controls, boundary checks and the self-score rescore are still not done', 'major', 'Validation method', 'In design',
  'Second audit: IA-25 (dossier writer can steer Flux), IA-27 (author-set boundaries cannot be challenged) and IA-13 (self-score not rescored) are not fixed. Under v2.4, the project self-score (Seals 1 and 2 at 0.50) passes the gate exactly at the line, so it is on the Edge.',
  'Upstream steering of results remains possible.', 'These need new procedures, not instrument edits.',
  'A-037 dossier brief v2 (one fact per bullet, fixed comparison order, standard metrics per domain); ≥ 3 independent dossiers per system for writer variance; one alternative-boundary scoring per system.',
  'A-037', [('pv', 'IA-25'), ('pv', 'IA-27'), ('pv', 'IA-13')]),
 ('TT-084', 'Agreement can be inflated by a degenerate axis', 'major', 'Validation method', 'Fixed (proposed)',
  'Test #3 had the best state agreement ever (5 of 6 unanimous), but only because the integrity axis was Low for every system. Agreement on a constant is not reliability.',
  'Reliability reports could look good exactly when the instrument is broken.', 'Tests reported agreement without checking whether each axis varies.',
  'Every rater test now reports, per axis, the share of systems on each side of the cut. An axis on one side for every system flags the test "degenerate on that axis", and its state agreement is not counted.',
  'A-038', []),
 ('TT-085', 'Dossiers rarely document incentives, leaving Seal 2 to silence', 'major', 'Validation method', 'In design',
  'Seal 2 was 0.625 ("silent") on four of six systems in Test #3: the dossier brief never asked for pay, ownership, mandate or coalition facts.',
  'Seal 2 drives the gate, so a dossier gap decided the state map.', 'The dossier brief was designed before the Seal-Grid.',
  'A-037: dossier brief v2 adds a "Governance and incentives" section (executive pay links, ownership, mandates, coalition or labour agreements, each dated and sourced).',
  'A-037', []),
]
for n, (id, title, sev, area, st, what, why, root, fix, am, mem) in enumerate(G):
    fs = [ib(k) if t == 'ib' else pv(k) for t, k in mem]
    d = dict(id=id, order=74 + n, title=title, severity=sev, area=area, status=st, what=what, why=why, root_cause=root, fix=fix, amendment=am,
             documents=['instrument_v2_3', 'instrument_v2_4'], finding_count=max(1, len(fs)), findings=fs, opened=TODAY,
             fixed_proposed=(TODAY if st == 'Fixed (proposed)' else ''), verified='', verification='')
    json.dump(d, open(f'{OUT}/issues/{id}.json', 'w'), ensure_ascii=False)
used = sorted(k for g in G for t, k in g[10] if t == 'ib'); assert used == list(range(1, 26)), used

A = [
 ('A-033', 'Tempo undetermined; rupture flag at any integrity (supersedes A-028)', 'Controlled vs Laminar is reported as "Emergent: Controlled or Laminar" until v3\'s tempo ω = Φ/τ (against one Thread per cycle) has a scale-free measure (H-4). The rupture flag Φ > θ, θ = Ω_eff × α̂, is computed at every integrity level, per v3\'s Rupture Law (L2826): under High Ω it means "at capacity, sudden transition due", under Low Ω "rupture from internal collapse".', ['TT-075', 'TT-064', 'TT-006'], 'Fixed (proposed)'),
 ('A-034', 'Minimum Viable Seal gate at 0.50 (revises A-021)', 'Gate passes if Seal 1 ≥ 0.50 and Seal 2 ≥ 0.50: no conflict touching a core commitment, no top-level misalignment harming execution (v3 L265). Gate on the Edge only when a seal\'s range straddles 0.50. A firmly failed gate is never revived by the spread check. Reason for the change: the 0.75 gate failed 18/18 scorings in Test #3.', ['TT-076', 'TT-065', 'TT-051'], 'Fixed (proposed)'),
 ('A-035', 'Seal procedure v3 (revises A-027)', 'Definitions of core and unresolved; materiality rule; deficit levels checked bottom-up; no evidenced deficit = 0.75; 1.00 needs positive evidence; contested facts = midpoint; missing dossier sections 6 or 7 = insufficient. Seal 3 by unhedged dependencies; Seal 4 late correction within 8 τ.', ['TT-077', 'TT-063'], 'Fixed (proposed)'),
 ('A-036', 'Claim rule fixes (revises A-030)', 'Macro data count when the Node is the authority that targets them; comparison precedence year-on-year then own guidance; analyst consensus never a comparison; fewer than 8 claims = Φ insufficient.', ['TT-079', 'TT-066'], 'Fixed (proposed)'),
 ('A-037', 'Dossier brief v2', 'One fact per bullet; fixed comparison order; standard metrics per domain; new sections "Peer comparison" (three named peers, same metrics) and "Governance and incentives"; a Thread inventory (live products, programmes, pipeline, instruments); consensus forecasts kept in a separate section that raters never receive. Writer variance measured with ≥ 3 dossiers per system.', ['TT-078', 'TT-083', 'TT-085', 'TT-067'], 'In design'),
 ('A-038', 'Degenerate-axis check for rater tests', 'Every rater test reports, per axis, how many systems fall on each side of the cut. If an axis is on one side for every system, the test is flagged degenerate on that axis and its state agreement is not counted as reliability.', ['TT-084'], 'Fixed (proposed)'),
]
for n, (i, t, x, r, s) in enumerate(A):
    json.dump(dict(id=i, order=32 + n, title=t, text=x, resolves=r, status=s, date=TODAY), open(f'{OUT}/amendments/{i}.json', 'w'), ensure_ascii=False)

def arch(id, title, path, kind):
    json.dump(dict(id=id, title=title, kind=kind, date=TODAY, text=open(path).read()), open(f'{OUT}/archive/{id}.json', 'w'), ensure_ascii=False)
arch('instrument-v2_4', 'Scoring Instrument v2.4', '/home/claude/tt/test3/instrument_v2_4.md', 'instrument')
arch('rater-brief-v2_4', 'Rater brief, Test #4 (Instrument v2.4)', '/home/claude/tt/test3/rater_brief_v2_4.md', 'brief')
arch('independent-audit-2', 'Second independent audit, of Instrument v2.3 (JSON)', '/home/claude/tt/selfaudit/independent_audit_2.json', 'audit')
arch('analysis-test3-script', 'Analysis script, Inter-Rater Test #3', '/home/claude/tt/scripts/analyze_test3.py', 'script')
for r in ['A', 'B', 'C', 'dupA', 'dupB', 'dupC']:
    arch(f'test3-rater-{r}', f'Test #3 raw scores, rater {r} (Claude-family)', f'/home/claude/tt/test3/raters/{r}.json', 'test data')
for f in sorted(glob.glob('/home/claude/tt/test3/rate/dossier_*.md')):
    b = os.path.basename(f)[8:-3]
    arch(f'dossier-{b}-2026-12-20', f'Dossier ({b}), 20 Dec 2026, rater copy without section 9', f, 'dossier')

rows = [
 ['Apple', '0.40/0.35/0.30', '0.10', '0.65/0.55/0.60', '0.10', '0.40/0.40/0.40', '0.00', '0.675/0.725/0.675', '0.05', 'Entropic Dissolution ×3', 'Optimized Stagnation'],
 ['Pfizer', '0.40/0.50/0.45', '0.10', '0.70/0.65/0.70', '0.05', '0.313/0.313/0.312', '0.00', '0.725/0.725/0.725', '0.00', 'Entropic Diss. ×2, Novel ×1', 'Optimized Stagnation'],
 ['Disney', '0.70/0.70/0.70', '0.00', '0.65/0.70/0.70', '0.05', '0.357 ×3', '0.00', '0.625/0.600/0.625', '0.025', 'Novel Outcome ×3', 'Emergent (Controlled or Laminar)'],
 ['Nike', '0.30/0.35/0.30', '0.05', '0.50/0.55/0.55', '0.05', '0.20 ×3', '0.00', '0.625/0.475/0.600', '0.15', 'Entropic Dissolution ×3', 'Optimized Stagnation'],
 ['Türkiye', '0.60/0.65/0.60', '0.05', '0.65/0.65/0.70', '0.05', 'insuff./0.30/0.40', '— (pool differed)', '0.425/0.400/0.400', '0.025', 'Novel Outcome ×3', 'Novel Outcome + rupture flag'],
 ['Walmart', '0.55/0.55/0.50', '0.05', '0.70/0.70/0.75', '0.05', '0.357/0.429/0.429', '0.072', '0.650/0.725/0.600', '0.125', 'Novel Outcome ×3', 'Emergent (Controlled or Laminar)'],
]
meta = dict(order=3, title='Inter-Rater Test #3 (Claude-family raters only) — Instrument v2.3, fresh dossiers',
 summary='Six fresh dossiers (20 Dec), three blind Claude raters (A opus, B sonnet, C opus); consensus-forecast section removed from rater copies. Pass = spread ≤ 0.10: D 6/6, Density 6/6, Flux 5/6 (identical claim pools on 5 systems), Ω_Q 4/6 (Nike 0.15, Walmart 0.125). No rater offsets (means 0.621/0.608/0.604). The Minimum Viable Seal gate at 0.75 failed 18/18 scorings, so the integrity axis was degenerate and the 5/6 state agreement does not count (A-038). Right-hand column: official state recomputed from the medians under the v2.4 gate (0.50) and rupture rule, not re-rated. Writer variance (independent second dossiers): Apple Ω_Q 0.725 vs 0.625, Density 0.60 vs 0.50, same state; Türkiye Γ 0.933 vs 0.667 (crisis vs turbulent), same state.',
 columns=['System', 'D A/B/C', 'D spr', 'Δ A/B/C', 'Δ spr', 'Φ A/B/C', 'Φ spr', 'Ω_Q A/B/C', 'Ω_Q spr', 'States as rated (v2.3)', 'Official, recomputed under v2.4 rules'],
 rows=rows,
 caveats='All raters are Claude models: agreement shows one model family reads the rules the same way, not independent reliability, and nothing about truth. Density may lean on raters\' shared outside knowledge of peers (TT-078). Writer variance rests on two systems only. The v2.4 column is mechanical recomputation from v2.3 inputs; v2.4 changes seal scoring, so Test #4 re-rates properly.')
json.dump(meta, open(f'{OUT}/meta/test3.json', 'w'), ensure_ascii=False)
print('ok', len(G), 'issues;', len(A), 'amendments;', len(os.listdir(f'{OUT}/archive')), 'archive docs')
