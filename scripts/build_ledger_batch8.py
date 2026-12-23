"""21 Dec 2026, Test #5 complete: instrument v2.6, dossier brief v3, TT-093..TT-097, A-040..A-043, updates, archive."""
import json,os,re,glob
B='/home/claude/tt/'; OUT=B+'ledger/out8/'; T='2026-12-21'
for d in ('issues','amendments','archive','meta','log'): os.makedirs(OUT+d,exist_ok=True)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
# --- Instrument v2.6
s=open(B+'test5/instrument_v2_5.md').read()
s=rep(s,'Scoring Instrument v2.5 (Amendment Batches 1–6, provisional)','Scoring Instrument v2.6 (Amendment Batches 1–7, provisional)')
s=rep(s,'Changes from v2.4 (Inter-Rater Test #4','''Changes from v2.5 (Inter-Rater Test #5, 21 Dec 2026):
- **Flux is measured on the inventory (dossier section 10), as v3 defines it** (new active Threads ÷ total active Threads, v3 L579). The old section-3 claim share is kept as a separate, secondary quantity called **Volatility V**; it is not Flux and never enters the rupture flag. (A-042)
- **A split gate is an Edge.** If the three scorers disagree on whether the MVS gate passes, integrity is on the Edge. v2.5 reported a 2–1 split as certain. (A-040)
- Divergence: for public bodies, instruments set by one decision body under one mandate are variants of one logic. (A-043)

Changes from v2.4 (Inter-Rater Test #4''')
s=rep(s,'(or, for a policy programme, is a separately mandated instrument)','(or, for a public body, has its own legal mandate AND its own decision body: several instruments set by one board under one mandate are variants of one logic, so D is below 0.50)')
s=rep(s,'''## 3. Flux Φ (0–1): the share of Threads that is new — claim rule
The claim pool''','''## 3. Flux Φ and Volatility V
### 3a. Flux Φ (0–1): the share of active Threads that is new (v3 L579)
Use dossier section 10 only. Go through its items in order.
1. **Active** = status "in use" or "in development with resources". Skip items that are announced only or running off, and skip an item that is part of one already counted.
2. **New** = the item first became active within the current τ, by the start date the dossier gives. Growth, renewal, a changed target or a new price for an existing item is not new. An item with no start date is counted as active, not new, and listed in `undated`.
3. **Φ = N_new ÷ N_active** (three decimals). If N_active < 8, or more than a quarter of active items are undated, Φ is "insufficient" and there is no rupture flag.

### 3b. Volatility V (0–1): the share of section-3 facts showing a large change (secondary, reported only)
V is scored by the claim rule below. Wherever that rule says Φ, read V. It measures how strongly results are moving, not how many Threads are new.
The claim pool''')
s=rep(s,'3. **Φ = N_novel ÷ N_claims** (three decimals). If fewer than 8 claims are counted, Φ is "insufficient": no rupture flag can be computed.','3. **V = N_novel ÷ N_claims** (three decimals). If fewer than 8 claims are counted, V is "insufficient".')
s=rep(s,'max(0.05, 1/N_claims) of θ','max(0.05, 1/N_active) of θ')
s=rep(s,'then on class among scorers who counted it. Recompute Φ from that pool.','then on class among scorers who counted it, and recompute V. Do the same for each section-10 item (active or not, then new or not) and recompute Φ.')
s=rep(s,'unless the MVS gate fails firmly (median Seal 1 or Seal 2 high < 0.50), in which case Ω stays Lo.','unless all three scorers fail the MVS gate, in which case Ω stays Lo. **Split gate (A-040):** if the scorers disagree on whether the gate passes, Ω is on the Edge whatever the median says.')
open(B+'test6/instrument_v2_6.md','w').write(s)
# --- Dossier brief v3
b=open(B+'test5/dossier_brief_v2.md').read()
b=rep(b,'trend over 4–6 periods where available).','trend over 4–6 periods where available). **At least 12 bullets must report the latest quarter or something dated after it.**')
b=rep(b,'each with its status (in use / in development with resources / announced only / running off).','each with its status (in use / in development with resources / announced only / running off) **and the date it first reached that status** (write "date not found" if you cannot find it). List at least 12 items where the system has them, and do not leave out items because they are old or routine.')
b=rep(b,'Mark which ones the system presents as its main strategy or anchor.','Mark which ones the system presents as its main strategy or anchor. **Check the latest annual report, the latest results release and the latest investor or policy presentation, and report any stated goal that was dropped, paused, changed or put under review in the last 8 quarters.**')
b+='''
---
# Merge procedure (A-041; for the coordinator, never shown to dossier writers)
1. Two writers research each system independently, with no contact.
2. A separate merger, who sees no scores, builds one dossier. Every sourced fact from either is kept, duplicates are joined, and conflicts are shown side by side with both sources. The merger adds no facts and no judgments.
3. Facts found by only one writer are marked in a coordinator-only list. If one has a primary source it stays; otherwise it is checked before use.
4. Scorers see only the merged dossier, without the marks and without section 14.
'''
open(B+'test6/dossier_brief_v3.md','w').write(b)
W=lambda p,d: json.dump(d,open(OUT+p+'.json','w'),ensure_ascii=False)
def issue(id,o,title,sev,area,st,what,why,root,fix,am,ver=''):
    W('issues/'+id,dict(id=id,order=o,title=title,severity=sev,area=area,status=st,what=what,why=why,root_cause=root,fix=fix,amendment=am,documents=['instrument_v2_5','test5'],finding_count=1,
     findings=[dict(key='T5',source='Inter-Rater Test #5 (21 Dec)',severity=sev,title=title,file='analysis_test5',line=None,quote='',explanation=what,fix=fix,confidence='high')],opened=T,fixed_proposed=T if st=='Fixed (proposed)' else '',verified='',verification=ver))
