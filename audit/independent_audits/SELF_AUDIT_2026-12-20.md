# Self-audit of Amendment Batch 1 and Instrument v2.1 (20 Dec 2026)

Auditing my own fixes, adversarially. Each item: what is wrong, the evidence, severity, fix. New ledger IDs in brackets.

## SA-01 [TT-051] The Seal-Grid average dropped v3's Minimum Viable Seal (regression I introduced) — major
- v3 L265: "Seal 1 (Axiom Consistency) — always required. A system with fundamentally contradictory load-bearing axioms cannot maintain Ω_Q > 0.5 regardless of other seals." v3 L301: Seals 1 and 2 must be fully present at all stages.
- Instrument v2/v2.1: Ω_Q = mean of five seals. A system with Seal 1 = 0 and the other four at 1.0 scores 0.80 → "High Ω". The mean is compensatory; v3's rule is not.
- Fix (A-021): keep the mean as the score, but High Ω additionally requires Seal 1 ≥ 0.50 and Seal 2 ≥ 0.50 (Minimum Viable Seal gate). A gate failure is reported as "Lo (MVS)".

## SA-02 [TT-052] Density and current load measure overlapping things — major
- Δ_sys = share of NOVEL claims about the latest τ. Φ_cur = how much new pressure is arriving now. Both are "rate of new information". A rater who sees a news-heavy quarter raises both, so the Δ axis and the tempo are partly the same judgment counted twice.
- Fix (A-022): Φ_cur is restricted to pressure from OUTSIDE the declared boundary (competitors, regulation, macro, technology, geopolitics), scored from the new dossier section 8 "External environment". Δ_sys stays the Node's own information novelty. Residual overlap is logged, not hidden.

## SA-03 [TT-053] The Laminar/Controlled boundary (0.5 × θ) is a placeholder — minor
- v3 splits them at the "natural rhythm" (ω = 1: one Thread per natural cycle). The v2 tempo ω = Φ_cur ÷ θ keeps the ordering (Laminar < Controlled < rupture) but the 0.5 cut is not derived from anything.
- Fix: declared openly as a provisional constant; logged as hypothesis H-4 (Laminar systems should show gradual, Controlled systems step-change outcomes — testable once entries resolve).

## SA-04 [TT-054] No test has ever measured dossier variance — major (method)
- Tests #1 and #2 held the dossier fixed and varied only the rater. Under the v2.1 fixed-pool density rule the claim set is chosen by the dossier author, so variance moved from rater to author, unmeasured.
- Fix: Test #3 includes two independent duplicate dossiers (Apple, Türkiye) written by different researcher runs. Cross-dossier spread is reported separately from cross-rater spread.

## SA-05 [TT-055] Reliability is not validity; all raters are one model family — major (structural)
- Everything since October measures whether raters agree, not whether Thread Theory is right. All raters are Claude models with shared priors, so agreement partly reflects shared model judgment, not only instrument clarity. The "debate" chat (13 Dec) reached the same point: Thread Theory has never faced an adversary outside one model family.
- Fix programme (A-024): (a) cross-family raters (open models), which needs a go-ahead because it runs on the author's Hugging Face account; (b) disguised known-outcome backtests, scoring historical systems from dossiers cut at a past date (with a model-recognition check, since a model may recognise the case and its outcome); (c) register resolutions in 2027.

## SA-06 [TT-056] Edge band and Γ categories are not calibrated to observed noise — minor
- The ±0.05 edge band is narrower than single-rater noise (Test #2 spreads up to 0.15). The median of three is less noisy, but how much is unmeasured. Γ comes from coarse categories (Φ_env 4 levels × α̂ 3 levels), so a one-step category disagreement moves the High-Ω threshold by up to 0.27 (0.40 → 0.667).
- Fix: after Test #3, set the edge band from the measured median-of-three noise; report Γ under the adjacent category whenever raters' Φ_env differs.

## SA-07 [TT-057] Ceiling rule and uncertainty rule can conflict — minor
- "A seal receives the highest level whose criteria are ALL met" vs "if the evidence fits two adjacent levels, score the midpoint". When the higher level's criteria are only partly evidenced, one rule says lower level, the other says midpoint.
- Fix (A-023): level L is MET if every criterion is evidenced; the seal is UNCERTAIN between L and L+1 only when L is met and at least one L+1 criterion is evidenced while the rest are unknown (not contradicted). Contradicted criteria fail the level outright.

## SA-08 [TT-058] A-002's text says Φ = N_new ÷ N_active, but no instrument counts it — minor
- Instrument v2 uses an anchored category (0.1/0.3/0.5/0.7), not a count. The amendment and the instrument disagree.
- Fix: amend A-002: Φ is estimated by anchored category until a counting protocol is defined and tested.

## SA-09 [TT-059] Condition 3 (Brier vs baseline) cannot attribute skill to Thread Theory — critical
- Register v1.1 sets P(TT) from rater AGREEMENT (0.75 for 3/3, 0.65 for 2/3), not from any Thread Theory variable. A Brier win would show that "agree-and-say-0.7" beats the baseline, not that D/Δ/Ω carry information. And with only 6 v1.1 entries (resolving mid-2027), the ≥20 threshold cannot be reached before 2028.
- Fix (A-019): probability = baseline probability shifted by Thread Theory's signal: P_TT = σ(logit(p_base) + k·s), where s ∈ {−1, 0, +1} is the direction the official state set implies for the question, set blind by three raters before seeing the baseline, and k is a pre-registered constant (0.5 log-odds). Condition 3 then becomes a test of one number: fit k on resolved entries. If the fitted k is ≤ 0 (confidence interval including 0 after ≥ 20 entries), D/Δ/Ω carry no predictive information and the predictive claim is falsified. Plus a production plan for ≥ 14 more entries.

## SA-10 [TT-060] Process defect: working files lived only in throwaway storage — major (process)
- On 10 Nov, the six fresh dossiers, Instrument v2.1 and the Test #3 setup were written to the session scratchpad. The raters were cut off by the spend limit, and when the cloud environment was replaced, all of it was lost. The 10 Nov work was also never logged in the ledger. This breaks the "log everything" rule.
- Fix: every instrument version, brief, dossier and rater output is now copied into the ledger's own database (collection "archive"), and the work log is written the same day.

## SA-11 Thread Theory scored on itself (illustration, not evidence)
Node = the Thread Theory project (author + Claude, the five documents, the register, the ledger). Scored by me with Instrument v2.2, so biased: I am inside the system.
- Seal 1 Axiom Consistency 0.50: two core commitments conflict: "keep it private / test only with AI" vs "independent, adversarial validation" (Success Condition A is blocked by it).
- Seal 2 Incentive Alignment 0.50: the author wants it to work, and every judge so far is a model from one family that leans agreeable.
- Seal 3 Information Completeness 0.75: dependencies are now listed (ledger), but predictive validity is unknown and acknowledged.
- Seal 4 Feedback Loop 0.875 (0.75/1.0): two audits, a post-mortem and two retests within weeks; corrections are fast.
- Seal 5 Boundary 0.75: expansions (AI routing, trading bot, Phase 2 physics) were deliberately deferred.
- Ω_Q = 0.675, passes the Minimum Viable Seal gate only just (Seals 1 and 2 at exactly 0.50).
- Reading: the project's binding constraint is not its mathematics any more; it is Seals 1 and 2: who is allowed to judge it. That is the single change with the largest effect on integrity.
