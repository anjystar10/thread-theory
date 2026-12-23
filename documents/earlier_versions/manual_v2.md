# Thread Theory — Scoring Instrument v2 (Amendment Batch 1, provisional)

This instrument replaces the scoring steps of the Practitioner's Manual for NEW analyses. Everything here is dimensionless and bounded in [0, 1]. Follow it exactly. Where it is ambiguous, make a call and record it in `hardest_judgment`.

## 0. Ontology (what is being scored)
- **Node** = the declared system (given to you; do not redefine it).
- **Commitments** = the Node's load-bearing goals, premises and policies (what management or the policy authority says it is doing and relies on). Integrity (Ω_Q) is scored on these.
- **Threads** = elements that carry decision-relevant information into or within the Node (events, results, announcements, signals). Density (Δ_sys) and Flux (Φ) are scored on these.
- **Environment** = everything outside the declared boundary. It pressures the Node but is not scored as part of it.

## 1. Divergence D (0–1)
D measures how different the logics of the Node's principal interacting Threads/components are, relative to a stated reference frame (the system's direct peers).
- D ≈ 0: everything shares one logic (echo). D ≈ 1: components share almost no logic.
- Declare the reference frame. Score to two decimals.
- **High D** means D ≥ 0.50.

## 2. System Density Δ_sys (0–1) — claim-counting rule
Unit of counting: a **decision-relevant claim about the Node's most recent τ** (most recent quarter), taken from the evidence.
1. List the claims about the latest τ that would matter to a decision-maker (results, announcements, events, guidance, policy moves). Merge restatements of the same fact into ONE claim before counting. Keep at most the **20 most decision-relevant** claims.
2. Classify each claim:
   - **NOVEL** if it reports any of: a new event; a new commitment or announcement; a trend reversal; a threshold crossing (record high/low, guidance change, covenant/limit breach, target hit or missed); or a magnitude change of ≥ 20% versus the prior period or versus consensus.
   - **ROUTINE** otherwise (continuation of a known trend or status, reaffirmation, minor variation).
3. Δ_sys = N_novel ÷ N_claims (three decimals).
- Anchors for sanity: ≈ 0.2 quiet quarter of continuations; ≈ 0.5 mixed; ≈ 0.8 quarter dominated by new events and breaks.
- **High Δ** means Δ_sys ≥ 0.50.

## 3. Integrity Ω_Q (0–1) — the Seal-Grid
Score each of the five seals on the scale 0 / 0.25 / 0.50 / 0.75 / 1.00. **Ceiling rule:** a seal receives the HIGHEST level whose criteria are ALL met by the evidence. **Uncertainty rule (symmetric):** if the evidence genuinely fits two adjacent levels, record both as `low` and `high`; the seal score is their midpoint (e.g. 0.625). Never resolve doubt automatically downward or upward. Every level you assign must cite at least one specific fact from the evidence.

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

**Ω_Q = mean of the five seal scores** (three decimals). Bounded in [0, 1] by construction.

**Evidence audit (required, not counted):** list the Leaks (unresolved conflicts between commitments) and unsealed vectors (commitments with an unstated prerequisite) you found, each with its evidence. This list justifies the seal levels; it does not enter the formula.

## 4. Environment, capacity, Γ, load and tempo
- **Φ_env (baseline environmental pressure)** — choose ONE category for the Node's normal operating environment over the last 4 τ:
  - stable = 0.10 (predictable demand and rules, no major shocks)
  - normal = 0.30 (ordinary competition / policy change)
  - turbulent = 0.50 (major environmental shifts affecting the core: new competitor wave, tariff/regulatory shocks, rapid technology change, macro volatility)
  - crisis = 0.70 (acute environmental crisis threatening the core)
- **α̂ (relative absorption capacity)** — 1.00 by default; 0.75 if the evidence shows constrained capacity (balance-sheet stress, production bottlenecks, staffing or funding limits); 1.25 if slack-rich (large net cash, spare capacity, policy buffers).
- **Γ = min(1, Φ_env ÷ α̂)** — the minimum integrity at which baseline load stays below the rupture threshold.
- **Φ_cur (current load)** — choose ONE category, with the same four anchors, for the CURRENT τ only (how much genuinely new pressure is arriving now).
- **θ = Ω_Q × α̂** (rupture threshold). **Tempo ω = Φ_cur ÷ θ.**
- **Rupture flag** = yes if ω > 1.0 (current load exceeds the rupture threshold).

## 5. State classification — the complete 2³ grid
High D: D ≥ 0.50. High Δ: Δ_sys ≥ 0.50. **High Ω: Ω_Q ≥ max(0.50, Γ).**

| D | Δ | Ω | State |
|---|---|---|---|
| Hi | Hi | Hi | **Controlled Outcome** if 0.5 ≤ ω ≤ 1.0; **Laminar Emergence** if ω < 0.5 |
| Hi | Hi | Lo | Novel Outcome |
| Hi | Lo | Hi | Latent Decay |
| Lo | Hi | Hi | Optimized Stagnation |
| Lo | Hi | Lo | Entropic Dissolution |
| Hi | Lo | Lo | Spark Without Fuel |
| Lo | Lo | Lo | Baseline Decay |
| Lo | Lo | Hi | **Stable Equilibrium** (well-sealed, low divergence, low activity: steady state without emergence) |

- In the Hi/Hi/Hi cell, if ω > 1.0 report "Controlled Outcome — rupture flag".
- **Borderline rule:** if any score lies within ±0.05 of its cut-off, classify by the point value AND name the alternative state you would get on the other side (`borderline_alt`). Otherwise `borderline_alt` = null.