issue('TT-093',92,'A 2–1 split on the integrity gate was reported as certain','major','State map','Fixed (proposed)',
 'Altria (dossier a): raters A and C scored Seal 1 at 0.25 (gate fails), rater B 0.75 (gate passes). The official rule took the median, called the failure "firm" and reported Baseline Decay alone, although Ω_Q spread was 0.15 and one rater had Stable Equilibrium. The other two Altria dossiers gave Stable Equilibrium, so the deterioration signal went from −1 to +1.',
 'A wrong-way signal at full strength is worse than an abstention.','The "firm fail" exception in section 7 looked at the median seal range, not at whether the scorers agreed.',
 'A-040: a split gate puts integrity on the Edge. Recomputed on all 16 scored dossiers (Tests #4–#5): it changes one, Altria a, to "between Baseline Decay and Stable Equilibrium" (signals 0/−1/0). Cost: one more abstention each on question types A and C (4→5 and 5→6 of 16).','A-040','Recomputed on existing data only; needs a fresh test.')
issue('TT-094',93,'One fact found by one researcher flipped a system\'s state','major','Validation method','In design',
 'Only dossier a of Altria reported that the company put its U.S. smoke-free goals "under reassessment" on 28 Jan 2026 (0 mentions in b and c). Two of three raters read that as a conflict touching a core commitment, which failed the gate. The three writers also marked different goals as the anchor. On numbers the dossiers agree (Altria D 0.00, Δ 0.05, Ω_Q 0.10 spread); on state they do not. Con Edison also moved, between Optimized Stagnation (on the edge) and Stable Equilibrium, and Γ was 0.30 vs 0.50 because writers described its environment differently.',
 'Results depend partly on who did the research, even for quiet companies. This reverses the encouraging partial result from dossiers b and c.','A single dossier is a sample of the facts, and the seal rule takes the lowest evidenced deficit, so one extra or missing fact can decide a seal.',
 'A-041: two independent writers per system, merged into one fact pool before scoring; dossier brief v3 also requires a search for goals dropped, paused or put under review.','A-041')
