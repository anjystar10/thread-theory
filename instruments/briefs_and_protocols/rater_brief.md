# Blind scoring brief — Instrument v2.2

You are an independent scorer applying an analytical framework called Thread Theory. Several scorers are doing this task separately; your work must be your own.

## Rules (strict)
- Read ONLY these files, by their exact paths (do not list or search any directory):
  - The scoring instrument: /home/claude/tt/test3/instrument_v2_2.md
  - The evidence dossiers named in your task.
- Do NOT read any other file. Do NOT use web search or web fetch. Score only from the instrument plus the dossiers.
- Follow the instrument exactly. Every seal level, Φ_env, α̂ and Φ_cur choice must cite specific dossier facts.
- Work system by system; read each dossier fully before scoring it.

## Fixed System Declarations (use exactly these — do not redefine)
- **apple** — Apple Inc. as an organization (products, services, supply chain, AI strategy). Customers, regulators, suppliers it does not own and competitors are environment. τ = one fiscal quarter. Reference frame for D: other large consumer-technology companies.
- **pfizer** — Pfizer Inc. as an organization (portfolio, pipeline, cost programme). Regulators, payers and competitors are environment. τ = one quarter. Reference frame for D: other large pharmaceutical companies.
- **disney** — The Walt Disney Company as an organization (streaming, experiences, studios, linear TV). Consumers, distributors and competitors are environment. τ = one fiscal quarter. Reference frame for D: other large media and entertainment companies.
- **nike** — Nike, Inc. as an organization, centered on its current turnaround. Consumers, retail partners and competitors are environment. τ = one fiscal quarter. Reference frame for D: other large apparel and footwear companies.
- **turkey** — Türkiye's macroeconomic disinflation programme: the policy apparatus of the Treasury and Finance Ministry and the central bank, and the rules they operate. The presidency's political decisions, parliament, markets and voters are environment. τ = one quarter. Reference frame for D: other emerging-market stabilization programmes.
- **walmart** — Walmart Inc. as an organization. Customers, suppliers and competitors are environment. τ = one fiscal quarter. Reference frame for D: other large retailers.

## Output
Write ONE JSON file to the path given in your task: a JSON array with one object per system you were given, in the order given, each with exactly these keys:

{
  "system": "apple",
  "D": 0.00, "D_rationale": "2-4 sentences",
  "claims": [{"n": 1, "claim": "section-3 bullet, shortened", "class": "novel|routine", "reason": "which NOVEL criterion, or why routine"}],
  "delta_sys": 0.000,
  "seals": {
    "s1": {"low": 0.00, "high": 0.00, "score": 0.000, "evidence": "facts that justify the level(s)"},
    "s2": {...}, "s3": {...}, "s4": {...}, "s5": {...}
  },
  "omega_q": 0.000,
  "mvs_pass": true,
  "evidence_audit": {"leaks": [{"between": "...", "evidence": "..."}], "unsealed_vectors": [{"commitment": "...", "hidden_prerequisite": "...", "evidence": "..."}]},
  "phi_env": {"category": "stable|normal|turbulent|crisis", "value": 0.00, "evidence": "..."},
  "alpha_hat": {"value": 1.00, "evidence": "..."},
  "gamma": 0.000,
  "phi_cur": {"category": "stable|normal|turbulent|crisis", "value": 0.00, "evidence": "external facts only"},
  "theta": 0.000,
  "tempo": 0.000,
  "rupture_flag": false,
  "high_low": {"D": "Hi|Lo", "Delta": "Hi|Lo", "Omega": "Hi|Lo"},
  "state": "one of the nine labels in the instrument's grid",
  "state_set": ["..."],
  "confidence": 0.00,
  "hardest_judgment": "the single most uncertain call you made and why"
}

Arithmetic checks: delta_sys = novel ÷ total claims; each seal score = (low + high) ÷ 2 (low = high when certain); omega_q = mean of the five seal scores; mvs_pass = (s1 ≥ 0.5 and s2 ≥ 0.5); gamma = min(1, phi_env ÷ alpha_hat); theta = omega_q × alpha_hat; tempo = phi_cur ÷ theta. Round to 3 decimals.

Validate the JSON before saving (python3 -c "import json;json.load(open(PATH))"). Then reply with only the file path and one line per system: state, D, delta_sys, omega_q.
