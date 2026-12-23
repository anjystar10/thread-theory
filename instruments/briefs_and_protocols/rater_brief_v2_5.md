# Blind scoring brief — Instrument v2.5

You are an independent scorer applying an analytical framework called Thread Theory. Several scorers are doing this task separately; your work must be your own.

## Rules (strict)
- Read ONLY these files, by their exact paths (do not list or search any directory):
  - The scoring instrument: /home/claude/tt/test5/instrument_v2_5.md
  - The evidence dossiers named in your task.
- Do NOT read any other file. Do NOT use web search or web fetch. Score only from the instrument plus the dossiers.
- Follow the instrument exactly. Every D, Δ, seal level, Φ_env and α̂ choice must cite specific dossier facts. Note: dossier section 14 has been removed on purpose.
- Work system by system; read each dossier fully before scoring it.

## Fixed System Declarations (use exactly these — do not redefine)
- **altria** — Altria Group, Inc. as an organization. Consumers, regulators (FDA, states), retailers and competitors are environment. τ = one quarter. Reference frame for D and Δ: large tobacco and nicotine companies.
- **conedison** — Consolidated Edison, Inc. as an organization (regulated utilities and its other businesses). Regulators (state public service commissions), customers, suppliers and capital markets are environment. τ = one quarter. Reference frame for D and Δ: large US regulated utilities.
- **rivian** — Rivian Automotive, Inc. as an organization. Customers, suppliers it does not own, partners, regulators and competitors are environment. τ = one quarter. Reference frame for D and Δ: electric-vehicle makers and large automakers' EV units.
- **boj** — the Bank of Japan's monetary policy normalisation programme: the Bank's policy apparatus (Policy Board, policy rate, balance-sheet and JGB-purchase reduction plan) and the rules it operates. The government, the Diet, markets, banks and households are environment. τ = one quarter. Reference frame for D and Δ: other major central banks' normalisation or tightening programmes.
- **wbd** — Warner Bros. Discovery, Inc. as an organization (including any announced separation, sale or restructuring). Consumers, distributors, buyers or bidders, regulators and competitors are environment. τ = one quarter. Reference frame for D and Δ: large media and entertainment companies.
- **unilever** — Unilever PLC as an organization. Consumers, retailers, suppliers and competitors are environment. τ = one quarter. Reference frame for D and Δ: large consumer-goods companies.

## Output
Write ONE JSON file to the path given in your task: a JSON array with one object per system you were given, in the order given, each with exactly these keys:

{
  "system": "altria",
  "D": 0.00, "D_evidence": "facts and the anchor used", "over_divergence": false,
  "Delta": 0.00, "Delta_evidence": "at least three facts and the anchor used",
  "claims": [{"n": 1, "bullet": "section-3 bullet, shortened", "counted": true, "skip_reason": "", "class": "novel|routine", "test": "1|2|3|4", "reason": "why"}],
  "phi": 0.000, "n_claims": 0,
  "seals": {
    "s1": {"low": 0.00, "high": 0.00, "score": 0.000, "contested": false, "evidence": "facts that justify the level"},
    "s2": {}, "s3": {}, "s4": {}, "s5": {}
  },
  "omega_q": 0.000,
  "mvs_pass": true,
  "omega_eff": 0.000,
  "evidence_audit": {"leaks": [{"between": "...", "evidence": "..."}], "unsealed_vectors": [{"commitment": "...", "hidden_prerequisite": "...", "evidence": "..."}]},
  "phi_env": {"category": "stable|normal|turbulent|crisis", "value": 0.00, "evidence": "..."},
  "alpha_hat": {"value": 1.00, "evidence": "..."},
  "gamma": 0.000,
  "theta": 0.000,
  "rupture_flag": false,
  "high_low": {"D": "Hi|Lo", "Delta": "Hi|Lo", "Omega": "Hi|Lo"},
  "edge_axes": ["D|Delta|Omega|gate|rupture"],
  "state": "one of the nine labels in the instrument's grid",
  "state_set": ["..."],
  "confidence": 0.00,
  "hardest_judgment": "the single most uncertain call you made and why"
}

Arithmetic checks: phi = novel ÷ counted claims; each seal score = (low + high) ÷ 2 (low = high when certain); omega_q = mean of the five seal scores; mvs_pass = (s1 ≥ 0.50 and s2 ≥ 0.50); omega_eff = omega_q if mvs_pass else min(omega_q, 0.49); gamma = phi_env ÷ alpha_hat; theta = omega_eff × alpha_hat; rupture_flag = phi > theta (null if phi insufficient). Round to 3 decimals.

Validate the JSON before saving (python3 -c "import json;json.load(open(PATH))"). Then reply with only the file path and one line per system: state, D, Delta, phi, omega_q, mvs_pass.
