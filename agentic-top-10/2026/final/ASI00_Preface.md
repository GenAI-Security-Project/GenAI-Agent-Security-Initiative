# OWASP Top 10 for Agentic Applications 2026

**OWASP GenAI Security Project - Agentic Security Initiative**

The information provided in this document does not, and is not intended to, constitute legal advice. All information is for general informational purposes only. This document contains links to other third-party websites. Such links are only for convenience and OWASP does not recommend or endorse the contents of the third-party sites.

## License and Usage

This document is licensed under Creative Commons, CC BY-SA 4.0.

You are free to:

* **Share:** copy and redistribute the material in any medium or format.
* **Adapt:** remix, transform, and build upon the material for any purpose, even commercially.

Under the following terms:

* **Attribution:** You must give appropriate credit, provide a link to the license, and indicate if changes were made. You may do so in any reasonable manner but not in any way that suggests the licensor endorses you or your use.
  - **Attribution Guidelines:** must include the project name as well as the name of the asset referenced.
    - OWASP Top 10 for LLMs - GenAI Red Teaming Guide
* **ShareAlike:** If you remix, transform, or build upon the material, you must distribute your contributions under the same license as the original.

For the full license text, refer to [the CC BY-SA 4.0 legal code](https://creativecommons.org/licenses/by-sa/4.0/legalcode).

## Contents

1. [Letter from the Agentic Top 10 Leaders](#letter-from-the-agentic-top-10-leaders)
2. [Agentic Top 10 at a Glance](#agentic-top-10-at-a-glance)
3. [ASI01: Agent Goal Hijack](./ASI01_AgentGoalHijack.md)
4. [ASI02: Tool Misuse and Exploitation](./ASI02_ToolMisuseAndExploitation.md)
5. [ASI03: Identity and Privilege Abuse](./ASI03_IdentityAndPrivilegeAbuse.md)
6. [ASI04: Agentic Supply Chain Vulnerabilities](./ASI04_AgenticSupplyChainVulnerabilities.md)
7. [ASI05: Unexpected Code Execution (RCE)](./ASI05_UnexpectedCodeExecutionRCE.md)
8. [ASI06: Memory & Context Poisoning](./ASI06_MemoryAndContextPoisoning.md)
9. [ASI07: Insecure Inter-Agent Communication](./ASI07_InsecureInterAgentCommunication.md)
10. [ASI08: Cascading Failures](./ASI08_CascadingFailures.md)
11. [ASI09: Human-Agent Trust Exploitation](./ASI09_HumanAgentTrustExploitation.md)
12. [ASI10: Rogue Agents](./ASI10_RogueAgents.md)

The published release also contains the following sections, which are not yet carried into this folder:

* Appendix A: OWASP Agentic AI Security Mapping Matrix
* Appendix B: Relationship to OWASP CycloneDX and AIBOM
* Appendix C: Mapping Between OWASP Non-Human Identities Top 10 (2025) and OWASP Agentic AI Top 10
* Appendix D: ASI Agentic Exploits & Incidents Tracker (maintained in [`ASI Agentic Exploits & Incidents/`](../../../ASI%20Agentic%20Exploits%20%26%20Incidents/ASI_Agentic_Exploits_Incidents.md))
* Appendix E: Abbreviations
* Acknowledgements
* OWASP GenAI Security Project Sponsors
* Project Supporters

## Letter from the Agentic Top 10 Leaders

Agentic AI systems are moving quickly from pilots to production across finance, healthcare, defense, critical infrastructure, and the public sector. Unlike task-specific automations, agents plan, decide, and act across multiple steps and systems, often on behalf of users and teams. The Agentic Security Initiative has already begun defining safeguards for Agentic applications by publishing a set of guidelines spanning the lifecycle.

Our core taxonomy (Agentic AI - Threats and Mitigations) provides a baseline definition of agents, their relationship to LLM applications, the role of autonomy, and a detailed treatment of threats and mitigations. Additional documents cover Threat Modelling (Agentic Threat Modelling Guide), Securing architecture, design, development, and deployment of Agentic apps (Securing Agentic Applications), as well as governance (State of Agentic AI Security and Governance).

These publications provide a comprehensive set of guidelines intended as a reference and an in-depth cover. Nevertheless, their breadth can make them difficult to translate into day-to-day practice for builders, defenders, and decision-makers.

Our OWASP Top 10 for Agentic Applications (or OWASP Agentic Top 10) serves as a compass and go-to reference for security leaders and practitioners to understand and address the Top 10 highest-impact threats and begin their journey.

It uses the standard and popular OWASP Top 10 format to provide concise, practical, and actionable guidance. Each entry has a brief description, common vulnerabilities, example scenarios, and most importantly, actionable mitigations that teams can start implementing today.

We aim to simplify and connect existing guidance, not contribute to an overload of overlapping guidance. We map to our Agentic AI Threats and Mitigations, which remains our foundational and detailed taxonomy that this Top 10 relies upon.

Our focus is on Agentic Apps, but these will not exist in isolation and will be part of developing an LLM App. As a result, our entries reference the OWASP Top 10 for LLM Applications and other relevant standards. These include various other OWASP Top 10s, the CycloneDX standard, the Top 10 for Non-Human Identities (NHI), and the OWASP AI Vulnerability Scoring System (AIVSS) for scoring and prioritization.

Agents amplify existing vulnerabilities. We expand on the concepts of **Least-Privilege** and **Excessive Agency** by citing **Least-Agency**. This captures our advice to organizations to avoid unnecessary autonomy; deploying agentic behavior where it is not needed expands the attack surface without adding value. Similarly, strong observability becomes non-negotiable: without clear visibility into what agents are doing, why they are doing it, and which tools they are invoking, unnecessary autonomy can quietly expand the attack surface and turn minor issues into system-wide failures.

This document is the work of the global OWASP community. Dozens of security experts from industry, academia, and government contributed threat research, red-team findings, and field-tested mitigations, with support from organizations building agentic platforms, public institutions, and product vendors.

The Acknowledgements section provides a list of our Entry Leads, Contributors, our distinguished expert review board and the organizations that took part in our review, allowing us to incorporate diverse, real-world insights.

We are indebted to them and will continue to evolve using our OWASP expert-led community-driven approach of open collaboration, peer review, and evidence from research, exploits, incidents, and challenges from real-world deployments.

With warm regards,

* John Sotiropoulos, OWASP GenAI Security Project Board Member & ASI Co-lead, Agentic Top 10 Chair
* Keren Katz, Agentic Top 10 Lead, OWASP GenAI Security Project - ASI Core Team
* Ron F. Del Rosario, OWASP GenAI Security Project Core Team Member & ASI Co-lead

## Agentic Top 10 at a Glance

| ID | Entry |
|---|---|
| ASI01 | [Agent Goal Hijack](./ASI01_AgentGoalHijack.md) |
| ASI02 | [Tool Misuse & Exploitation](./ASI02_ToolMisuseAndExploitation.md) |
| ASI03 | [Identity & Privilege Abuse](./ASI03_IdentityAndPrivilegeAbuse.md) |
| ASI04 | [Agentic Supply Chain Vulnerabilities](./ASI04_AgenticSupplyChainVulnerabilities.md) |
| ASI05 | [Unexpected Code Execution (RCE)](./ASI05_UnexpectedCodeExecutionRCE.md) |
| ASI06 | [Memory & Context Poisoning](./ASI06_MemoryAndContextPoisoning.md) |
| ASI07 | [Insecure Inter-Agent Communication](./ASI07_InsecureInterAgentCommunication.md) |
| ASI08 | [Cascading Failures](./ASI08_CascadingFailures.md) |
| ASI09 | [Human-Agent Trust Exploitation](./ASI09_HumanAgentTrustExploitation.md) |
| ASI10 | [Rogue Agents](./ASI10_RogueAgents.md) |
