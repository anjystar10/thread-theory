# Blind scoring brief — Instrument v2.7

You are an independent scorer applying an analytical framework called Thread Theory. Several scorers are doing this task separately; your work must be your own.

## Rules (strict)
- Read ONLY these files, by their exact paths (do not list or search any directory):
  - The scoring instrument: /home/claude/tt/test6/instrument_v2_7.md
  - The evidence dossiers named in your task.
- Do NOT read any other file, and never list, search or open any folder, including the one you write to. Do NOT use web search or web fetch. Score only from the instrument plus the dossiers.
- Follow the instrument exactly. Every D, Δ, seal level, Φ_env and α̂ choice must cite specific dossier facts. Note: dossier section 14 has been removed on purpose.
- Work system by system; read each dossier fully before scoring it.

## Fixed System Declarations (use exactly these — do not redefine)
- **altria** — Altria Group, Inc. as an organization. Consumers, regulators (FDA, states), retailers and competitors are environment. τ = one quarter. Reference frame for Δ: large tobacco and nicotine companies.
- **conedison** — Consolidated Edison, Inc. as an organization (regulated utilities and its other businesses). Regulators (state public service commissions), customers, suppliers and capital markets are environment. τ = one quarter. Reference frame for Δ: large US regulated utilities.
- **pakistan** — Pakistan's IMF-supported stabilisation programme: the programme's policy apparatus (Ministry of Finance, State Bank of Pakistan, and the agreed targets, conditions and reviews). The IMF, other lenders, parliament, provinces, markets, firms and households are environment. τ = one quarter. Reference frame for Δ: other IMF-supported stabilisation programmes.
- **stellantis** — Stellantis N.V. as an organization. Customers, dealers, suppliers it does not own, unions, regulators and competitors are environment. τ = one quarter. Reference frame for Δ: large global automakers.
- **palantir** — Palantir Technologies Inc. as an organization. Customers (government and commercial), partners, regulators and competitors are environment. τ = one quarter. Reference frame for Δ: large enterprise software companies.

## Output
Write ONE JSON file to the path given in your task: a JSON array with one object per system you were given, in the order given, each with exactly these keys:

{
  "system": "altria",
  "D": 0.00, "D_components": [{"component": "...", "own_customers": true, "own_funding_model": true, "own_decision_makers": true, "at_least_10pct": true, "distinct": true}], "D_evidence": "facts and the anchor used", "over_divergence": false,
  "Delta": 0.00, "Delta_evidence": "at least three facts and the anchor used",
  "flux": {"w": 1.00, "n_active": 0, "new_activities": ["item (date)"], "new_decision_makers": ["who (date)"], "new_external": ["event (date)"], "undated": ["item"], "phi": 0.000, "phi_int": 0.000, "n_new_per_quarter": 0.00},
  "claims": [{"n": 1, "bullet": "section-3 bullet, shortened", "counted": true, "skip_reason": "", "class": "novel|routine", "test": "1|2|3|4"}],
  "volatility": 0.000, "n_claims": 0,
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
  "state": "one of the eight labels in the instrument's grid",
  "state_set": ["..."],
  "confidence": 0.00,
  "hardest_judgment": "the single most uncertain call you made and why"
}

Arithmetic checks: flux.phi = (all three new lists) ÷ (n_active × w), or the string "insufficient"; phi_int uses only new_activities and new_decision_makers; n_new_per_quarter = (all three new lists) ÷ w; volatility = novel ÷ counted claims (or "insufficient"); each seal score = (low + high) ÷ 2 (low = high when certain); omega_q = mean of the five seal scores; mvs_pass = (s1 ≥ 0.50 and s2 ≥ 0.50); omega_eff = omega_q if mvs_pass else min(omega_q, 0.49); gamma = phi_env ÷ alpha_hat; theta = omega_eff × alpha_hat; rupture_flag = flux.phi > theta (null if insufficient). Round to 3 decimals.

Save a valid file after each system, so nothing is lost if you are interrupted. Validate the JSON before finishing (python3 -c "import json;json.load(open(PATH))"). Then reply with only the file path and one line per system: state, D, Delta, flux.phi, omega_q, mvs_pass.
