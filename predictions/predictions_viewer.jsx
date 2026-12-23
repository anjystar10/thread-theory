import { useState } from "react";

const PALETTE = {
  bg: "#080E1A",
  surface: "#0D1829",
  card: "#111E30",
  border: "#1A2D45",
  accent: "#2E75B6",
  accentDim: "#1A4A7A",
  green: "#2E7D32",
  greenDim: "#1B4D1E",
  amber: "#B8860B",
  amberDim: "#5C4306",
  text: "#E8F0F8",
  muted: "#6A8FAD",
  faint: "#3A5470",
  white: "#F5F9FF",
};

const predictions = [
  { id: "001", system: "Kick Platform", domain: "Tech / Social", state: "Niche Stabilization", review: "Sep 2027", type: "domain" },
  { id: "002", system: "Nvidia / AI Scaling", domain: "Tech / Financial", state: "Measurement Incomplete", review: "TBD", type: "incomplete" },
  { id: "003", system: "Tesla, Inc.", domain: "Tech / Industrial", state: "Layer Transition", review: "Dec 2028", type: "domain" },
  { id: "004", system: "Universality Class", domain: "Cross-Domain Theory", state: "Identical critical behavior across domains", review: "Dec 2028", type: "phase2" },
  { id: "005", system: "Tier 3 / β_Δ Test", domain: "Cross-Domain Theory", state: "β_Δ > 0 in all Tier 3 systems", review: "Dec 2028", type: "phase2" },
  { id: "006", system: "Self-Acceleration", domain: "Cross-Domain Theory", state: "β_Δ increasing signals active cascade", review: "Dec 2028", type: "phase2" },
  { id: "007", system: "OpenAI Inc.", domain: "Organizational", state: "Novel Outcome / Rupture", review: "Dec 2027", type: "condB" },
  { id: "008", system: "Apple Intelligence", domain: "Technological", state: "Optimized Stagnation", review: "Dec 2026", type: "condB" },
  { id: "009", system: "US Commercial Real Estate", domain: "Financial", state: "Baseline Decay → Novel Outcome", review: "Dec 2027", type: "condB" },
  { id: "010", system: "GLP-1 Drug Paradigm", domain: "Scientific / Medical", state: "Controlled Outcome", review: "Dec 2028", type: "positive" },
  { id: "011", system: "LLM Scaling Paradigm", domain: "Tech / Scientific", state: "Novel Outcome (transition)", review: "Dec 2027", type: "condB" },
  { id: "012", system: "Saudi Vision 2030", domain: "Political / Economic", state: "Spark Without Fuel", review: "Dec 2027", type: "condB" },
  { id: "013", system: "European Union", domain: "Political / Institutional", state: "Optimized Stagnation", review: "Dec 2027", type: "condB" },
  { id: "014", system: "US Two-Party System", domain: "Political / Social", state: "Entropic Dissolution", review: "Nov 2028", type: "condB" },
  { id: "015", system: "Legacy Mainstream Media", domain: "Social / Media", state: "Baseline Decay", review: "Dec 2026", type: "condB" },
  { id: "016", system: "Podcast Ecosystem", domain: "Creative / Media", state: "Controlled Outcome", review: "Dec 2027", type: "positive" },
  { id: "017", system: "Elite University Credential", domain: "Social / Educational", state: "Latent Decay (bifurcating)", review: "Dec 2027", type: "condB" },
  { id: "018", system: "NBA Global Expansion", domain: "Sports / Commercial", state: "Laminar Emergence", review: "Dec 2027", type: "positive" },
  { id: "019", system: "US Higher Education", domain: "Educational / Economic", state: "Latent Decay → Baseline Decay", review: "Dec 2028", type: "condB" },
  { id: "020", system: "Bitcoin Institutional", domain: "Financial / Tech", state: "Controlled Outcome / Tier 3", review: "Dec 2027", type: "positive" },
];

const connections = [
  { id: "1", label: "Ω_Q ↔ Lyapunov Stability", result: "0.5 neutral point derived from first principles; M_Ω geometric interpretation" },
  { id: "2", label: "θ ↔ Phase Transitions", result: "Rupture Law as spinodal condition; Γ as universality class boundary" },
  { id: "3", label: "Φ ↔ Shannon Entropy Rate", result: "System Heat formally defined; self-eroding channel capacity" },
  { id: "4", label: "Tier 3 / V_s ↔ RG Flow", result: "V_s formally defined; tier-skipping impossibility proved" },
  { id: "5", label: "Ω_Q ↔ Free Energy", result: "Rupture as thermodynamic melting; Connections 1–5 unified" },
  { id: "6", label: "Tier 3 ↔ Bifurcation Cascades", result: "Γ triple convergence; tipping-point self-acceleration detectable" },
];

