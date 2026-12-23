# Thread Theory — Scoring Instrument v2.3 (Amendment Batches 1–4, provisional)

Replaces the scoring steps of the Practitioner's Manual for NEW analyses. Every quantity is dimensionless and bounded in [0, 1]. Follow it exactly. Where it is ambiguous, make a call and record it in `hardest_judgment`.

Changes from v2.2 (independent audit of 20 Dec 2026):
- The novelty share is v3's Flux (v3 L579), not Density, so it is renamed Φ. Density gets its own anchored measure of the active-Thread stock (v3 L577). (IA-01, IA-02)
- Tempo is restored to v3's logic: High Ω with load at or above capacity = Controlled, below = Laminar, and the rupture flag applies only under Low Ω. The arbitrary 0.5 boundary is gone. (IA-04, IA-05)
- Seals are scored bottom-up from the worst evidenced deficit, and silence no longer adds points. (IA-06–IA-08, IA-14, IA-15)
- The Minimum Viable Seal gate is at v3's "fully present" bar, Seals 1 and 2 ≥ 0.75. (IA-10–IA-12)
- The claim rules are ordered and de-biased; edge bands cover single-claim swings; official medians are defined. (IA-18–IA-24, IA-29–IA-34)

## 0. Ontology and the common time window
- **Node** = the declared system (given to you; do not redefine it).
- **Commitments** = the Node's load-bearing goals, premises and policies (dossier section 2). Integrity (Ω_Q) is scored on these.
- **Threads** = elements that carry decision-relevant information or capability into or within the Node (products, programmes, pipeline assets, initiatives, data, events). Density is the stock of active Threads; Flux is the share that is new.
- **Environment** = everything outside the declared boundary.
- **Window:** every axis uses the same window: the latest reported quarter plus anything dated after it up to the dossier date ("the current τ"). "Last 4 τ" means the four quarters ending with the current τ.
- **Assumption:** the grid cut-offs are treated as the same for every domain (companies and public programmes alike). This is an untested assumption (H-5).

## 1. Divergence D (0–1)
How different the logics of the Node's principal components are (business lines, constituencies, inputs, policy instruments), compared with its reference frame of direct peers. Cite at least two facts.
- 0.10 one logic; all components serve one model.
- 0.30 mostly one logic, minor variants.
- 0.50 two or more distinct logics at material scale; as divergent as the median peer.
- 0.70 several distinct logics at material scale; clearly more divergent than the median peer.
- 0.90 radically heterogeneous components that share almost no logic.
Score to two decimals (in-between values allowed). **High D** means D ≥ 0.50. **Over-divergence flag** if D ≥ 0.85 (A-015: components may be too different to combine).

## 2. Density Δ (0–1): the stock of active Threads
How many live, non-redundant, decision-relevant Threads the Node currently has in play (products and programmes in active development or use, pipeline assets, initiatives, data and information sources it acts on), compared with its reference frame. Cite at least three facts. Do not count announcements of plans with no resources committed, legacy items that only run off, or the same Thread twice.
- 0.10 very few active Threads; dominated by legacy that is running off; nothing new in development.
- 0.30 below the median peer: thin pipeline, few live initiatives.
- 0.50 about the median peer.
- 0.70 rich: clearly more live, distinct Threads than the median peer.
- 0.90 exceptional concentration of live, distinct, decision-relevant Threads.
**High Δ** means Δ ≥ 0.50.

## 3. Flux Φ (0–1): the share of Threads that is new — claim rule
The claim pool is fixed by the dossier, not chosen by you.
1. **Pool:** the bullets of dossier section 3 ("Current state — latest hard data"), in order. Each bullet is one claim, classified on its FIRST stated fact only. Skip a bullet if (a) it says nothing about the current τ, (b) its subject is outside the declared boundary (competitors, market totals, regulators, macro data), (c) it restates a fact already counted, or (d) it is an annual total that includes the current τ and adds no fact beyond the quarterly bullets. Stop after 25 counted claims.
2. **Classify each claim with these tests in order; the first that applies decides:**
   1. **New event or commitment** — something that did not exist in the previous τ: a launch, acquisition, closure, new programme, new target, new leader, a policy regime change. Routine periodic disclosures (results, regular data releases, routine guidance updates) are NOT new events. → NOVEL
   2. **Reversal or threshold crossing** — the direction of a metric changed versus the previous period; guidance raised, cut or withdrawn; a result outside the Node's own guided range; a stated target hit or missed; a limit breached; a record reached after a decline or against the prior trend. (A record that simply continues steady growth, or a seasonal or sub-segment record, does not count.) → NOVEL
   3. **Large change** — the stated metric changed by ≥ 20% versus its comparison. Comparison precedence: year-on-year first, then the Node's own guidance, then consensus. For nominal money series where annual inflation exceeds 10%, use the real (inflation-adjusted) change if the dossier gives inflation; otherwise this test does not apply. For rates and ratios, the threshold is a change of ≥ 3 percentage points. Ignore changes on bases too small to be material (< 1% of the Node's revenue or budget). → NOVEL
   4. Otherwise → ROUTINE. A quantitative bullet with no comparison at all is ROUTINE.
