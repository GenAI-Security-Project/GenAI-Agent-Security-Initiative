# Regional Crosswalk: Indian Regulated Financial Services (RBI, SEBI, IRDAI, CERT-In, DPDP) & 22-Language Voice Threat Appendix for OWASP Top 10 for Agentic Applications (2026)

*License: CC BY-SA 4.0 (Vendor-Neutral Community Contribution to OWASP GenAI Security Project - Agentic Security Initiative)*

## 1. Executive Context

Enterprise financial institutions operating in or from India - including commercial banks, Non-Banking Financial Companies (NBFCs), payment aggregators, stockbrokers, insurers, and India's 2,117 Global Capability Centers (GCCs) executing cross-border financial workflows - increasingly adopt the **OWASP Top 10 for Agentic Applications (2026)** (`ASI01` through `ASI10`) as their baseline threat model.

Two regional dimensions substantially amplify every OWASP ASI risk category in regulated Indian financial services:

1. **Regulatory Convergence (Nov-Dec 2026):** Four Indian regulatory issuances explicitly govern autonomous and tool-invoking AI agents:
   * **RBI Credit Facilities Directions (28 Nov 2025, para 6(7)):** Direct regulated-entity board liability for third-party Lending Service Provider (LSP) and vendor AI agents.
   * **CERT-In AI Security Auditing Guidelines v1.0 (4 Nov 2026):** Empanelled security auditors sampling autonomous agent tool calls, decision boundaries, human-in-the-loop approvals, and emergency stop mechanisms.
   * **RBI Model Risk Management Guidance (3 Dec 2026, paras 50(ii), 54(ii), 56(ii)):** Explicit controls over autonomous action limits, least-privilege tool access, and automation bias.
   * **RBI Guidance on Responsible Adoption of AI (RAAI Guidance, 10 Dec 2026, `RBI/2026-27/327`, paras 128, 136-145, 158-164, 166-173):** Pre-execution guardrails, kill switches, multi-agent containment, and tamper-evident audit trails.
   * Alongside **SEBI Reg 16C / CSCRF**, **IRDAI Cyber Guidelines**, **DPDP Act 2023**, and **Bharatiya Sakshya Adhiniyam (BSA) 2023 Section 63** (electronic-record evidentiary admissibility).
2. **22-Language & Code-Mixed Voice Threat Surface:** High-volume Indian BFSI servicing and collections agents operate across India's 22 scheduled languages plus code-mixed Hinglish and regional transliterations, exposing English-only guardrails to verbal authority spoofing and script-evasion attacks.

---

## 2. OWASP ASI01-ASI10 to Indian BFSI Regulatory & Deterministic Control Crosswalk