issue('TT-095',94,'Flux was measuring how much results moved, not how much was new','critical','Measurement','In design',
 'v3 defines Flux as new active Threads ÷ total active Threads (L579). Instrument v2.2–v2.5 measured the share of section-3 facts that are "novel", and dossier section 3 holds mainly financial metrics. Across the 16 dossiers of Tests #4–#5, only 14 of 173 novel ratings (8%) were new events or commitments; 112 (65%) were changes of 20% or more and 47 (27%) reversals or guidance changes. Rivian\'s Φ of 0.80 is 0.06 if only new events count; WBD\'s 0.57 is 0.07.',
 'Every Flux value and rupture flag so far describes volatility of results. The good agreement on Flux (5/6, 6/6) was agreement on the wrong quantity. Small, fast-changing organisations were pushed towards "rupture" by growth alone.','The A-026 fix separated Flux from Density but kept the claim pool, which holds metrics; new Threads are listed in section 10, which Flux never read.',
 'A-042: score Flux on the section-10 inventory (items that became active this quarter ÷ active items); keep the old quantity as Volatility V, reported separately and kept out of the rupture flag. Needs start dates, which dossier brief v3 now requires. States are unaffected: Flux does not enter the grid.','A-042')
issue('TT-096',95,'Divergence rule does not fit public bodies (Bank of Japan 0.40 vs 0.55)','minor','Measurement','Fixed (proposed)',
 'Raters A and C treated the policy rate, bond purchases and ETF sales as separate logics (D 0.55); rater B saw one board and one constituency (0.40). The spread of 0.15 is the only D failure in Test #5, and the state flipped with it.',
 'The distinct-logic test (customers, revenue model, 10% of revenue) has no clear meaning for a central bank.','The policy clause ("a separately mandated instrument") was ambiguous.',
 'A-043: a component of a public body is a distinct logic only with its own legal mandate and its own decision body.','A-043')
issue('TT-097',96,'I reported two conclusions from partial data that the full data overturned','minor','Process','Fixed (proposed)',
 'Before the main set finished I reported (1) that results looked independent of who writes the dossier and (2) that under high integrity the rupture flag cannot fire because Flux never exceeds 0.43. The full set contradicts both: Altria\'s state changed with the writer, and Flux reached 0.81, with the flag firing in all six Rivian and WBD scorings, including two scored High Ω (Rivian by rater C, WBD by rater B).',
 'The author plans from these reports.','Partial results were described as findings; the systems still missing were the volatile ones.',
 'Rule: while a test is incomplete, report progress and raw numbers only; no causes and no conclusions until every planned file is in.','—')
