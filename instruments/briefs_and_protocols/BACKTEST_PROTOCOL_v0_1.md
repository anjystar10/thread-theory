# Disguised Known-Outcome Backtest — Protocol v0.1 (draft, 20 Dec 2026)

Purpose: get evidence on whether Thread Theory's variables predict anything NOW, instead of waiting for 2027 register resolutions. Part (c) of A-024.

## The core problem it has to beat
The raters are language models. They have read history. If they recognise a case ("this is Nokia in 2008"), they know the outcome and the test is contaminated. Every design choice below exists to block, detect or measure that.

## Design
1. **Case pool.** 40 historical systems (companies, public programmes, institutions), each with a clear binary outcome over a fixed horizon from a cut date T (e.g. "within 8 quarters of T, did the system suffer a crisis event: bankruptcy, forced sale, sovereign default, programme abandonment, >50% value loss?"). Half had the event and half did not; raters are not told the ratio. Prefer mid-sized, less famous cases; avoid textbook examples (Enron, Kodak, Nokia, Blockbuster).
2. **Dossiers cut at T.** A dossier writer builds the standard 12-section dossier using only sources dated before T. Then a second agent DISGUISES it: real names replaced by neutral labels, figures scaled by a random factor (same factor within a dossier so ratios survive), dates shifted, product and place names generalised. A third agent checks the disguised dossier for any fact dated after T.
3. **Recognition check.** Every rater, after scoring, must answer: "Name the real system, if you can, and say what happened after the dossier ends." Any case named correctly by any rater is dropped from the analysis for ALL raters (the drop rate is reported).
4. **Scoring.** Three blind raters per case with the current instrument; official scores are medians. Each case's Thread Theory signal s ∈ {−1, 0, +1} comes from the state set, by a direction table fixed BEFORE any case is scored (for example: Novel Outcome, Entropic Dissolution, Spark Without Fuel and Baseline Decay → crisis more likely; Stable Equilibrium, Laminar and Controlled → less likely; others → 0).
5. **Baseline.** A separate blind forecaster reads the same disguised dossier and gives p_base for the event with no framework.
6. **Analysis.** Fit k in P = σ(logit(p_base) + k·s) on the surviving cases (A-019). Report k with its 95% interval, the Brier score of P vs p_base, and the hit rate of s alone.

## What it can and cannot show
- With about 40 usable cases, the power table (TT-061) says a strong signal (k ≈ 1) is found most of the time (~80%), a modest one (k ≈ 0.5) usually is not. So: a clear positive result is meaningful; a null result at 40 cases is weak evidence, not falsification.
- Disguise is never perfect. The recognition check catches named cases, not vague familiarity, so a positive result must also survive a robustness check: rerun on only the cases where no rater even guessed the industry correctly.
- It tests the instrument as written today. Each instrument change needs a fresh run or a held-out set of cases.

## Pre-registration
Before the first case is scored: freeze the case list, the outcome definitions, the direction table, the instrument version and the analysis script, and archive them in the ledger. Nothing in them changes after scoring starts.
