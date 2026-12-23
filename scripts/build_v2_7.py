"""Builds Instrument v2.7 from v2.6 (Fable re-check, 22 Dec 2026). Every replacement must match exactly once."""
B='/home/claude/tt/'
s=open(B+'test6/instrument_v2_6.md').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep('Scoring Instrument v2.6 (Amendment Batches 1–7, provisional)','Scoring Instrument v2.7 (Amendment Batches 1–8, provisional)')
rep('Changes from v2.5 (Inter-Rater Test #5, 21 Dec 2026):','''Changes from v2.6 (re-check on 22 Dec 2026; v2.6 was never used in a test):
- **Flux now follows v3's own counting rule** (v3 L1852–L1856, L1912, L1946): new Threads entering in the window ÷ active Threads, where new Threads are newly active inventory items, changes of top decision-makers AND discrete new external developments. v2.6 counted inventory items only. Flux is divided by the window length so that dossiers written late in a quarter are not inflated. (A-045)
- **Divergence anchors are absolute** and no anchor sits on the 0.50 cut-off: High D now means "at least two distinct logics at material scale", decided as a yes/no question first. The old anchors mixed "number of logics" with "relative to the median peer". (A-044)
- **Seal 1:** a core commitment is one marked ANCHOR in dossier section 2. A goal the Node has itself paused or put under review while keeping another is a resolved conflict (scored under Seal 4), unless the goal that gave way is an ANCHOR. (A-046)
- **Edge rule:** the gate and the Ω_Q threshold are flipped separately; a gate on the Edge cannot make Ω High when Ω_Q is clearly below its threshold. (A-047)
- The rupture flag is still computed but is uncalibrated and carries no weight. New-Thread counts per quarter are recorded for the tempo hypothesis (H-4).

Changes from v2.5 (Inter-Rater Test #5, 21 Dec 2026):''')
rep('up to the dossier date ("the current τ").','up to the dossier date ("the current τ"). **Window length w** = (dossier date − first day of the latest reported quarter) ÷ 91 days, to two decimals, never below 1.00.')
old_d=s[s.index('## 1. Divergence D (0–1)'):s.index('## 2. Density')]
new_d='''## 1. Divergence D (0–1)
How different the logics of the Node's principal components are from one another (business lines, constituencies, inputs, policy instruments). D is scored on the Node's own make-up; peers are not part of this scale. Cite at least two facts.

**Step 1 — count distinct logics.** A component counts as a distinct logic only if it has its own customers or constituency, its own revenue or funding model, and its own decision-makers, and makes up at least 10% of revenue or budget. For a public body or programme, a component is a distinct logic only if it has its own legal mandate AND its own decision body (several instruments set by one board under one mandate are variants of one logic; a finance ministry and an independent central bank acting in one programme are two). A new channel or product line inside the same model is not a distinct logic. Record each candidate component and which criteria it meets in `D_components`.

**Step 2 — score from the count.**
- 0.10 one logic; all components serve one model.
- 0.30 one logic with minor variants (other components fail two or more criteria).
- 0.40 one dominant logic plus a second component that fails exactly one criterion.
- 0.60 two distinct logics at material scale.
- 0.75 three or more distinct logics at material scale.
- 0.90 radically heterogeneous components that share almost no logic.
Use 0.50 only when the dossier does not let you decide whether a second component meets the test; say which criterion is undecidable. Score to two decimals. **High D** means D ≥ 0.50. **Over-divergence flag** if D ≥ 0.85.

'''
rep(old_d,new_d)
rep('compared with the same reference frame as D.','compared with the declared reference frame of direct peers.')
old_f=s[s.index('### 3a. Flux Φ'):s.index('### 3b. Volatility V')]
new_f='''### 3a. Flux Φ (0 upward): new Threads entering ÷ active Threads, per quarter (v3 L1852–L1856, L1912)
1. **N_active** — go through dossier section 10 in order. An item is active if its status is "in use" or "in development with resources". Skip items that are announced only or running off, and skip an item that is part of one already counted.
2. **N_new** — count each of these once, only if it is dated within the current τ:
   - (i) **new activities:** section-10 items that FIRST became active within the current τ, by the date the dossier gives. Growth, renewal, a changed target or a new price for an existing item is not new. An active item with no date is not new; list it in `undated`.
   - (ii) **new decision-makers:** changes of top decision-makers taking effect within the current τ (section 9).
   - (iii) **new external developments:** section-8 bullets that are discrete events first occurring within the current τ (a law, ruling, tariff, sanction, competitor launch or exit, shock). Continuing conditions, statistics and peers' results are not counted. Two bullets about one event count once.
3. **Φ = N_new ÷ (N_active × w)** (three decimals; w is the window length from section 0). Also report **Φ_int**, using only (i) and (ii), and the raw count **N_new ÷ w** (new Threads per quarter).
4. Φ is "insufficient" if N_active < 8, or if more than a quarter of active items are undated. Then there is no rupture flag.

'''
rep(old_f,new_f)
rep('0. **Definitions.** A *core* commitment is one the Node itself presents as its main strategy or policy anchor in dossier section 2, or whose failure would change its business model or policy regime; every other commitment is non-core.','0. **Definitions.** A *core* commitment is one marked ANCHOR in dossier section 2; every other commitment is non-core.')
rep('5. **No double use:**','5. **Paused or reviewed goals:** when the Node has itself paused, dropped or put a goal under review while keeping another, it has stated which one gives way. That conflict is resolved for Seal 1, and the retreat is scored under Seal 4 (was it late or forced?). Exception: if the goal that gave way is marked ANCHOR, score Seal 1 at 0.25.\n6. **No double use:**')
rep('6. If the dossier lacks section 6','7. If the dossier lacks section 6')
rep('- **Rupture flag (v3 Rupture Law, any integrity level):** set if Φ > θ. If Φ is insufficient, the flag is "n/a".','- **Rupture flag (v3 Rupture Law, any integrity level):** set if Φ > θ. If Φ is insufficient, the flag is "n/a". **The flag is uncalibrated:** it is recorded for later calibration against known ruptures and has no effect on the state or on any prediction.')
rep('''  - Seal 1 or Seal 2 has low < 0.50 ≤ high (gate on the Edge).
''','''  - Seal 1 or Seal 2 has low < 0.50 ≤ high (gate on the Edge).
  The Ω_Q threshold and the gate are separate Edge items: Ω is High only when Ω_Q ≥ max(0.50, Γ) AND the gate passes, under whichever alternatives are being tried.
''')
rep('List in `state_set` every state obtained by flipping any combination of Edge axes, the point state included.','List in `state_set` every state obtained by flipping any combination of Edge items (D, Δ, the Ω_Q threshold, the gate), the point state included.')
rep('and recompute V. Do the same for each section-10 item (active or not, then new or not) and recompute Φ.','and recompute V. For Flux, take the median of the scorers\' N_active and of each of the three N_new counts, and recompute Φ.')
open(B+'test6/instrument_v2_7.md','w').write(s)
print(len(s))