3. **Φ = N_novel ÷ N_claims** (three decimals). If fewer than 8 claims remain, report Φ as "insufficient" and state it in `hardest_judgment`.

## 4. Integrity Ω_Q (0–1): the Seal-Grid, scored bottom-up
Each seal has five levels. Levels 0, 0.25 and 0.50 describe deficits; levels 0.75 and 1.00 describe positive evidence.

**Scoring procedure (every seal):**
1. Check the deficit levels from the bottom: 0, then 0.25, then 0.50. The seal's score is the LOWEST deficit level whose description is evidenced. Stop there.
2. If no deficit level is evidenced: score 1.00 if every 1.00 criterion is evidenced; otherwise 0.75 if every 0.75 criterion is evidenced.
3. If no deficit is evidenced and neither positive level is evidenced (the dossier is silent), record `low` = 0.50, `high` = 0.75, score 0.625, and set `unknown: true`. If two or more seals are unknown, Ω_Q is "insufficient evidence".
4. **Contested evidence:** only when the facts themselves conflict (sources disagree on whether a deficit exists), record `low` and `high` as the two candidate levels and score the midpoint. Silence is never contested evidence.
Every level must cite at least one specific dossier fact.

**Seal 1 — Axiom Consistency** (conflicts between core commitments present at the scoring date; reversals made in the past are scored under Seal 4)
- 0.00 Core commitments are incompatible in execution; a foundational commitment is visibly being sacrificed now.
- 0.25 An unresolved conflict that touches a core commitment (the main business model or the policy anchor).
- 0.50 An unresolved conflict between commitments, confined to a non-core area.
- 0.75 Conflicts exist, and the Node acknowledges them with a stated priority rule.
- 1.00 No conflict between core commitments visible in current execution.

