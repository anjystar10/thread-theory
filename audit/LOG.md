# Work log

Day-by-day record of the audit and testing work, written by the AI as it went. "I" is the Claude model doing the work; "the author" is the theory's author. Times are the author's local time.

## 2026-11-04

- Identified canonical v3 = outputs/THREAD_THEORY_v3.docx; v3_FINAL is an older draft (TT-047).
- Nine independent auditors read every document line by line: 499 findings; lead verification added 55. All 554 deduplicated into 50 master issues.
- Verified the core suspects myself against the v3 text. Corrected two of my own earlier assumptions: ω and Γ are defined in v3 (the defects are their units and computability, not absence); tier names in the documents are consistent (the Local/Propagating naming was my teaching error).
- Designed Amendment Batch 1 (A-001 to A-017) and wrote Scoring Instrument v2.
- Ran blind Inter-Rater Test #2 (3 raters, same dossiers): Ω_Q pass 0/6 → 5/6; rater offsets removed; Δ 3/6 → 4/6; D 6/6 → 5/6; unanimous state 1/6 → 2/6 (5/6 counting borderline alternatives). New issue TT-050 (cut-off sensitivity).
- A usage-limit interruption paused the work mid-run; all agents resumed and completed. Rater C listed two empty folders it was told not to touch; nothing was visible, result kept.

## 2026-11-10