A=[('A-040','Split gate counts as an Edge','If the three scorers disagree on whether the Minimum Viable Seal gate passes, integrity is on the Edge and the state set holds both outcomes. Replaces the "firm fail" exception with "all three scorers fail". In Instrument v2.6 §7.',['TT-093'],'Fixed (proposed)'),
('A-041','Two researchers, one merged dossier','Two independent writers per system; a merger who sees no scores joins every sourced fact and shows conflicts side by side; scorers see only the merged dossier. Dossier brief v3 also requires a check for goals dropped, paused or under review. Untested.',['TT-094','TT-054','TT-083'],'In design'),
('A-042','Flux measured on the inventory; old measure renamed Volatility','Φ = section-10 items that became active in the current quarter ÷ active items, matching v3 L579. The section-3 claim share becomes Volatility V, reported but not used in the rupture flag. Amends A-036. In Instrument v2.6 §3. Until the flag is calibrated, its override in Direction Table v1 (A-039) is suspended. Untested.',['TT-095','TT-089'],'In design'),
('A-043','Divergence for public bodies','A component counts as a distinct logic only if it has its own legal mandate and its own decision body; instruments under one board and mandate are variants, so D < 0.50. In Instrument v2.6 §1.',['TT-096','TT-090'],'Fixed (proposed)')]
for n,(i,t,x,r,st) in enumerate(A): W('amendments/'+i,dict(id=i,order=39+n,title=t,text=x,resolves=r,status=st,date=T))
# --- updates (merge)
U={'TT-054':dict(verification='Test #5 complete (Claude-family; three independent dossiers each for Altria and Con Edison, three raters each). Input spreads across writers: Altria D 0.00, Δ 0.05, Flux 0.11, Ω_Q 0.10; Con Edison D 0.05, Δ 0.10, Ω_Q 0.05, Γ 0.20. Official state NOT stable: Altria Baseline Decay (a) vs Stable Equilibrium (b, c). The earlier b-vs-c result was too optimistic. Cause and fix: TT-094, A-041.'),
'TT-086':dict(status='Verified',verified=T,verification='Test #5 main set (Claude-family): official Density High 3 / Low 3 (0.30–0.65), and Low in all four b/c official scores. The axis is not degenerate; the 12/12 High in Tests #3–#4 was mainly a sample of large incumbents. Spread ≤ 0.10 on 6/6. TT-078 (outside knowledge of peers) stays open.'),
'TT-087':dict(verification='Test #5 main set: abstentions A 2/6, B 3/6, C 1/6. Over all 16 scored dossiers under the v2.6 gate rule: A 5/16, B 5/16, C 6/16 (7/16 with the uncalibrated rupture flag switched off). 120 signal entries therefore need about 175–215 entries in all, if that rate holds.'),
'TT-089':dict(title='Rupture flag is uncalibrated (and was fed the wrong Flux)',severity='major',root_cause='CORRECTED 21 Dec after the full Test #5: the earlier claim that Flux never exceeds 0.43 and the flag is unreachable under High Ω was wrong. Flux reached 0.81 (Rivian) and 0.57 (WBD), and the flag fired in all six of those scorings, two of them High Ω. The deeper cause is TT-095: the quantity compared with θ was volatility of results, not v3 Flux.',fix='Measure Flux on the inventory (A-042), then calibrate against θ on historical ruptures in the backtest. Until then every rupture flag is reported as uncalibrated and carries no weight in predictions.'),
'TT-090':dict(verification='Test #5: with the v2.5 distinct-logic rule the raters agree within 0.05 on D for all five companies in the main set. The Bank of Japan does not (0.40 vs 0.55): see TT-096. Walmart itself has not been re-rated.'),
'TT-092':dict(status='Fixed (proposed)',fixed_proposed=T,verification='Second case in the Test #5 main set: Unilever had 7 countable claims for all three raters. Dossier brief v3 now requires at least 12 current-quarter bullets. Untested.'),
'TT-050':dict(verification='Found by the 4 Nov retest. Quantified 21 Dec on 48 scorings (Tests #4–#5, Claude-family): 31 of 48 (65%) have at least one axis within 0.05 of its cut-off (Density 17, Ω 11, D 9), while rater SD is 0.03–0.05. All three raters agree on the state for 6 of 16 dossiers, 0 of 6 in the Test #5 main set. Option (a), a probability for each state, was tried (soft_state.py). Rater-to-rater correlation of the signal: deterioration 0.61→0.69, breakthrough 0.71→0.71, discontinuity 0.68→0.78; but opposite-sign pairs did not fall (10 vs 16 of 144) and mean squared signal dropped on two of three question types. Mixed, exploratory, same data used to set the SDs: NOT adopted. To be run beside the hard rule in Test #6.')}
for k,v in U.items(): W('issues/upd_'+k,v)
an=json.load(open(B+'test5/analysis_test5.json'))['official']
M={r:{x['system']:x for x in json.load(open(f'{B}test5/raters/{r}_main.json'))} for r in 'ABC'}
import sys; sys.path.insert(0,B+'scripts')
from analyze_test4 import signal,norm_state,spread
from gate_split_v26 import official_v26
rows=[]
for sy,nm in (('altria','Altria'),('conedison','Con Edison'),('rivian','Rivian'),('boj','Bank of Japan'),('wbd','Warner Bros. Discovery'),('unilever','Unilever')):
    xs=[M[r][sy] for r in 'ABC']; o=official_v26(xs); j=lambda k:'/'.join(str(x[k]) for x in xs)
    rows.append([nm,j('D'),j('Delta'),j('phi'),f"{j('omega_q')} ({spread([x['omega_q'] for x in xs])})",'; '.join(norm_state(x['state']) for x in xs),an[sy]['state'],', '.join(o['state_set']),' / '.join({-1:'−1',0:'0',1:'+1'}[signal(o,q)] for q in 'ABC')])