const documents = [
  { name: "Thread Theory v3.0", subtitle: "The Sealed Master Edition", words: "67,038", role: "Complete framework. All theory, all variables, all mechanics. Sealed pre-validation." },
  { name: "Practitioner's Manual", subtitle: "Gap 1 — Analyst Edition", words: "3,441", role: "Full five-phase procedure for trained practitioners. Scored predictions, design, intervention." },
  { name: "Field Guide", subtitle: "Gap 1 — General Edition", words: "3,729", role: "Plain-language procedure for anyone. Same framework, accessible entry point." },
  { name: "Phase 2 Mathematics", subtitle: "Gap 3 — 6 Connections", words: "8,029", role: "Thread Theory connected to Lyapunov, phase transitions, Shannon, RG flow, thermodynamics, bifurcations." },
  { name: "Predictions Register", subtitle: "Gap 2 — 20 Entries", words: "16,903", role: "Live prospective predictions. Locked conditions. Full accountability system. Empirical validation in progress." },
];

const states = [
  { name: "Controlled Outcome", d: "High", delta: "High", omega: "High", desc: "Breakthrough under control" },
  { name: "Latent Decay", d: "High", delta: "Low", omega: "High", desc: "Dormant, unused potential" },
  { name: "Novel Outcome / Rupture", d: "High", delta: "High", omega: "Low", desc: "Uncontrolled emergence" },
  { name: "Spark Without Fuel", d: "High", delta: "Low", omega: "Low", desc: "Potential without activation" },
  { name: "Laminar Emergence", d: "Low", delta: "High", omega: "High", desc: "Smooth, gradual compounding" },
  { name: "Optimized Stagnation", d: "Low", delta: "High", omega: "High", desc: "Perfect execution, wrong destination" },
  { name: "Entropic Dissolution", d: "Low", delta: "Low", omega: "Low", desc: "High noise, no signal" },
  { name: "Baseline Decay", d: "Low", delta: "Low", omega: "Low", desc: "All variables below threshold" },
];

function TypeBadge({ type }) {
  const cfg = {
    condB: { label: "COND B", bg: "#2A1A3A", color: "#C084FC" },
    positive: { label: "POSITIVE", bg: "#1B3A1E", color: "#4ADE80" },
    phase2: { label: "PHASE 2", bg: "#1A2A4A", color: "#60A5FA" },
    domain: { label: "DOMAIN", bg: "#1A2A3A", color: "#94A3B8" },
    incomplete: { label: "INCOMPLETE", bg: "#3A2A10", color: "#FCD34D" },
  };
  const c = cfg[type] || cfg.domain;
  return (
    <span style={{ background: c.bg, color: c.color, fontSize: 9, fontFamily: "monospace", padding: "2px 6px", borderRadius: 2, letterSpacing: "0.08em", fontWeight: 700 }}>
      {c.label}
    </span>
  );
}