- [Logged late, on 20 Dec, see TT-060.] On your instruction to keep working, created tasks for Test #3.
- Wrote Instrument v2.1: fixed-pool density rule (claims taken from the dossier's hard-data section in order, max 25) and the Edge rule (state set when a score is within 0.05 of a cut-off).
- Commissioned six fresh dossiers (Apple, Pfizer, Disney, Nike, Türkiye disinflation programme, Walmart), all completed.
- Launched three blind raters (A opus, B sonnet, C opus). All three were cut off by a usage limit before producing output.
- All of it lived only in the session scratchpad and was lost when the cloud environment was replaced; nothing from Test #3 survived. Redone on 20 Dec.

## 2026-12-20

- Session resumed after a five-week pause. Found the workspace wiped; ledger data intact on the server (50 issues, 18 amendments, 1 log day).
- Rebuilt the workspace: re-extracted the five published documents (v3 67,031 words; Register 22,037; Phase 2 8,029; Field Guide 3,729; Manual 3,441) and copied the ledger.
- Checked other chats for Thread Theory changes since 10 Nov: none to the documents. The 13 Dec 'debate' chat noted Thread Theory has never faced an adversary outside one model family; carried into TT-055.
- Wrote a new dossier brief dated 20 Dec, adding section 8 'External environment' and a rule that hard-data bullets state their comparison.
- Commissioned eight dossiers: the six Test #3 systems plus independent duplicates for Apple and Türkiye (first test of dossier-writer variance). All eight completed.
- Self-audit of my own fixes: 11 items (SA-01 to SA-11). Two regressions confirmed against v3 text: the Seal-Grid mean dropped the Minimum Viable Seal (v3 L265, L301); the Laminar/Controlled cut at 0.5 × θ is underived.
- Wrote Instrument v2.2: MVS gate, clarified seal level rule, external-only current load, provisional Laminar boundary.
- Designed A-019 (Thread Theory as a log-odds shift on the baseline forecast) so the falsification test measures D/Δ/Ω, not rater agreement.
- Power simulation (4,000 runs per cell): at a modest true signal k = 0.5, 20 entries detect it 24% of the time; 50 → 46%; 120 → 77%; 200 → 92%. At k = 1.0: 20 → 59%, 50 → 92%. False alarms about 5%. TT-061; A-025.
- Added TT-051 to TT-061 and A-019 to A-025; revised A-002 text (TT-058). Started the ledger archive (TT-060 fix).
- Drafted the disguised known-outcome backtest protocol v0.1 (A-024c) and archived it.
- First independent audit (of Instrument v2.2): 45 findings, 2 critical. Main one: my 'density' measure was v3's Flux formula (v3 L577 vs L579), verified in the text. Recorded as TT-062 to TT-074 with all 45 findings attached; A-026 to A-032 added; A-004/A-005/A-006/A-008/A-015/A-021/A-022/A-023 corrected or superseded; four 'fixed' statuses were found to be untrue (TT-070).
- Wrote Instrument v2.3 (Density/Flux split, bottom-up seals, gate at 0.75, ordered claim rules, official-score procedure). Rater copies of all dossiers made with the consensus-forecast section removed (A-032).
- Updated the ledger page (version 1797774873-f5ce): Archive tab, Superseded status, all rater tests shown.
- Author gave blanket permission (14:54). Tried cross-family raters for TT-055: workspace cannot reach Hugging Face (allowlist 403); an HF sandbox was refused, 402 Payment Required. Blocked; logged.
- Author asked what Hugging Face was for and whether same-model rating is intellectually honest. Answered: only for non-Claude raters; same-family rating measures wording clarity, not independent judgment or truth. Relabelled Test #2 and TT-055 as 'Claude-family raters'.
- Inter-Rater Test #3 (Claude-family, v2.3, fresh dossiers): D 6/6, Density 6/6, Flux 5/6, Ω_Q 4/6, no rater offsets. The 0.75 gate failed 18/18 scorings: integrity axis degenerate, so the 5/6 state agreement does not count (TT-076, TT-084). Writer variance: Apple Ω_Q 0.725 vs 0.625; Türkiye Γ 0.933 vs 0.667; same states.
- Second independent audit (of v2.3): of the 45 prior findings, 15 fixed, 23 partly, 3 not fixed, 4 fixes created new problems; 25 new findings, 2 critical. Verified against v3: my 'tempo restored to v3' (A-028) was a second misreading (v3 L1003–L1015, L4009–L4011, L2826). Recorded as TT-075 to TT-085; A-033 to A-038 added; A-021/A-027/A-028/A-030 superseded.
- Wrote Instrument v2.4 (tempo undetermined, rupture flag at any integrity, gate at 0.50 under rescoped anchors, no-deficit = 0.75, materiality, core/unresolved definitions, macro-skip fix, consensus banned as comparison, defined official scores).
- Archived: instruments v2.2–v2.4, all briefs, both independent audits, the self-audit, the power and analysis scripts, all eight dossiers and all six Test #3 rater outputs.
- Launched Inter-Rater Test #4: v2.4, same six dossiers, three fresh blind Claude raters (A opus, B sonnet, C opus).

## 2026-12-21

- Late on 20 Dec: all three Test #4 raters were cut off by the 5-hour usage limit (out of usage credits). Rater B had already saved a valid file; A and C were resumed on 21 Dec and finished.
- Author said 'work' (12:30). Workspace and all Test #3/#4 files intact.
- Pulled v3's own description of every state (L987–L1204, L2436–L2442, L4549) and wrote Direction Table v1 (A-039): signs for deterioration, breakthrough and discontinuity questions, each row tied to a v3 line. Found that v3 already ranks decay-state collapse speed (L1174–L1180): logged as hypothesis H-6 (TT-088), a partial answer to TT-028.
- Drafted Dossier Brief v2 (A-037): one fact per bullet, year-on-year comparison first, standard metrics first, new sections for governance and incentives, an inventory of live activities, peer comparison, and consensus kept in a separate section removed from scorer copies.
- Wrote the Test #4 analysis script with the A-038 degenerate-axis check and the A-019 signal under Direction Table v1.
- Inter-Rater Test #4 (Claude-family, v2.4, same dossiers): D 5/6, Density 6/6, Flux 6/6, Ω_Q 5/6, no offsets; integrity axis live (5 High / 1 Low); unanimous state 3/6, all disagreements at cut-off edges. Density degenerate (6/6 High; TT-086). Rupture flag never fired (TT-089). Abstentions 2/6, 2/6, 4/6 by question type (TT-087). Walmart D split 0.40 vs 0.60 (TT-090).
- Marked TT-076 and TT-084 Verified (Claude-family evidence); added verification notes to TT-077 and TT-079; added TT-086 to TT-090 and A-039; archived Direction Table v1, Dossier Brief v2 draft, the Test #4 script and all three Test #4 rater files.
- Test #5 design: a deliberately mixed sample to test the Density axis (Altria, Con Edison, Rivian, Bank of Japan normalisation, Warner Bros. Discovery, Unilever), with three independent dossiers each for Altria and Con Edison to measure writer variance properly.
- Finalised the dossier brief for Test #5. Caught and removed text that would have told dossier writers about the framework (mentions of rater tests, audits, issue IDs, and the word 'Thread'); fixed a wrong section pointer (consensus is section 14, not 11).
- Commissioned ten dossiers (sonnet researchers). All ten saved (2,794–3,914 words). Altria (b) used a numbered list in section 3, and several bullets in several dossiers hold more than one fact: writers only partly follow the one-fact rule (evidence for TT-083).
- Wrote Instrument v2.5 (small changes so Test #5 stays comparable): dossier v2 section pointers; distinct-logic rule for D (TT-090); symmetric Density anchors with a below-0.50 rule (TT-086); first-fact boundary, target vs guidance, level-relative rate threshold (TT-079); no double use of a fact for α̂ and Seal 1 (TT-082).
- Wrote the Test #5 rater brief with declarations for the six new systems, made blind copies (section 14 removed from all ten), and wrote the Test #5 analysis script (adds three-dossier writer variance).
- Launched nine blind Claude raters in three separate runs (main six systems; dossier set b; dossier set c), so no rater sees two dossiers on the same system.
- About 14:00 all nine were cut off by the 5-hour usage limit (third limit stop in two days). Two Sonnet raters (sets b and c) had already saved valid files.
- Author said 'work' (20:22). Resumed the other seven raters. Early signal from the two saved files: Density scored below 0.50 for Altria (0.30–0.35) and once for Con Edison (0.45); Stable Equilibrium appeared for the first time.
- Sets b and c completed (six raters). Two more raters reported listing the raters folder against the brief (five occurrences in all, nothing seen): new issue TT-091, fix = private output folder per rater from Test #6.
- About 21:30 the three main-set raters were stopped by the usage limit again (fourth stop). Author said 'work' (22:09). Scheduled an automatic resume for 22:35, after the 22:30 reset.
- Flux vs rupture threshold across all 53 scorings with numeric Flux: Φ 0.00–0.43 (median 0.31), θ 0.28–0.84 (median 0.61); flag fired twice, both Türkiye with a capped θ. Root cause of TT-089 found: scale mismatch; under High Ω the flag is practically unreachable. Fix needs calibration on known ruptures (backtest).
- Writer variance, sets b vs c (three raters each): all official inputs within 0.075; official states match (Altria Stable Equilibrium both; Con Edison Stable Equilibrium, set c also on the Optimized Stagnation edge). Caveat: quiet systems. Recorded in TT-054; TT-086 updated (Density can go Low); new TT-092 (Con Edison set-b dossier too thin on current-quarter facts: Flux insufficient for two raters).
- Read the scheduled wake-up at 22:35 and resumed the three Test #5 main-set raters; told them to save early. All three finished.
- Test #5 complete (Claude-family, v2.5): D 5/6, Density 6/6, Flux 5/6, Ω_Q 5/6; unanimous state 0/6; every axis splits 3 High / 3 Low. Results in the Test #5 table.
- CORRECTION: two conclusions reported earlier today from partial data were wrong (results do not depend on the dossier writer; the rupture flag cannot fire under High Ω). Logged as TT-097 with a rule against concluding from incomplete tests. The two log lines above that state them are left in place as a record.
- Traced the Altria split: only dossier a reported the smoke-free goals 'under reassessment' (28 Jan 2026). That fact failed the gate for two raters and flipped the state (TT-094). Proposed two writers per system and a merged dossier (A-041).
- Found that the official rule reported a 2–1 gate split as certain (TT-093); wrote the v2.6 rule and recomputed all 16 scored dossiers: one changes (Altria a) (A-040).
- Split Flux by novelty test: 14 of 173 novel ratings (8%) are new events. Checked v3 L579: Flux is new active Threads ÷ total active Threads, so v2.2–v2.5 measured volatility of results instead (TT-095). New inventory-based Flux; old measure renamed Volatility (A-042).
- Bank of Japan Divergence split (0.40 vs 0.55) traced to the public-body clause; clause rewritten (TT-096, A-043).
- Tested probability-weighted states against hard states (soft_state.py): mixed result, not adopted (TT-050). First run crashed when passed a single rater; fixed and rerun.
- Wrote Instrument v2.6 and dossier brief v3 with the merge procedure. Both untested. The Manual, Field Guide, v3, Phase 2 and the register were not changed.
- Before publishing, corrected three errors in my own draft records (count of High Ω flag firings, a muddled Divergence note, abstention range).
- Updated TT-050, TT-054, TT-086 (Verified), TT-087, TT-089 (raised to major, root cause corrected), TT-090, TT-092; added TT-093 to TT-097 and A-040 to A-043.
- Archived instruments v2.5 and v2.6, briefs, scripts, all ten Test #5 dossiers and all nine rater files.
- 22:49 — Author switched the session model to Claude Fable 5.2 and said Fable should do the reasoning and logic 'for the entire thing'. Decision logged: from now on the main reasoning AND all helper agents (dossier researchers, raters, auditors) run on Fable. Everything before this point today ran on Opus 5.6 (raters: Opus and Sonnet). Consequences noted: Test #6 will differ from Tests #1–#5 in rater model as well as instrument, so a bridge re-score of Test #5 dossiers by Fable raters is needed to separate the two; all raters are still one model family (TT-055 unchanged). Instrument v2.6 and dossier brief v3 were drafted by Opus and will be re-checked by Fable before Test #6.

## 2026-12-22

- 03:46 — Author said 'work'. From this point the session and every helper agent run on Claude Fable 5.2, at the author's instruction.
- Put up a five-item task list (re-check, independent audit, bridge re-score, Test #6, logging).
- Read Instrument v2.6, rater brief v2.5 and dossier brief v3 in full; re-read v3's Flux section (L1844–L1954), Rupture Law (L2818–L2906) and tempo section (L997–L1047); pulled the whole ledger (97 issues, 43 amendments) into the workspace to check for earlier rulings.
- Launched the bridge re-score: three blind Fable raters, each with a private output folder (TT-091 fix), scoring the six Test #5 main-set dossiers under the OLD rules (v2.5). Purpose: separate the effect of the rater model from the effect of the rule changes.
- Re-check findings on the Opus-drafted v2.6: Divergence anchors mixed two standards and put 'two logics' on the cut-off (TT-098); the Flux fix was still not v3's rule (TT-099); the Altria Seal 1 split was also a reading problem (TT-100); the Edge code could make integrity High through the gate alone (TT-101, no effect on existing data); Density's cut-off sits on its most common score (TT-102, open); a consensus source line survived in one blind copy (TT-103).
- Found in v3 itself (L2902–L2906) that rupture for the Kick example needs about 16 times the current rate of new Threads: the amended capacity convention α̂ ≈ 1 has no basis in v3. TT-089 root cause rewritten; flag stays uncalibrated.
- Wrote Instrument v2.7 (A-044 to A-047), rater brief v2.7, dossier brief v3.1 and merge procedure v1. Checked the dossier brief for framework words: none.
- Author asked for Fable's unbiased opinion of Thread Theory (03:50). Given in chat and archived: sensible lens, no evidence yet that it predicts; rough 10–20% chance it shows forecasting skill under its own rule; recommendation to freeze the rules soon and move to the backtest.
- Test #6 design: Altria and Con Edison with four independent writers each (two merged dossiers per system, to test whether merging removes the writer effect found in Test #5), plus three new systems with two writers each: Pakistan's IMF programme, Stellantis, Palantir. Launched all 14 dossier writers (Fable) under brief v3.1.
- Launched an independent Fable auditor on v2.7 (fidelity to v3, consistency, ambiguity, bias, construct validity, gaming). Raters will not start until its findings are dealt with.
- Wrote official_v27.py (official scores under v2.7) and checked it against the 16 scored dossiers: one signal changes (WBD discontinuity +1 → 0) because the uncalibrated rupture flag no longer overrides the Direction Table; abstentions become 5/16, 5/16, 7/16.
- A-042 and A-043 marked Superseded (by A-045 and A-044). Updated TT-050, TT-089, TT-094, TT-095, TT-096.
- All 14 Test #6 dossiers saved (2,956–3,698 words, 15 sections each). Process error: launching 14 writers at once exhausted a shared web-search allowance, so writers completed only 8–20 searches. Common gaps: peer figures (nearly all), Con Edison's 17 Dec steam decision (all four), headcount and pay facts; 4–14 inventory items per dossier have no start date. Not merged, not scored.
- Altria coverage check: all four writers found the smoke-free goals under reassessment, the 14 May 2026 leadership change and the Imperial Brands approach (one mentions Imperial only briefly). In Test #5 one of three found the reassessment. All four mark the Vision and the 2028 EPS goal as ANCHOR.
- Bridge re-score complete (three Fable raters, Test #5 main dossiers, old rules v2.5). Within the Fable panel: every input within 0.10 on 6/6 systems, same state from all three raters on 6/6 (original Opus/Sonnet panel: 0/6), rater SD roughly halved. Between panels: official state differs on 3 of 6 (Altria Baseline Decay vs Stable Equilibrium; Rivian Novel Outcome vs Emergent; Unilever Stable Equilibrium vs Optimized Stagnation), and Rivian's deterioration signal is +1 from one panel and −1 from the other. Logged as TT-104.
- 03:59 — Author: 'hold up, based on Fable's opinion this looks like a dead end.' Work paused: no merging, no gap-filling, no raters launched. The independent auditor of v2.7 was already running and is left to finish.
- Independent audit #3 (fresh Fable agent) of Instrument v2.7 returned 29 findings: 3 critical, 20 major, 5 minor, 1 note. Critical: the new absolute Divergence scale (A-044, written tonight) is not v3's Divergence, which is conceptual distance between Threads (v3 gives single-logic Bitcoin D = 0.90); a dropped ANCHOR goal can score 0.00, 0.25 or 0.75 on Seal 1 under three rules with no precedence (A-046, written tonight); Direction Table v1 still lets the rupture flag change signs while the instrument says it has no effect. Also: Flux numerator and denominator are different populations; Density and Γ both depart from v3; Flux affects nothing, so Test #6 could not validate it. So the Fable re-check introduced new drift from v3, as the Opus drafts did. Findings archived in full; NOT acted on, because work is paused. v2.7 must not be used as it stands.

## 2026-12-23

- Author asked whether Thread Theory is a dead end and asked for a straight answer. Fable's answer: yes, as something to keep working on. Root cause given: the core terms were never tied to anything countable, so the theory could fit any outcome; pinning them down changed the theory and still did not give stable results (five rule sets); the equations compared quantities on unrelated scales; the theory grew by elaboration with an agreeing AI, not by testing.
- Author's decision (17:39): move on. 'It was a good journey.' Thread Theory is PARKED as of 23 Dec 2026. No further development.
- State at closing: 104 issues and 47 amendments logged; Instrument v2.7 failed its independent audit (29 findings) and must not be used; Test #6 stopped with 14 unmerged dossiers that have gaps; no rater ran on v2.7. v3, the Manual, Field Guide, Phase 2 and the Predictions Register (26 locked entries) are unchanged and kept.
- Only condition for reopening: the 26 locked predictions, which resolve during 2027, come in clearly better than a plain baseline. Nothing has been deleted.
