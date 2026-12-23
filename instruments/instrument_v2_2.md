# Thread Theory — Scoring Instrument v2.2 (Amendment Batches 1–3, provisional)

This instrument replaces the scoring steps of the Practitioner's Manual for NEW analyses. Everything is dimensionless and bounded in [0, 1]. Follow it exactly. Where it is ambiguous, make a call and record it in `hardest_judgment`.

Changes from v2.1: Minimum Viable Seal gate (§3), clarified seal-level rule (§3), Φ_cur restricted to the external environment (§4), Laminar/Controlled boundary declared provisional (§5).

## 0. Ontology (what is being scored)
- **Node** = the declared system (given to you; do not redefine it).
- **Commitments** = the Node's load-bearing goals, premises and policies (what management or the policy authority says it is doing and relies on). Integrity (Ω_Q) is scored on these.
- **Threads** = elements that carry decision-relevant information into or within the Node (events, results, announcements, signals). Density (Δ_sys) is scored on these.
- **Environment** = everything outside the declared boundary. It pressures the Node but is not scored as part of it. Current load (Φ_cur) is scored on the environment only.

## 1. Divergence D (0–1)
D measures how different the logics of the Node's principal interacting components are, relative to a stated reference frame (the system's direct peers).
- D ≈ 0: everything shares one logic (echo). D ≈ 1: components share almost no logic.
- Declare the reference frame. Score to two decimals.
- **High D** means D ≥ 0.50.

## 2. System Density Δ_sys (0–1) — fixed-pool claim rule
The claim pool is fixed by the dossier, not chosen by you.
1. **Pool:** take the bullets of dossier section 3 ("Current state — latest hard data") in the order they appear. One bullet = one claim (if a bullet holds several facts, use its first stated fact). Skip a bullet only if it says nothing about the most recent τ (the latest reported quarter and anything dated after it). Stop after 25 claims. Do not add claims from other sections.
2. **Classify each claim:**
   - **NOVEL** if the bullet itself reports any of: a new event; a new commitment or announcement; a trend reversal (direction changed versus the prior period); a threshold crossing (record high/low, guidance raised/cut/withdrawn, a stated target hit or missed, a limit breached); or a change of ≥ 20% in the stated metric versus the comparison the bullet gives (prior quarter, prior year, guidance or consensus).
   - **ROUTINE** otherwise (continuation of a known trend or status, reaffirmation, a change under 20% in the same direction as before).
   - If a bullet gives no comparison at all, it is ROUTINE.
3. Δ_sys = N_novel ÷ N_claims (three decimals).
- **High Δ** means Δ_sys ≥ 0.50.

## 3. Integrity Ω_Q (0–1) — the Seal-Grid
Score each of the five seals on the scale 0 / 0.25 / 0.50 / 0.75 / 1.00.

**Level rule.** A level is **MET** when every one of its criteria is supported by evidence. A level is **FAILED** when any of its criteria is contradicted by evidence. A seal's score is the highest MET level. **Uncertainty (symmetric):** if the next level up is neither MET nor FAILED (some of its criteria are evidenced and the rest are simply not addressed by the evidence), record `low` = the MET level and `high` = the next level; the score is their midpoint (e.g. 0.625). Never resolve doubt automatically downward or upward. Every level you assign must cite at least one specific fact from the evidence.