W('meta/test5',dict(order=5,title='Inter-Rater Test #5 (Claude-family raters only) — Instrument v2.5, mixed sample, three dossiers for two systems',
 summary='Six new systems, three blind Claude raters. Pass = spread ≤ 0.10: D 5/6 (Bank of Japan 0.15), Density 6/6, Flux 5/6 (Bank of Japan 0.196), Ω_Q 5/6 (Altria 0.15). Unanimous state 0/6. All three axes split 3 High / 3 Low, so none is degenerate. So the inputs are read consistently, but the state label is not: 31 of 48 recent scorings sit within 0.05 of a cut-off. Writer variance: numbers within 0.11 except Con Edison Γ (0.20), but Altria\'s state changed with the dossier. Flux turned out to measure volatility, not new Threads (TT-095). Rupture flag fired for Rivian and WBD, uncalibrated.',
 columns=['System','D A/B/C','Δ A/B/C','Flux as then measured A/B/C','Ω_Q A/B/C (spr)','States A; B; C','Official state (v2.5)','State set (v2.6 gate rule)','s (A/B/C types, v2.6)'],rows=rows,
 caveats='All raters are Claude models: this shows agreement within one model family, not independent reliability, and nothing about truth. Unilever Flux is below the 8-claim minimum, so it counts as insufficient. The v2.6 columns are recomputed from v2.5 scores, not re-rated. Signals for Rivian and WBD include the uncalibrated rupture flag.'))
def arch(id,title,path,kind): W('archive/'+id,dict(id=id,title=title,kind=kind,date=T,text=open(B+path).read()))
arch('instrument-v2-5','Scoring Instrument v2.5','test5/instrument_v2_5.md','instrument'); arch('instrument-v2-6','Scoring Instrument v2.6 (untested)','test6/instrument_v2_6.md','instrument')
arch('rater-brief-v2-5','Rater brief for Test #5','test5/rater_brief_v2_5.md','brief'); arch('dossier-brief-v2-final','Dossier brief v2 (final, used in Test #5)','test5/dossier_brief_v2.md','brief'); arch('dossier-brief-v3','Dossier brief v3 and merge procedure (untested)','test6/dossier_brief_v3.md','brief')
for f in ('analyze_test5','soft_state','gate_split_v26','build_ledger_batch8'): arch('script-'+f.replace('_','-'),f+'.py','scripts/'+f+'.py','script')
for f in sorted(glob.glob(B+'test5/dossiers/*.md')): n=os.path.basename(f)[:-3]; arch('test5-dossier-'+n.replace('_','-'),'Test #5 dossier: '+n,'test5/dossiers/'+n+'.md','dossier')
for f in sorted(glob.glob(B+'test5/raters/*.json')): n=os.path.basename(f)[:-5]; arch('test5-rater-'+n.replace('_','-'),'Test #5 raw scores: '+n+' (Claude-family)','test5/raters/'+n+'.json','test data')
ver={'TT-054':2,'TT-086':2,'TT-087':1,'TT-089':2,'TT-090':1,'TT-092':1,'TT-050':1}
fl=[]
for p in sorted(glob.glob(OUT+'*/*.json')):
    c=p.split('/')[-2]; n=os.path.basename(p)[:-5]
    if c=='log': continue
    if n.startswith('upd_'): n=n[4:]; fl.append(dict(op='update',path=f'issues/{n}',file_path=p,ifVersion=ver[n]))
    else: fl.append(dict(op='set',path=f'{c}/{n}',file_path=p))
print(len(fl),sum(os.path.getsize(f['file_path']) for f in fl)); print(json.dumps(fl)); print(json.dumps(rows,ensure_ascii=False,indent=0))