**Seal 2 — Incentive Alignment** (do the key decision-makers' and units' incentives pull toward the commitments?)
- 0.00 Key actors' incentives directly oppose the Node's commitments.
- 0.25 A misalignment at top-leadership level that is actively harming execution.
- 0.50 A material misalignment below top leadership (e.g. unresolved labour dispute, partner or coalition conflict, a unit's incentive at odds with strategy), unresolved.
- 0.75 A minor misalignment, acknowledged, with corrective action under way.
- 1.00 Documented incentives (pay, ownership, mandates, coalition terms) align with the stated goals.

**Seal 3 — Information Completeness** (outside view first: has the Node acted on information that proved wrong or missing?)
- 0.00 A core decision is currently being made on information shown to be wrong or unavailable, and the Node does not acknowledge it.
- 0.25 In the last 8 τ, at least one major decision was later shown to rest on wrong or missing information, and it has not been corrected.
- 0.50 Critical dependencies are acknowledged only generically (boilerplate risk factors); not measured or hedged.
- 0.75 Critical dependencies are measured or hedged; one notable blind spot.
- 1.00 Critical dependencies are measured, disclosed and hedged; no information failure in the last 8 τ.

**Seal 4 — Feedback Loop** (are deviations detected and corrected within 4 τ? v3 says "within τ"; 4 τ is used because evidence arrives quarterly)
- 0.00 Deviations are denied; no functioning correction.
- 0.25 Repeated failure to correct known deviations.
- 0.50 Corrections happen, but later than 4 τ or only after external force (regulator, market, lender).
- 0.75 At least one documented correction within 4 τ and monitoring in place; OR no material deviation in the last 8 τ with monitoring in place.
- 1.00 At least two deviations in the last 8 τ corrected within 4 τ, with functioning metrics.

**Seal 5 — Boundary Definition** (the Node's own scope discipline)
- 0.00 No coherent boundary.
- 0.25 Scope repeatedly redefined under pressure.
- 0.50 Notable drift or a blurred boundary in one area (e.g. large stakes in customers or partners, unplanned diversification).
- 0.75 Stable core; some expansion, deliberate and explained.
- 1.00 Clear, stable scope; new initiatives admitted by explicit decision; no drift in the last 8 τ.

**Ω_Q = mean of the five seal scores** (equal weights; three decimals).

**Minimum Viable Seal gate (v3 L265, L301: Seals 1 and 2 "fully present").** The gate passes only if Seal 1 ≥ 0.75 AND Seal 2 ≥ 0.75. If it fails, integrity is Lo, and **Ω_eff = min(Ω_Q, 0.49)**; otherwise Ω_eff = Ω_Q.

**Evidence audit (required, not counted):** list the Leaks (unresolved conflicts between commitments) and unsealed vectors (commitments with an unstated prerequisite), each with evidence.

## 5. Environment, capacity, Γ and tempo
- **Φ_env (baseline environmental pressure)**: choose ONE category for the Node's normal environment over the last 4 τ, from dossier section 8: stable = 0.10, normal = 0.30, turbulent = 0.50, crisis = 0.70 (definitions: stable = predictable demand and rules, no major shocks; normal = ordinary competition and policy change; turbulent = major environmental shifts affecting the core; crisis = acute environmental crisis threatening the core).
- **α̂ (relative absorption capacity)**: 1.25 if the evidence shows buffers (cash, spare capacity, policy room) that could absorb the current pressures without cutting or deferring commitments; 0.75 if current pressures are already forcing commitments to be cut or deferred for lack of capacity; otherwise 1.00.
- **Γ = Φ_env ÷ α̂**: the minimum integrity at which baseline load stays below capacity.
- **θ = Ω_eff × α̂**: the Node's integrity-scaled capacity.
- **Tempo ω = Φ ÷ θ.** If θ = 0, ω is "n/a" and the rupture flag is set if Φ > 0.

## 6. State classification: the complete 2³ grid
High D: D ≥ 0.50. High Δ: Δ ≥ 0.50. **High Ω: Ω_Q ≥ max(0.50, Γ) AND the MVS gate passes.**

| D | Δ | Ω | State |
|---|---|---|---|
| Hi | Hi | Hi | **Controlled Outcome** if ω ≥ 1.0 (load at or above capacity, held by high integrity: sudden transition); **Laminar Emergence** if ω < 1.0 (gradual) |
| Hi | Hi | Lo | Novel Outcome |
| Hi | Lo | Hi | Latent Decay (diverse components, too little live material: slow decline unless Δ rises) |
| Lo | Hi | Hi | Optimized Stagnation |
| Lo | Hi | Lo | Entropic Dissolution |
| Hi | Lo | Lo | Spark Without Fuel |
| Lo | Lo | Lo | Baseline Decay |
| Lo | Lo | Hi | **Stable Equilibrium** (well-sealed, low divergence, little live material: persistence without emergence) |

- **Rupture flag:** set when Ω is Lo and ω > 1.0 (load above integrity-scaled capacity without the integrity to hold it). It is never set under High Ω, where ω ≥ 1 means Controlled.
- **Edge rule:** an axis is on the Edge if:
  - D or Δ lies in 0.45–0.55;
  - Ω_Q lies within 0.05 of max(0.50, Γ);
  - Seal 1 or Seal 2 has low < 0.75 ≤ high, or is exactly 0.75 (gate on the Edge);
  - Φ lies within max(0.05, 1/N_claims) of θ (tempo on the Edge).
- Classify by the point values (`state`). List in `state_set` every state obtained by flipping any combination of Edge axes, the point state included.

## 7. Official scores (three independent scorers)
1. Take per-input medians: D, Δ, each seal score, the median category of Φ_env and of α̂. Classify each claim by majority vote (all scorers work from the same claim pool), then recompute Φ.
2. Recompute every derived quantity (Ω_Q, gate, Ω_eff, Γ, θ, ω, the state and the state set) from those medians.
3. **Spread check (A-009):** if the three scorers' Ω_Q values spread by more than 0.10, the system's integrity is "unverified" and Ω is treated as on the Edge.
4. A system whose state set has more than one member is reported as "between X and Y". Predictions use only the direction common to all members; if the members disagree on direction, the Thread Theory signal is s = 0 (abstention). Abstentions still count as entries and score exactly as the baseline does.
