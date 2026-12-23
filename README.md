# Thread Theory

**Status: parked on 23 December 2026. This framework has not been shown to predict anything, and its author has stopped developing it.**

This repository is the complete, unedited record of Thread Theory: the documents, the 26 dated predictions, the audit that took it apart, and every test that was run. It is published so that anyone can read it, check the predictions when they come due, or find something the audit missed.

## What it is

Thread Theory is a framework about how systems (companies, institutions, movements) produce new outcomes or fall apart. It describes a system with three variables:

- **Divergence (D):** how different the interacting parts are.
- **Density (Δ):** how much live material is in play.
- **Integrity (Ω):** how well the system holds together.

Combinations of high and low values give eight named states, such as Optimized Stagnation or Novel Outcome. The documents also propose equations, a "Rupture Law", and connections to mathematics.

## What the audit found

Between 4 November and 23 December 2026 the theory was audited line by line and its scoring rules were put through five rater-agreement tests and one re-score. The result is in [`audit/`](audit/): 104 logged issues (23 critical) and 47 attempted amendments. The main findings:

1. **The core terms were never tied to anything countable.** Each variable is used in two or three incompatible ways in the main document, so a system can be scored to fit almost any outcome.
2. **Several equations compare quantities on unrelated scales.** One worked example tests whether 0.234 is greater than 135. Such a test gives the same answer whatever the inputs.
3. **The mathematical "derivations" do not follow.** The Phase 2 document's links to stability theory, phase transitions and information theory are assertions, not proofs.
4. **Pinning the terms down did not work.** Successive sets of scoring rules were written (versions 2.2 to 2.7). Each drifted from the original text, and all three that were independently audited had serious findings.
5. **The states do not replicate.** In the last full test, three raters agreed on the state for 0 of 6 systems. A second panel, using a different Claude model, agreed with itself and disagreed with the first panel on 3 of 6.
6. **The worked examples were fitted after the fact.** None is a prediction.

**The documents in [`documents/`](documents/) are published as written. They contain statements such as "confirmed", "derived" and "the mathematics is closed" that the audit rejected.** Read them with [`audit/ISSUES.md`](audit/ISSUES.md) open.

## What has not been tested

No prediction has resolved yet. [`predictions/`](predictions/) holds 26 entries written between March and October 2026, with review dates from December 2026 to December 2028. They were recorded before the outcomes were known. If they come in clearly better than a plain baseline, that would be a reason to look again. Until then there is no evidence for or against the theory's forecasts.

## How this was made, and its limits

- The theory was developed by one person in long conversations with AI models (Anthropic's Claude). Earlier AI sessions extended the theory and described parts of it as established when they were not.
- The audit, the amendments, the scoring rules, the dossiers and all the rating were also done by Claude models, directed by the author. No human other than the author has reviewed any of it.
- Every rater in every test was a Claude model. Agreement between them shows that the rules were read alike, nothing more.
- The amendments were written by the AI, so the "amended" theory is partly a reconstruction and not the author's original.

## What is in here

| Folder | Contents |
|---|---|
| [`documents/`](documents/) | The five canonical documents (Word originals and text versions) and earlier versions |
| [`predictions/`](predictions/) | The Predictions Register: 26 dated entries |
| [`audit/`](audit/) | Issue register, amendments, day-by-day work log, three independent audits, a final assessment |
| [`instruments/`](instruments/) | The scoring rules, versions 2.2 to 2.7, with briefs and protocols |
| [`tests/`](tests/) | Evidence dossiers, raw rater scores and results for every test |
| [`scripts/`](scripts/) | The analysis code |
| [`HISTORY.md`](HISTORY.md) | How the project developed, in order |

## Rights

© the author (GitHub: `anjystar10`). All rights reserved. Shared for reading, criticism and checking the predictions. No licence to reuse is granted.

## If you find something

Open an issue. Criticism is the point of publishing this.
