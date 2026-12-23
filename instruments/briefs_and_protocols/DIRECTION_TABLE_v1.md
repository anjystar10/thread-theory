# State → direction table v1 (for A-019 predictions and the backtest)

Pre-registered 21 Dec 2026. Every entry fixes this table before scoring. It translates a Thread Theory state into the sign s ∈ {−1, 0, +1} used in P_TT = σ(logit(p_base) + k·s). Each row is derived from v3's own description of the state (line numbers given), not from judgment about any system.

## Question types (each entry's question must be classified as one, before scoring)
- **Type A — deterioration:** "Within the horizon, will the system suffer a defined adverse event?" (e.g. guidance cut, default, programme abandonment, a stated target missed by a set margin, ≥ 30% value loss).
- **Type B — breakthrough:** "Will the system produce a defined positive discontinuity?" (e.g. a new product line, a stated transformational target hit early, a regime-changing success).
- **Type C — discontinuity:** "Will the system undergo a major change in either direction?" (e.g. leadership change, restructuring, regime change).
Horizon: 2–4 τ unless the entry states otherwise (H-2).

## Table

| State (Instrument v2.4) | v3 basis | Type A | Type B | Type C |
|---|---|---|---|---|
| Emergent: Controlled or Laminar | "stable, proportionate, and predictable results" (L987); Laminar "the safest growth mode" (L1071) | −1 | +1 | 0 |
| Optimized Stagnation | "executes perfectly, never innovates" (L2440, L4549) | −1 | −1 | −1 |
| Stable Equilibrium (new cell) | persistence without emergence (Instrument v2.4 §6) | −1 | −1 | −1 |
| Latent Decay | "slowest collapse … holds significantly longer than all other Decay states … starves rather than collapses" (L1180) | 0 | −1 | 0 |
| Novel Outcome | "Rupture Event … explosive breakthrough where the original structure is consumed" (L989) | +1 | +1 | +1 |
| Entropic Dissolution | "second fastest" collapse; "active self-destruction accelerates" (L1176) | +1 | −1 | +1 |
| Spark Without Fuel | "third fastest"; "flickers intensely then dies" (L1178) | +1 | −1 | 0 |
| Baseline Decay | "fastest collapse … disappears immediately under pressure" (L1174) | +1 | −1 | +1 |

**Rupture flag:** when set, Type C becomes +1, and Type A becomes +1 unless the state is Emergent (where a set flag means "at capacity, sudden transition due": Type A stays −1, Type C +1).

**State sets:** if the members of the official state set give different signs for the question type, s = 0 (abstention).

## Hypothesis H-6 (from v3, newly logged): decay-speed ordering
v3 ranks collapse speed under high Flux: Baseline Decay > Entropic Dissolution > Spark Without Fuel > Latent Decay (L1174–L1180). With the hazard model of A-020, this predicts λ_BD > λ_ED > λ_SWF > λ_LD for Type A events. It is testable once enough decay-state entries resolve, and in the backtest.

## Weak points (logged, not hidden)
- Signs are coarse (direction only). A state that predicts "slow decline" and one that predicts "collapse" get the same +1 within the horizon; H-6 carries the speed difference.
- Novel Outcome is +1 for both deterioration and breakthrough: v3 says the old structure is consumed in a breakthrough. Questions must define which structure the event refers to.
- Stable Equilibrium has no v3 description; its row follows the instrument's own definition and is the least grounded row.