**Seal 1 — Axiom Consistency** (can the Node's core commitments all be satisfied together?)
- 1.00 No conflict between core commitments visible in current execution; no commitment abandoned or deferred because of another in the last 4 τ.
- 0.75 Conflicts exist but are explicitly acknowledged by the Node with a stated priority rule; no core commitment abandoned in the last 4 τ.
- 0.50 At least one unresolved conflict between core commitments is visible (e.g. a target missed or guidance cut because of a competing priority), confined to one business/policy area.
- 0.25 Several unresolved conflicts, or one that touches the core business model / policy anchor, or a public reversal of a core commitment in the last 4 τ.
- 0.00 Core commitments are incompatible in execution; a foundational commitment is visibly being sacrificed.

**Seal 2 — Incentive Alignment** (do the key decision-makers' and internal units' incentives pull toward the commitments?)
- 1.00 Documented incentives (pay, ownership, mandates, coalition terms) align with the stated goals; no evidence of key actors working at cross-purposes.
- 0.75 A minor misalignment, acknowledged, with corrective action under way.
- 0.50 One material misalignment documented (e.g. unresolved labor dispute, leadership incentive at odds with strategy, partner/coalition conflict) without resolution.
- 0.25 Several material misalignments, or one at the top leadership level that is actively harming execution.
- 0.00 Key actors' incentives directly oppose the Node's commitments.

**Seal 3 — Information Completeness** (does the Node have, and acknowledge, the information its critical decisions depend on?)
- 1.00 Critical dependencies are measured and disclosed; key unknowns are explicitly acknowledged with specific hedges or contingencies.
- 0.75 Most critical dependencies measured/acknowledged with specific hedges; one notable blind spot.
- 0.50 Critical decisions rest on assumptions that are acknowledged only generically (boilerplate risk factors) and are not hedged or verified.
- 0.25 Decisions repeatedly made on information later shown wrong, or a major dependency is unacknowledged.
- 0.00 The Node is operating blind on a core dependency.

**Seal 4 — Feedback Loop** (does the Node detect and correct deviations within about 4 τ?)
- 1.00 Documented record of timely self-correction: ≥ 2 deviations in the last 8 τ corrected within 4 τ, with functioning metrics.
- 0.75 At least one documented timely correction (within 4 τ) and monitoring in place.
- 0.50 Corrections happen, but late (> 4 τ) or only after external force (regulator, market, lender).
- 0.25 Repeated failure to correct known deviations.
- 0.00 No functioning correction; deviations denied.

**Seal 5 — Boundary Definition** (the Node's OWN scope discipline — not the analyst's declaration)
- 1.00 Clear, stable scope; new initiatives admitted by explicit decision; no scope drift in the last 8 τ.
- 0.75 Stable core; some expansion, but deliberate and explained.
- 0.50 Notable drift or blurred boundary in one area (e.g. large stakes in customers/partners that blur where the Node ends, unplanned diversification).
- 0.25 Scope repeatedly redefined under pressure.
- 0.00 No coherent boundary.

**Ω_Q = mean of the five seal scores** (three decimals).

**Minimum Viable Seal gate.** Seals 1 and 2 are load-bearing (v3, Minimum Viable Seal). If Seal 1 < 0.50 or Seal 2 < 0.50, integrity is **Lo** in the state grid regardless of Ω_Q; record `mvs_pass: false`.

**Evidence audit (required, not counted):** list the Leaks (unresolved conflicts between commitments) and unsealed vectors (commitments with an unstated prerequisite) you found, each with its evidence. This list justifies the seal levels; it does not enter the formula.

## 4. Environment, capacity, Γ, load and tempo
- **Φ_env (baseline environmental pressure)** — choose ONE category for the Node's normal operating environment over the last 4 τ, from dossier section 8 (External environment) and other environment facts:
  - stable = 0.10 (predictable demand and rules, no major shocks)
  - normal = 0.30 (ordinary competition / policy change)
  - turbulent = 0.50 (major environmental shifts affecting the core: new competitor wave, tariff/regulatory shocks, rapid technology change, macro volatility)
  - crisis = 0.70 (acute environmental crisis threatening the core)
- **α̂ (relative absorption capacity)** — 1.00 by default; 0.75 if the evidence shows constrained capacity (balance-sheet stress, production bottlenecks, staffing or funding limits); 1.25 if slack-rich (large net cash, spare capacity, policy buffers).
- **Γ = min(1, Φ_env ÷ α̂)** — the minimum integrity at which baseline load stays below the rupture threshold.
- **Φ_cur (current external load)** — choose ONE category, with the same four anchors, for pressure arriving from OUTSIDE the boundary in the CURRENT τ only. Do not count the Node's own announcements, results or reorganisations here; those belong to Δ_sys.
- **θ = Ω_Q × α̂** (rupture threshold). **Tempo ω = Φ_cur ÷ θ.**
- **Rupture flag** = yes if ω > 1.0 (current external load exceeds the rupture threshold).

## 5. State classification — the complete 2³ grid
High D: D ≥ 0.50. High Δ: Δ_sys ≥ 0.50. **High Ω: Ω_Q ≥ max(0.50, Γ) AND the Minimum Viable Seal gate passes.**

| D | Δ | Ω | State |
|---|---|---|---|
| Hi | Hi | Hi | **Controlled Outcome** if 0.5 ≤ ω ≤ 1.0; **Laminar Emergence** if ω < 0.5 (the 0.5 boundary is provisional) |
| Hi | Hi | Lo | Novel Outcome |
| Hi | Lo | Hi | Latent Decay |
| Lo | Hi | Hi | Optimized Stagnation |
| Lo | Hi | Lo | Entropic Dissolution |
| Hi | Lo | Lo | Spark Without Fuel |
| Lo | Lo | Lo | Baseline Decay |
| Lo | Lo | Hi | **Stable Equilibrium** (well-sealed, low divergence, low activity: steady state without emergence) |

- In the Hi/Hi/Hi cell, if ω > 1.0 report "Controlled Outcome — rupture flag".
- **Edge rule:** an axis is on the **Edge** if its score lies within 0.05 of its cut-off (D or Δ_sys in 0.45–0.55; Ω_Q within 0.05 of max(0.50, Γ); a failed MVS gate is never on the Edge). Classify by the point value (`state`). Then list in `state_set` every state you would get by flipping any combination of Edge axes (including the point state). If no axis is on the Edge, `state_set` contains only the point state.
- **Official scores** in any real analysis are the MEDIAN of three independent scorers; the official state and state set are computed from the medians. A system whose state set has more than one member is reported as "between X and Y", and only predictions common to all members may be made.
