# Thread Theory — Scoring Instrument v2.6 (Amendment Batches 1–7, provisional)

Replaces the scoring steps of the Practitioner's Manual for NEW analyses. Every quantity is dimensionless and bounded in [0, 1]. Follow it exactly. Where it is ambiguous, make a call and record it in `hardest_judgment`.

Changes from v2.5 (Inter-Rater Test #5, 21 Dec 2026):
- **Flux is measured on the inventory (dossier section 10), as v3 defines it** (new active Threads ÷ total active Threads, v3 L579). The old section-3 claim share is kept as a separate, secondary quantity called **Volatility V**; it is not Flux and never enters the rupture flag. (A-042)
- **A split gate is an Edge.** If the three scorers disagree on whether the MVS gate passes, integrity is on the Edge. v2.5 reported a 2–1 split as certain. (A-040)
- Divergence: for public bodies, instruments set by one decision body under one mandate are variants of one logic. (A-043)

Changes from v2.4 (Inter-Rater Test #4, 21 Dec 2026), kept small so Test #5 stays comparable:
- Uses the dossier brief v2 sections: 9 Governance and incentives (Seal 2), 10 Inventory of live activities and 11 Peer comparison (Density). Section 14 (consensus) is removed from scorer copies. (A-037)
- Divergence: rule for when a component counts as a distinct logic. (TT-090)
- Density: the anchors are symmetric around the median peer; evidence of running-off or announced-only activities must pull the score below 0.50. (TT-086)
- Claim rule: the first fact ends at the first full stop or semicolon; guidance is not a target; level-relative threshold for rates. (TT-079)
- A fact used to set α̂ = 0.75 cannot also set a Seal 1 deficit. (TT-082)

Changes from v2.3 (second independent audit and Inter-Rater Test #3, 20 Dec 2026):
- **Tempo.** v2.3 wrongly claimed to restore v3. In v3, ω = Φ/τ is measured against "one Thread per cycle" (v3 L1003–L1015), and Controlled and Laminar must BOTH clear θ (L4009–L4011). That needs a count with no scale-free equivalent yet, so the split is reported as undetermined. (A-033)
- **Rupture flag at any integrity level.** v3's Rupture Law Φ > Ω_Q × α applies whatever Ω is (v3 L2826). (A-033)
- **Minimum Viable Seal gate** is now Seal 1 ≥ 0.50 and Seal 2 ≥ 0.50. Under the v2.3+ anchors, a score of 0.25 or less means a conflict touching a core commitment, which is v3's "fundamentally contradictory load-bearing axioms" (L265). The 0.75 gate failed 18 of 18 scorings in Test #3 and collapsed the Ω axis. (A-034)
- **Seals:** no evidenced deficit scores 0.75 (dossiers are required to search for tensions and failures), 1.00 needs positive evidence, and the "unknown 0.625" level is withdrawn. Deficits need materiality. Seal 3 is defined by unmeasured dependencies, not disclosure wording, and Seal 4's late-correction level has a window. (A-035)
- **Claim rule:** the macro-data skip doesn't apply when the Node is the authority targeting that indicator; consensus is never a comparison; "previous period" is defined. (A-036)
- **Official scores:** majority vote on each bullet's skip/count and class; seal ranges carried through for the Edge rule. (A-029 revised)

## 0. Ontology and the common time window
- **Node** = the declared system (given to you; do not redefine it).
- **Commitments** = the Node's load-bearing goals, premises and policies (dossier section 2). Integrity (Ω_Q) is scored on these.
- **Threads** = elements that carry decision-relevant information or capability into or within the Node (products, programmes, pipeline assets, initiatives, data, policy instruments, events). Density is the stock of active Threads; Flux is the share that is new.
- **Environment** = everything outside the declared boundary.
- **Window:** every axis uses the same window: the latest reported quarter plus anything dated after it up to the dossier date ("the current τ"). "Last 4 τ" and "last 8 τ" mean the four or eight quarters ending with the current τ.
- **Assumption H-5:** the grid cut-offs are the same for every domain. Untested.

## 1. Divergence D (0–1)
How different the logics of the Node's principal components are (business lines, constituencies, inputs, policy instruments), compared with its reference frame of direct peers. Cite at least two facts. **A component counts as a distinct logic** only if it has its own customers or constituency, its own revenue or funding model, and its own decision-makers, and makes up at least 10% of revenue or budget (or, for a public body, has its own legal mandate AND its own decision body: several instruments set by one board under one mandate are variants of one logic, so D is below 0.50). A new channel or product line inside the same model is not a distinct logic.
- 0.10 one logic; all components serve one model.
- 0.30 mostly one logic, minor variants.
- 0.50 two or more distinct logics at material scale; as divergent as the median peer.
- 0.70 several distinct logics at material scale; clearly more divergent than the median peer.
- 0.90 radically heterogeneous components that share almost no logic.
Score to two decimals. **High D** means D ≥ 0.50. **Over-divergence flag** if D ≥ 0.85.

## 2. Density Δ (0–1): the stock of active Threads
How many live, non-redundant, decision-relevant Threads the Node currently has in play (products and programmes in active development or use, pipeline assets, initiatives, policy instruments in force, information sources it acts on), compared with the same reference frame as D. Use dossier section 10 (Inventory of live activities: count only items "in use" or "in development with resources") and section 11 (Peer comparison). Cite at least three facts about the Node. **The anchors are symmetric:** about half of comparable organisations sit below 0.50. If most inventory items are running off or announced only, or the Node's live activities are narrower than its peers', the score must be below 0.50. You may use general knowledge of the peer set ONLY for the comparison, never as a fact about the Node; say when you do. Do not count plans with no resources committed, legacy items that only run off, or the same Thread twice.
- 0.10 very few active Threads; dominated by legacy that is running off; nothing new in development.
- 0.30 below the median peer: thin pipeline, few live initiatives.
- 0.50 about the median peer.
- 0.70 rich: clearly more live, distinct Threads than the median peer.
- 0.90 exceptional concentration of live, distinct, decision-relevant Threads.
**High Δ** means Δ ≥ 0.50.

## 3. Flux Φ and Volatility V
### 3a. Flux Φ (0–1): the share of active Threads that is new (v3 L579)
Use dossier section 10 only. Go through its items in order.
1. **Active** = status "in use" or "in development with resources". Skip items that are announced only or running off, and skip an item that is part of one already counted.
2. **New** = the item first became active within the current τ, by the start date the dossier gives. Growth, renewal, a changed target or a new price for an existing item is not new. An item with no start date is counted as active, not new, and listed in `undated`.
3. **Φ = N_new ÷ N_active** (three decimals). If N_active < 8, or more than a quarter of active items are undated, Φ is "insufficient" and there is no rupture flag.

### 3b. Volatility V (0–1): the share of section-3 facts showing a large change (secondary, reported only)
V is scored by the claim rule below. Wherever that rule says Φ, read V. It measures how strongly results are moving, not how many Threads are new.
The claim pool is fixed by the dossier, not chosen by you.
1. **Pool:** the bullets of dossier section 3 ("Current state — latest hard data"), in order. Each bullet is one claim, classified on its FIRST stated fact only (the text up to the first full stop or semicolon). Skip a bullet if:
   - (a) it says nothing about the current τ;
   - (b) its subject is outside the declared boundary (competitors, market totals, regulators; macro data, UNLESS the Node is the policy authority that targets or controls that indicator, as for a stabilisation programme's inflation, reserves or policy rate);
   - (c) it restates a fact already counted;
   - (d) it is an annual total that includes the current τ and adds no fact beyond the quarterly bullets.
   Stop after 25 counted claims.
2. **Classify each claim with these tests in order; the first that applies decides:**
   1. **New event or commitment**: something that did not exist in the previous τ, such as a launch, acquisition, closure, new programme, new target, new leader or policy regime change. Routine periodic disclosures (results, regular data releases, routine guidance updates) are NOT new events. → NOVEL
   2. **Reversal or threshold crossing**: the direction of the metric changed versus the period the bullet compares with; guidance raised, cut or withdrawn; a result outside the Node's own guided range; a stated target (a goal the Node set itself, not its guidance range) hit or missed; a limit breached; a record reached after a decline or against the prior trend. A record that simply continues steady growth, or a seasonal or sub-segment record, doesn't count. → NOVEL
   3. **Large change**: the metric changed by ≥ 20% versus its comparison. Comparison precedence: year-on-year first, then the Node's own guidance. **Analyst consensus is never used as a comparison.** For nominal money series where annual inflation exceeds 10%, use the real change if the dossier gives inflation; otherwise this test does not apply. For rates and ratios the threshold is ≥ 3 percentage points, or ≥ 20% of the prior value when the prior value is above 15%. Ignore changes on bases below 1% of the Node's revenue or budget. → NOVEL
   4. Otherwise → ROUTINE. A quantitative bullet with no year-on-year or guidance comparison is ROUTINE.
3. **V = N_novel ÷ N_claims** (three decimals). If fewer than 8 claims are counted, V is "insufficient".

## 4. Integrity Ω_Q (0–1): the Seal-Grid
Each seal has five levels: 0, 0.25 and 0.50 are deficits; 0.75 means no deficit was found; 1.00 needs positive evidence.

**Scoring procedure (every seal):**
0. **Definitions.** A *core* commitment is one the Node itself presents as its main strategy or policy anchor in dossier section 2, or whose failure would change its business model or policy regime; every other commitment is non-core. A conflict or misalignment is *unresolved* when the dossier shows no decision, priority rule or settlement that resolves it.
1. **Materiality:** a deficit counts only if it concerns a commitment listed in dossier section 2, or a matter the dossier reports as material (it appears in sections 4–7 with a figure, a consequence or management attention).
2. Check the deficit levels from the bottom: 0, then 0.25, then 0.50. The seal's score is the LOWEST deficit level whose description is evidenced. Stop there.
3. If no deficit is evidenced: score 0.75. Score 1.00 only if every 1.00 criterion is positively evidenced.
4. **Contested evidence:** only when sources conflict on whether a deficit exists, record `low` and `high` as the two candidate levels and score the midpoint.
5. **No double use:** a fact used to set α̂ = 0.75 cannot also set a Seal 1 deficit, unless the dossier shows a separate conflict between commitments.
6. If the dossier lacks section 6 (Internal tensions) or section 7 (Track record of self-correction), Ω_Q is "insufficient evidence": no state is assigned, and any prediction uses s = 0.
Every level must cite at least one specific dossier fact (for 0.75, cite where you looked: "sections 6–7 list no …").

**Seal 1 — Axiom Consistency** (conflicts between commitments present at the scoring date; past reversals are scored under Seal 4)
- 0.00 Core commitments are incompatible in execution; a foundational commitment is visibly being sacrificed now.
- 0.25 An unresolved conflict that touches a core commitment (the main business model or the policy anchor).
- 0.50 An unresolved conflict between commitments, confined to a non-core area.
- 0.75 No unresolved conflict evidenced (conflicts, if any, are acknowledged with a stated priority rule).
- 1.00 Positive evidence that the core commitments are being executed together without conflict.

**Seal 2 — Incentive Alignment** (do the key decision-makers' and units' incentives pull toward the commitments? Main evidence: dossier section 9, Governance and incentives.)
- 0.00 Key actors' incentives directly oppose the Node's commitments.
- 0.25 A misalignment at top-leadership level that is actively harming execution.
- 0.50 A material misalignment below top leadership (e.g. unresolved labour dispute, partner or coalition conflict, a unit's incentive at odds with strategy), unresolved.
- 0.75 No unresolved misalignment evidenced (a minor one, acknowledged and being corrected, still counts here).
- 1.00 Positive evidence that incentives (pay, ownership, mandates, coalition terms) are tied to the stated goals.

**Seal 3 — Information Completeness** (outside view: has the Node acted on information that proved wrong or missing?)
- 0.00 A core decision is currently being made on information shown to be wrong or unavailable, unacknowledged by the Node.
- 0.25 In the last 8 τ, at least one major decision was later shown to rest on wrong or missing information, and it has not been corrected.
- 0.50 A critical dependency named in the dossier (sections 5–6) that the Node has not measured or hedged, however it is disclosed.
- 0.75 No such failure or unhedged critical dependency evidenced.
- 1.00 Positive evidence that critical dependencies are measured, disclosed and hedged, with no information failure in the last 8 τ.

**Seal 4 — Feedback Loop** (deviations detected and corrected within 4 τ; v3 says "within τ", widened to 4 τ because evidence arrives quarterly)
- 0.00 Deviations are denied; no functioning correction.
- 0.25 Repeated failure to correct known deviations (two or more in the last 8 τ still uncorrected).
- 0.50 In the last 8 τ, a deviation corrected later than 4 τ after it surfaced, or only after external force (regulator, market, lender).
- 0.75 No late or failed correction evidenced.
- 1.00 Positive evidence: at least two deviations in the last 8 τ corrected within 4 τ, with functioning metrics.

**Seal 5 — Boundary Definition** (the Node's own scope discipline)
- 0.00 No coherent boundary.
- 0.25 Scope repeatedly redefined under pressure.
- 0.50 Notable drift or a blurred boundary in one area (e.g. large stakes in customers or partners, unplanned diversification).
- 0.75 No drift evidenced (expansion, if any, is deliberate and explained).
- 1.00 Positive evidence of a clear, stable scope with new initiatives admitted by explicit decision.

**Ω_Q = mean of the five seal scores** (equal weights; three decimals).

**Minimum Viable Seal gate (v3 L265).** The gate passes if Seal 1 ≥ 0.50 AND Seal 2 ≥ 0.50: no conflict touching a core commitment, no top-level misalignment harming execution. If it fails, integrity is Lo and **Ω_eff = min(Ω_Q, 0.49)**; otherwise Ω_eff = Ω_Q.

**Evidence audit (required, not counted):** list the Leaks and unsealed vectors, each with evidence.

## 5. Environment, capacity, Γ and the rupture flag
- **Φ_env (baseline environmental pressure)**: choose ONE category for the Node's normal environment over the last 4 τ, from dossier section 8:
  - stable = 0.10 (predictable demand and rules, no major shocks)
  - normal = 0.30 (ordinary competition and policy change)
  - turbulent = 0.50 (major environmental shifts affecting the core)
  - crisis = 0.70 (an acute environmental crisis threatening the Node's core right now: survival, solvency or programme abandonment is openly in question)
- **α̂ (relative absorption capacity)**:
  - 1.25 if buffers (cash, spare capacity, policy room) could absorb the current pressures without cutting or deferring commitments;
  - 0.75 if current pressures are already forcing commitments to be cut or deferred for lack of capacity;
  - otherwise 1.00.
- **Γ = Φ_env ÷ α̂.** **θ = Ω_eff × α̂** (integrity-scaled capacity).
- **Rupture flag (v3 Rupture Law, any integrity level):** set if Φ > θ. If Φ is insufficient, the flag is "n/a".

## 6. State classification: the complete 2³ grid
High D: D ≥ 0.50. High Δ: Δ ≥ 0.50. **High Ω: Ω_Q ≥ max(0.50, Γ) AND the MVS gate passes.**

| D | Δ | Ω | State |
|---|---|---|---|
| Hi | Hi | Hi | **Emergent: Controlled Outcome or Laminar Emergence** (v3 separates them by tempo ω = Φ/τ against one Thread per cycle; not yet measurable, so the split is not made) |
| Hi | Hi | Lo | Novel Outcome |
| Hi | Lo | Hi | Latent Decay (diverse components, too little live material: slow decline unless Δ rises) |
| Lo | Hi | Hi | Optimized Stagnation |
| Lo | Hi | Lo | Entropic Dissolution |
| Hi | Lo | Lo | Spark Without Fuel |
| Lo | Lo | Lo | Baseline Decay |
| Lo | Lo | Hi | Stable Equilibrium (well-sealed, low divergence, little live material: persistence without emergence) |

- Report the rupture flag alongside the state in every cell. Under High Ω, a set flag means "at capacity: a sudden transition is due" (v3 L2826); under Low Ω, "rupture from internal collapse".
- **Edge rule:** an axis is on the Edge if:
  - D or Δ lies in 0.45–0.55;
  - Ω_Q lies within 0.05 of max(0.50, Γ);
  - Seal 1 or Seal 2 has low < 0.50 ≤ high (gate on the Edge).
  The rupture flag is on the Edge if Φ lies within max(0.05, 1/N_active) of θ.
- Classify by the point values (`state`). List in `state_set` every state obtained by flipping any combination of Edge axes, the point state included.

## 7. Official scores (three independent scorers)
1. **Claims:** for each section-3 bullet, take the majority vote of the scorers on skip/count, then on class among scorers who counted it, and recompute V. Do the same for each section-10 item (active or not, then new or not) and recompute Φ.
2. **Other inputs:** take per-input medians of D, Δ and each seal (and separately the median of each seal's `low` and `high`). For Φ_env and α̂, take the median category.
3. Recompute every derived quantity (Ω_Q, gate, Ω_eff, Γ, θ, the rupture flag, the state and the state set) from those medians.
4. **Spread check (A-009):** if the three scorers' Ω_Q values spread by more than 0.10, the system's integrity is "unverified" and Ω is on the Edge, unless all three scorers fail the MVS gate, in which case Ω stays Lo. **Split gate (A-040):** if the scorers disagree on whether the gate passes, Ω is on the Edge whatever the median says.
5. A system whose state set has more than one member is reported as "between X and Y". Predictions use only the direction common to all members. If the members disagree, the Thread Theory signal is s = 0 (abstention). Abstentions still count as entries and score as the baseline does. The power target in A-025 counts only non-abstaining entries, and the abstention rate is always reported.