function VarGauge({ label, symbol, value, color, desc }) {
  return (
    <div style={{ background: PALETTE.card, border: `1px solid ${PALETTE.border}`, borderRadius: 4, padding: "20px 24px", flex: 1 }}>
      <div style={{ display: "flex", alignItems: "baseline", gap: 10, marginBottom: 8 }}>
        <span style={{ fontFamily: "Georgia, serif", fontSize: 36, fontWeight: 700, color, letterSpacing: "-0.02em" }}>{symbol}</span>
        <span style={{ color: PALETTE.muted, fontSize: 11, letterSpacing: "0.12em", fontFamily: "monospace" }}>{label}</span>
      </div>
      <div style={{ height: 3, background: PALETTE.border, borderRadius: 2, marginBottom: 10, overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${value}%`, background: color, borderRadius: 2, transition: "width 1.2s ease" }} />
      </div>
      <p style={{ color: PALETTE.muted, fontSize: 12, margin: 0, lineHeight: 1.5 }}>{desc}</p>
    </div>
  );
}

export default function ThreadTheory() {
  const [activeTab, setActiveTab] = useState("register");
  const [hoveredEntry, setHoveredEntry] = useState(null);

  const tabStyle = (tab) => ({
    padding: "8px 18px",
    background: activeTab === tab ? PALETTE.accent : "transparent",
    color: activeTab === tab ? PALETTE.white : PALETTE.muted,
    border: `1px solid ${activeTab === tab ? PALETTE.accent : PALETTE.border}`,
    borderRadius: 3,
    cursor: "pointer",
    fontSize: 12,
    fontFamily: "monospace",
    letterSpacing: "0.06em",
    fontWeight: activeTab === tab ? 700 : 400,
  });

  return (
    <div style={{ background: PALETTE.bg, minHeight: "100vh", fontFamily: "system-ui, -apple-system, sans-serif", color: PALETTE.text }}>

      {/* HEADER */}
      <div style={{ borderBottom: `1px solid ${PALETTE.border}`, padding: "48px 48px 40px" }}>
        <div style={{ display: "flex", alignItems: "flex-start", justifyContent: "space-between", flexWrap: "wrap", gap: 24 }}>
          <div>
            <div style={{ display: "flex", alignItems: "center", gap: 16, marginBottom: 8 }}>
              <span style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.accent, letterSpacing: "0.18em", background: PALETTE.accentDim, padding: "3px 10px", borderRadius: 2 }}>FRAMEWORK</span>
              <span style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.green, letterSpacing: "0.18em", background: PALETTE.greenDim, padding: "3px 10px", borderRadius: 2 }}>EMPIRICAL VALIDATION ACTIVE</span>
            </div>
            <h1 style={{ margin: "0 0 6px", fontSize: 52, fontWeight: 900, letterSpacing: "-0.03em", color: PALETTE.white, lineHeight: 1 }}>
              THREAD THEORY
            </h1>
            <p style={{ margin: 0, color: PALETTE.muted, fontSize: 15, letterSpacing: "0.06em", fontFamily: "monospace" }}>
              Universal Emergence Engineering Framework · v3.0 · Pre-Validation Edition
            </p>
          </div>
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap" }}>
            {[["20", "Predictions Open"], ["6", "Phase 2 Connections"], ["5", "Documents"], ["Dec 2026", "First Resolution"]].map(([val, label]) => (
              <div key={label} style={{ background: PALETTE.card, border: `1px solid ${PALETTE.border}`, borderRadius: 4, padding: "12px 18px", textAlign: "center", minWidth: 80 }}>
                <div style={{ fontSize: 22, fontWeight: 800, color: PALETTE.accent, fontFamily: "monospace", letterSpacing: "-0.02em" }}>{val}</div>
                <div style={{ fontSize: 10, color: PALETTE.muted, letterSpacing: "0.1em", marginTop: 2 }}>{label}</div>
              </div>
            ))}
          </div>
        </div>
      </div>

      <div style={{ padding: "40px 48px", display: "flex", flexDirection: "column", gap: 40 }}>

        {/* THESIS */}
        <div style={{ background: PALETTE.card, border: `1px solid ${PALETTE.accentDim}`, borderLeft: `4px solid ${PALETTE.accent}`, borderRadius: 4, padding: "24px 28px" }}>
          <p style={{ margin: 0, fontSize: 16, lineHeight: 1.7, color: PALETTE.text, maxWidth: 900 }}>
            Thread Theory models how independent elements — <span style={{ color: PALETTE.accent, fontFamily: "monospace" }}>Threads</span> — interact within a structured environment — a <span style={{ color: PALETTE.accent, fontFamily: "monospace" }}>Node</span> — to produce outcomes governed by three primary variables. It is a framework for predicting and engineering emergence across complex systems, validated through prospective locked predictions across twelve domains.
          </p>
        </div>

        {/* THREE VARIABLES */}
        <div>
          <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.muted, letterSpacing: "0.14em", marginBottom: 16 }}>THE THREE VARIABLES</div>
          <div style={{ display: "flex", gap: 16, flexWrap: "wrap" }}>
            <VarGauge symbol="D" label="DIVERGENCE" value={72} color="#60A5FA" desc="The degree of foundational axiom variation between load-bearing Threads. High D creates the conditions for genuine emergence." />
            <VarGauge symbol="Δ" label="DENSITY" value={58} color="#A78BFA" desc="The rate and volume of genuinely novel, decision-forcing Thread content entering the Node per natural cycle time τ." />
            <VarGauge symbol="Ω" label="INTEGRITY" value={76} color="#34D399" desc="Structural coherence of the Node's constraint architecture across five seals. The holding variable. Ω_Q > 0.5 = compounding. Below = decay." />
          </div>
        </div>

        {/* TABS */}
        <div>
          <div style={{ display: "flex", gap: 8, marginBottom: 24, flexWrap: "wrap" }}>
            {[["register", "PREDICTIONS REGISTER"], ["phase2", "PHASE 2 MATHEMATICS"], ["states", "EIGHT STATE MAP"], ["documents", "DOCUMENT SET"]].map(([tab, label]) => (
              <button key={tab} style={tabStyle(tab)} onClick={() => setActiveTab(tab)}>{label}</button>
            ))}
          </div>

          {/* REGISTER TAB */}
          {activeTab === "register" && (
            <div>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 16 }}>
                <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.muted, letterSpacing: "0.14em" }}>20 ENTRIES · ALL STAGE A · ALL STATUS OPEN</div>
                <div style={{ display: "flex", gap: 16, fontSize: 11, fontFamily: "monospace" }}>
                  {[["COND B", "#C084FC"], ["POSITIVE", "#4ADE80"], ["PHASE 2", "#60A5FA"], ["DOMAIN", "#94A3B8"]].map(([label, color]) => (
                    <span key={label} style={{ color }}>{label}</span>
                  ))}
                </div>
              </div>
              <div style={{ border: `1px solid ${PALETTE.border}`, borderRadius: 4, overflow: "hidden" }}>
                {/* Header */}
                <div style={{ display: "grid", gridTemplateColumns: "52px 1fr 160px 200px 100px", background: PALETTE.surface, padding: "10px 16px", borderBottom: `1px solid ${PALETTE.border}` }}>
                  {["#", "System", "Domain", "Predicted State", "Review"].map(h => (
                    <div key={h} style={{ fontFamily: "monospace", fontSize: 10, color: PALETTE.faint, letterSpacing: "0.12em" }}>{h}</div>
                  ))}
                </div>
                {predictions.map((p, i) => (
                  <div
                    key={p.id}
                    onMouseEnter={() => setHoveredEntry(p.id)}
                    onMouseLeave={() => setHoveredEntry(null)}
                    style={{
                      display: "grid",
                      gridTemplateColumns: "52px 1fr 160px 200px 100px",
                      padding: "11px 16px",
                      background: hoveredEntry === p.id ? PALETTE.surface : (i % 2 === 0 ? PALETTE.card : PALETTE.bg),
                      borderBottom: i < predictions.length - 1 ? `1px solid ${PALETTE.border}` : "none",
                      transition: "background 0.15s",
                      alignItems: "center",
                      gap: 8,
                    }}
                  >
                    <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.faint }}>#{p.id}</div>
                    <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                      <TypeBadge type={p.type} />
                      <span style={{ fontSize: 13, color: PALETTE.text, fontWeight: 500 }}>{p.system}</span>
                    </div>
                    <div style={{ fontSize: 11, color: PALETTE.muted, fontFamily: "monospace" }}>{p.domain}</div>
                    <div style={{ fontSize: 12, color: PALETTE.muted, fontStyle: "italic" }}>{p.state}</div>
                    <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.amber }}>{p.review}</div>
                  </div>
                ))}
              </div>
              <div style={{ marginTop: 16, display: "flex", gap: 24, fontSize: 12, color: PALETTE.muted }}>
                <span>Condition B candidates: <span style={{ color: "#C084FC" }}>9</span></span>
                <span>Positive predictions: <span style={{ color: "#4ADE80" }}>4</span></span>
                <span>Phase 2 theoretical: <span style={{ color: "#60A5FA" }}>3</span></span>
                <span>First resolution: <span style={{ color: PALETTE.amber }}>Dec 31, 2026</span></span>
              </div>
            </div>
          )}

          {/* PHASE 2 TAB */}
          {activeTab === "phase2" && (
            <div>
              <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.muted, letterSpacing: "0.14em", marginBottom: 16 }}>6 OF 6 CONNECTIONS COMPLETE · 70–80% FORMALIZED · 20–30% AWAITING SPECIALIST EMPIRICAL VALIDATION</div>
              <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
                {connections.map((c, i) => (
                  <div key={c.id} style={{ background: PALETTE.card, border: `1px solid ${PALETTE.border}`, borderLeft: `3px solid ${PALETTE.green}`, borderRadius: 4, padding: "16px 20px", display: "flex", alignItems: "flex-start", gap: 20 }}>
                    <div style={{ fontFamily: "monospace", fontSize: 22, fontWeight: 800, color: PALETTE.accentDim, minWidth: 28 }}>{c.id}</div>
                    <div style={{ flex: 1 }}>
                      <div style={{ fontFamily: "monospace", fontSize: 13, color: PALETTE.accent, fontWeight: 700, marginBottom: 6 }}>{c.label}</div>
                      <div style={{ fontSize: 13, color: PALETTE.muted, lineHeight: 1.5 }}>{c.result}</div>
                    </div>
                    <div style={{ background: PALETTE.greenDim, color: PALETTE.green, fontFamily: "monospace", fontSize: 10, padding: "3px 8px", borderRadius: 2, letterSpacing: "0.1em", whiteSpace: "nowrap", fontWeight: 700 }}>COMPLETE</div>
                  </div>
                ))}
              </div>
              <div style={{ marginTop: 20, background: PALETTE.surface, border: `1px solid ${PALETTE.border}`, borderRadius: 4, padding: "16px 20px" }}>
                <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.muted, letterSpacing: "0.12em", marginBottom: 10 }}>8 NEW RESULTS DEFERRED TO v4</div>
                <div style={{ display: "flex", flexWrap: "wrap", gap: 8 }}>
                  {["Γ formalization", "Universality class prediction", "V_s formal definition", "Tier 3 calculable condition", "Ω_Q as free energy well depth", "Rupture Law three-way derivation", "Γ triple convergence", "Tipping point self-acceleration"].map(r => (
                    <span key={r} style={{ background: PALETTE.accentDim, color: PALETTE.accent, fontSize: 11, fontFamily: "monospace", padding: "3px 10px", borderRadius: 2 }}>{r}</span>
                  ))}
                </div>
              </div>
            </div>
          )}

          {/* STATES TAB */}
          {activeTab === "states" && (
            <div>
              <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.muted, letterSpacing: "0.14em", marginBottom: 16 }}>THE EIGHT STATE MAP — EVERY SYSTEM FALLS INTO ONE OF THESE STATES</div>
              <div style={{ display: "grid", gridTemplateColumns: "repeat(2, 1fr)", gap: 12 }}>
                {states.map((s, i) => {
                  const isPositive = ["Controlled Outcome", "Laminar Emergence"].includes(s.name);
                  const isNegative = ["Novel Outcome / Rupture", "Entropic Dissolution", "Baseline Decay"].includes(s.name);
                  const borderColor = isPositive ? PALETTE.green : isNegative ? "#DC2626" : PALETTE.amber;
                  return (
                    <div key={s.name} style={{ background: PALETTE.card, border: `1px solid ${PALETTE.border}`, borderLeft: `3px solid ${borderColor}`, borderRadius: 4, padding: "16px 18px" }}>
                      <div style={{ fontWeight: 700, fontSize: 14, color: PALETTE.white, marginBottom: 6 }}>{s.name}</div>
                      <div style={{ display: "flex", gap: 8, marginBottom: 8 }}>
                        {[["D", s.d], ["Δ", s.delta], ["Ω", s.omega]].map(([sym, val]) => (
                          <span key={sym} style={{
                            fontFamily: "monospace", fontSize: 11, padding: "2px 8px", borderRadius: 2,
                            background: val === "High" ? PALETTE.greenDim : PALETTE.surface,
                            color: val === "High" ? PALETTE.green : PALETTE.faint,
                            border: `1px solid ${val === "High" ? PALETTE.greenDim : PALETTE.border}`
                          }}>{sym}: {val}</span>
                        ))}
                      </div>
                      <div style={{ fontSize: 12, color: PALETTE.muted, fontStyle: "italic" }}>{s.desc}</div>
                    </div>
                  );
                })}
              </div>
            </div>
          )}

          {/* DOCUMENTS TAB */}
          {activeTab === "documents" && (
            <div>
              <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.muted, letterSpacing: "0.14em", marginBottom: 16 }}>THE COMPLETE DOCUMENT SET · ALL VALIDATED · ALL CONSISTENT</div>
              <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
                {documents.map((doc, i) => (
                  <div key={doc.name} style={{ background: PALETTE.card, border: `1px solid ${PALETTE.border}`, borderRadius: 4, padding: "18px 22px", display: "flex", alignItems: "flex-start", gap: 20 }}>
                    <div style={{ fontFamily: "monospace", fontSize: 28, fontWeight: 900, color: PALETTE.accentDim, minWidth: 36, lineHeight: 1 }}>{String(i + 1).padStart(2, "0")}</div>
                    <div style={{ flex: 1 }}>
                      <div style={{ display: "flex", alignItems: "baseline", gap: 12, marginBottom: 4 }}>
                        <span style={{ fontWeight: 700, fontSize: 15, color: PALETTE.white }}>{doc.name}</span>
                        <span style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.muted }}>{doc.subtitle}</span>
                      </div>
                      <div style={{ fontSize: 13, color: PALETTE.muted, lineHeight: 1.6 }}>{doc.role}</div>
                    </div>
                    <div style={{ textAlign: "right", whiteSpace: "nowrap" }}>
                      <div style={{ fontFamily: "monospace", fontSize: 16, fontWeight: 700, color: PALETTE.accent }}>{doc.words}</div>
                      <div style={{ fontFamily: "monospace", fontSize: 10, color: PALETTE.faint, marginTop: 2 }}>WORDS</div>
                    </div>
                  </div>
                ))}
                <div style={{ background: PALETTE.surface, border: `1px solid ${PALETTE.border}`, borderRadius: 4, padding: "14px 22px", display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                  <span style={{ fontFamily: "monospace", fontSize: 12, color: PALETTE.muted, letterSpacing: "0.1em" }}>TOTAL WORD COUNT</span>
                  <span style={{ fontFamily: "monospace", fontSize: 20, fontWeight: 900, color: PALETTE.white }}>99,140</span>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* SUCCESS CRITERION */}
        <div style={{ background: PALETTE.surface, border: `1px solid ${PALETTE.border}`, borderRadius: 4, padding: "24px 28px" }}>
          <div style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.muted, letterSpacing: "0.14em", marginBottom: 16 }}>SUCCESS CRITERION — THE TRANSITION FROM FRAMEWORK TO VALIDATED ENGINEERING TOOL</div>
          <div style={{ display: "flex", gap: 16, flexWrap: "wrap" }}>
            {[
              { label: "Condition A", desc: "Independent practitioner achieves an outcome rated <20% probability by at least two conventional methods", status: "pending" },
              { label: "Condition B", desc: "Thread Theory correctly predicts structural failure of a system conventional analysis rated >70% healthy, documented before failure", status: "active" },
              { label: "Condition C", desc: "Measurably superior outcomes across three or more independent domains, each prospectively documented", status: "pending" },
            ].map(c => (
              <div key={c.label} style={{ flex: 1, minWidth: 200, background: PALETTE.card, border: `1px solid ${c.status === "active" ? PALETTE.accentDim : PALETTE.border}`, borderRadius: 4, padding: "16px 18px" }}>
                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 8 }}>
                  <span style={{ fontFamily: "monospace", fontSize: 12, fontWeight: 700, color: c.status === "active" ? PALETTE.accent : PALETTE.muted }}>{c.label}</span>
                  <span style={{
                    fontFamily: "monospace", fontSize: 9, padding: "2px 6px", borderRadius: 2,
                    background: c.status === "active" ? PALETTE.accentDim : PALETTE.surface,
                    color: c.status === "active" ? PALETTE.accent : PALETTE.faint,
                    letterSpacing: "0.1em"
                  }}>{c.status === "active" ? "9 CANDIDATES" : "NOT YET TRIGGERED"}</span>
                </div>
                <p style={{ margin: 0, fontSize: 12, color: PALETTE.muted, lineHeight: 1.6 }}>{c.desc}</p>
              </div>
            ))}
          </div>
        </div>

        {/* FOOTER */}
        <div style={{ borderTop: `1px solid ${PALETTE.border}`, paddingTop: 20, display: "flex", justifyContent: "space-between", alignItems: "center", flexWrap: "wrap", gap: 12 }}>
          <span style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.faint }}>Thread Theory v3.0 · Pre-Validation Edition · June 2026</span>
          <span style={{ fontFamily: "monospace", fontSize: 11, color: PALETTE.faint }}>
            Next milestone: <span style={{ color: PALETTE.amber }}>Dec 31, 2026</span> — Entries 008 & 015 resolve simultaneously
          </span>
        </div>
      </div>
    </div>
  );
}