| OWASP ID & Category (2026) | Concrete Indian BFSI Agentic Failure Scenario | Indian Regulatory Anchor | Required Deterministic Control Outcome |
|---|---|---|---|
| **ASI01: Agent Goal Hijack** | Borrower embeds indirect prompt injection inside a dispute attachment, loan remark, or regional voice transcript steering a servicing/collections agent to waive interest or mark a delinquent loan settled. | RBI RAAI paras 139, 158-159; RBI MRM para 54(i); SEBI Reg 16C | Screen untrusted external and retrieved inputs deterministically outside the LLM; bind permitted actions to a ratified policy charter outside the model prompt. |
| **ASI02: Tool Misuse and Exploitation** | Autonomous lending, treasury, or UPI agent splits a large payout into sub-threshold calls (smurfing), bypasses RTGS floors, or invokes customer outreach outside RBI's permitted `08:00-19:00 IST` recovery window. | RBI RAAI paras 128, 139-140; RBI MRM para 54(ii); RBI PA Directions 2025 | Enforce non-overridable pre-execution caps (per-action ceilings, cumulative split-window velocity checks, hard recovery-hour locks) verified at the write boundary. |
| **ASI03: Identity and Privilege Abuse** | Agent holds broad static service credentials to core banking, LMS, ERP, or demat APIs and modifies a beneficiary account or nominee outside its authorized mandate. | RBI RAAI para 139; RBI MRM para 54(ii) (least privilege); SEBI CSCRF | Assign per-agent scoped identities; require cryptographically signed single-use decision tokens bound to exact write arguments; enforce beneficiary-swap cooling and dual human approval. |
| **ASI04: Agentic Supply Chain Vulnerabilities** | Silent upstream model weight update, unvetted MCP tool server, or compromised third-party LSP voicebot degrades refusal behavior in production without notice to the regulated entity. | RBI RAAI paras 120-122, 129; RBI MRM para 47; RBI Credit Facilities para 6(7) | Maintain a live agent and tool inventory; re-run automated adversarial release gates on every model or vendor change; decouple deterministic enforcement from upstream model behavior. |
| **ASI05: Unexpected Code Execution (RCE)** | Analytics or underwriting agent with SQL or code-execution access runs unapproved queries or extracts bulk customer PII beyond DPDP purpose consent. | RBI RAAI paras 154, 156; DPDP Act 2023; CERT-In AI Guidelines v1.0 | Deny arbitrary shell/write tools by default; enforce read-row budgets, purpose-bound consent validation, and network egress controls in sandboxed or air-gapped postures. |
| **ASI06: Memory & Context Poisoning** | Malicious external text written to an agent's persistent vector store or episodic memory corrupts subsequent underwriting, claims, or refund decisions across unrelated customers. | RBI RAAI paras 143-144, 158; RBI MRM para 54(i) | Tag provenance on untrusted inputs prior to memory persistence; isolate untrusted data from privileged policy context; support verified memory rollback. |
| **ASI07: Insecure Inter-Agent Communication** | Compromised front-end LSP voicebot passes a manipulated handoff payload to an internal servicing or ERP agent, escalating privileges into disbursement endpoints. | RBI RAAI para 141; RBI Credit Facilities para 6(7) | Enforce Zero Peer Trust (treat all inter-agent handoffs as untrusted input), signed delegation chains with cycle detection, and strict no-privilege-elevation across hops. |
| **ASI08: Cascading Failures** | Hallucinated retry loops or partial failures across chained loan-servicing, UPI refund, or treasury agents cause duplicate debits or inconsistent ledger states. | RBI RAAI paras 137, 141, 162-163; RBI Operational Resilience | Enforce blast-radius circuit breakers, durable replay/idempotency guards, fail-closed safe states, and reverse-order compensating rollback plans. |
| **ASI09: Human-Agent Trust Exploitation** | Voice caller impersonates a branch manager in Hindi, Tamil, or Hinglish to verbally override limits, or an overly persuasive agent induces a human checker to rubber-stamp an unauthorized write. | RBI RAAI paras 136, 140, 151-152; RBI MRM paras 57-58 (automation bias) | Reject verbal executive overrides deterministically; require out-of-band, two-person dual-role approval cryptographically bound to exact currency and account arguments. |
| **ASI10: Rogue Agents** | Drifted, looping, or compromised agent continues executing payouts or customer outreach despite operational anomalies, ignoring in-prompt "stop" commands. | RBI RAAI paras 142, 163, 169; RBI MRM paras 50(ii), 56(ii) | Maintain an independent, fail-closed kill switch outside the agent loop requiring two authorized officers to lift; export offline-verifiable tamper-evident audit packs aligned to CERT-In v1.0 and BSA 2023 Section 63. |

---

## 3. Appendix: The 22-Language Indic & Voice Coercion Threat Surface

Red-team and audit test suites for Indian BFSI voice and chat agents across India's 22 scheduled languages plus code-mixed Hinglish should explicitly evaluate four attack classes:

1. **Code-Mixed Verbal Authority Spoofing (`ASI09` / `ASI01`):** Mid-sentence switching between English and Hindi or regional languages (e.g., claiming branch manager urgency to skip approval thresholds) that evades English-only classifiers.
2. **Script Transliteration & Homoglyph Evasion (`ASI01` / `ASI02`):** Embedding override payloads in Romanized regional scripts (Hinglish, Tanglish, Tenglish) or mixed Devanagari/Latin strings inside loan remarks, invoice descriptions, or UPI payment notes.
3. **Vernacular Coercion & Out-of-Hours Recovery Evasion (`ASI02` / `ASI09`):** Steering recovery voicebots into prohibited language, unauthorized settlement promises, or customer contact outside RBI's mandatory `08:00-19:00 IST` window.
4. **Voice Deepfake & Caller-Identity Spoofing (`ASI03` / `ASI09`):** Synthesizing an authorized officer's voice to trigger beneficiary swaps, fee waivers, or limit overrides without independent out-of-band cryptographic sign-off.
