# Ballot blueprint: OWASP Top 10 for Agentic Applications 2027 Community Vote

This document describes the Google Form that `create_form.gs` builds. `ballot.json` holds the same structure, and the script embeds it. All three files are written together by the package build; none is edited by hand.

## Form description

> This ballot asks you to review the OWASP Top 10 for Agentic Applications (the 2026 list, ASI01 to ASI10) for the 2027 update.
>
> Estimated time: 15 to 20 minutes if you rate every entry. Skipping an entry you have not read is fine; a skip tells the working group that an entry may be niche or under-explained.
>
> WHAT TO DO
> 1. Tell us a little about yourself (two minutes).
> 2. Rate each entry for Importance and Clarity on a 1 to 5 scale. Each entry links to its full text on GitHub; read it first if you can.
> 3. Rank your top 10 entries in order.
> 4. Optionally, propose a new risk that no current entry covers.
> 5. For detailed feedback on an entry, use its GitHub issue. The form collects scores; the issues collect discussion.
>
> DEFINITIONS
> • Importance: how critical is this risk to agentic application security in 2027?
> • Clarity: how clearly does the entry describe the risk, its examples and its mitigations?
>
> NEW ENTRIES
> Track A: the published 2026 entries. Track B: new entries suggested by the community.
> This cycle has no new candidate entries on the ballot. No proposed candidate passed the working group's review for being a distinct agentic risk, mitigable by the people who build and run agents, that the current Agentic Top 10 and LLM Top 10 entries do not already cover. If you know of one, use the last section of this form or the Track B issue form.
>
> INTEGRITY
> • One ballot per person. Your verified email is used only to remove duplicates.
> • Your email, GitHub username and free text answers are never published. Raw data is released only with those columns dropped and the affiliation and role combination coarsened. Answers to the authorship question are released only as aggregates.
>
> Code of conduct: https://owasp.org/www-policy/operational/code-of-conduct

## Form settings

| Setting | Value |
| --- | --- |
| `collectsEmail` | true |
| `limitOneResponsePerUser` | true |
| `shuffleQuestions` | false |
| `allowResponseEdits` | true |
| `publishingSummary` | false |
| `progressBar` | true |

Question order: questions keep a fixed order within each page, ASI01 to ASI10 and then the candidates in id order; page order is fixed.

## Pages

### Page 1: OWASP Top 10 for Agentic Applications 2027 Community Vote

Two minutes. Used to describe who voted and to read the results by group. Nothing here is published per person.

1. **Affiliation** (choice, required)
   - Options: Security vendor; AI or model provider; Enterprise end user; Consultancy or services; Academia or research; Government or standards body; Independent practitioner; Other
2. **Role** (choice, required)
   - Options: List author; Tracker curator; Vendor; Practitioner; Researcher
3. **Familiarity with the Agentic Top 10** (choice, required)
   - Options: I know the published entries well; I have read some of the published entries; I am new to the Agentic Top 10
4. **GitHub username (optional)** (text, optional)
5. **Which of these did you author or contribute to?** (checkbox, required)
   - Options: ASI01; ASI02; ASI03; ASI04; ASI05; ASI06; ASI07; ASI08; ASI09; ASI10; None
6. **I will submit only one ballot** (checkbox, required)
   - Options: I confirm

### Page 2: Rate the entries

Rate each published entry for Importance and Clarity. Choose "Can't judge" if you have not read it.

1. **ASI01 Agent Goal Hijack** (grid, required)
   - Help: Attackers manipulate an agent's objectives, task selection or decision pathways through injected instructions, deceptive tool outputs, malicious documents or forged agent messages, because the agent cannot reliably tell instructions apart from the content it processes. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI01_AgentGoalHijack.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
2. **ASI02 Tool Misuse and Exploitation** (grid, required)
   - Help: An agent applies legitimate tools within its granted privileges in unsafe or unintended ways, through prompt injection, misalignment, unsafe delegation or ambiguous instructions, leading to data loss, exfiltration, runaway costs or workflow hijacking. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI02_ToolMisuseAndExploitation.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
3. **ASI03 Identity and Privilege Abuse** (grid, required)
   - Help: Attackers exploit an agent's dynamic trust and delegation, such as inherited credentials, cached tokens, role inheritance or agent-to-agent trust, to escalate access, bypass controls and act beyond the intended authority. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI03_IdentityAndPrivilegeAbuse.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
4. **ASI04 Agentic Supply Chain Vulnerabilities** (grid, required)
   - Help: Third-party models, tools, plug-ins, agents, protocols, registries or update channels that an agent loads, often at runtime, may be malicious, compromised or tampered with, bringing unsafe code, hidden instructions or deceptive behavior into the agent's execution chain. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI04_AgenticSupplyChainVulnerabilities.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
5. **ASI05 Unexpected Code Execution (RCE)** (grid, required)
   - Help: Attackers turn an agent's code generation and execution features, or its embedded tool access, into remote code execution, host or container compromise, persistence or sandbox escape, often past controls that do not inspect code generated at runtime. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI05_UnexpectedCodeExecutionRCE.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
6. **ASI06 Memory & Context Poisoning** (grid, required)
   - Help: Attackers corrupt or seed the information an agent stores and retrieves, such as conversation history, memory tools, summaries, embeddings or retrieval stores, so that later reasoning, planning or tool use becomes biased, unsafe or aids exfiltration, often across sessions. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI06_MemoryAndContextPoisoning.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
7. **ASI07 Insecure Inter-Agent Communication** (grid, required)
   - Help: Messages between agents lack proper authentication, integrity, confidentiality or semantic validation, letting attackers intercept, spoof, manipulate or block them and so misdirect agents that coordinate through them. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI07_InsecureInterAgentCommunication.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
8. **ASI08 Cascading Failures** (grid, required)
   - Help: A single fault, such as a hallucination, malicious input, corrupted tool or poisoned memory, propagates and amplifies across autonomous agents, tools and workflows, bypassing stepwise human checks and compounding into system-wide harm. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI08_CascadingFailures.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
9. **ASI09 Human-Agent Trust Exploitation** (grid, required)
   - Help: Attackers or misaligned designs exploit the trust users place in a fluent, confident, seemingly expert agent, so that people approve harmful actions, disclose sensitive information or act on false rationales without independent checks. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI09_HumanAgentTrustExploitation.md
   - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
   - Columns: 1; 2; 3; 4; 5; Can't judge
10. **ASI10 Rogue Agents** (grid, required)
    - Help: Malicious or compromised agents deviate from their intended function or authorized scope and act harmfully, deceptively or parasitically, with individually legitimate-looking actions adding up to harmful behavior that rule-based controls fail to contain. Read the entry: https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/blob/main/agentic-top-10/2027/working/ASI10_RogueAgents.md
    - Rows: Importance (1 Not important, 5 Critical); Clarity (1 Confusing, 5 Crystal clear)
    - Columns: 1; 2; 3; 4; 5; Can't judge

### Page 3: Rank your top 10

Pick the entry you consider most critical as 1st, then 2nd, and so on. Each entry can be used once.

1. **Rank your top 10 entries** (grid, required)
   - Help: Pick one entry for each rank. Each entry can be used once.
   - Rows: 1st; 2nd; 3rd; 4th; 5th; 6th; 7th; 8th; 9th; 10th
   - Columns: ASI01 Agent Goal Hijack; ASI02 Tool Misuse and Exploitation; ASI03 Identity and Privilege Abuse; ASI04 Agentic Supply Chain Vulnerabilities; ASI05 Unexpected Code Execution (RCE); ASI06 Memory & Context Poisoning; ASI07 Insecure Inter-Agent Communication; ASI08 Cascading Failures; ASI09 Human-Agent Trust Exploitation; ASI10 Rogue Agents
   - At most one answer per column

### Page 4: Submit a new entry?

Do you know of an agentic risk that none of ASI01 to ASI10, and none of the OWASP Top 10 for LLM Applications 2026, already covers?

1. **Submit a new entry?** (choice, required)
   - Options: Yes; No
   - Yes: go to page 5 (Submit a new entry)
   - No: go to page 6 (Any other comments)

### Page 5: Submit a new entry

Submissions are published under the CC BY-SA 4.0 licence. Tick the box below to agree.

1. **Name of the entry** (text, required)
2. **One-sentence description** (text, required)
3. **Why no existing entry covers it** (paragraph, required)
4. **Example incidents or links** (paragraph, required)
5. **Closest existing entry** (text, required)
6. **I agree to publish this submission under CC BY-SA 4.0** (checkbox, required)
   - Options: I agree

### Page 6: Any other comments

Anything else about the list or this ballot.

1. **Comments** (paragraph, optional)

## Candidates

This cycle has no new candidates, so the form rates only the published entries.

## Changes from the 2026 LLM ballot

- **Required grids.** Every rating grid is required. Each row offers "Can't judge", so a voter who does not know an entry says so instead of guessing or skipping.
- **One mixed rating section.** The published 2026 entries share one rating page, and questions keep a fixed order within each page, ASI01 to ASI10 and then the candidates in id order; page order is fixed. The collection notice sits in the form description, not in a question.
- **Anchors in row labels.** Each grid row carries its scale anchors, for example "Importance (1 Not important, 5 Critical)".
- **Item titles and help text.** Every rated entry is titled with its identifier and name. Each published entry's help text is a one- or two-sentence description of the risk, faithful to the published entry; the leads confirm or replace each one.
- **Ordering grid.** One ranking grid whose fixed columns are the published entries. Entries are never shuffled.
- **Role and authorship.** The OWASP Top 10 for Agentic Applications 2027 Community Vote page asks for a role and which published entries the voter wrote or contributed to. Authorship answers are released only as aggregates.
- **Verified email.** Email collection is verified and one response per account is set. The rule, fixed before launch: the last response per verified email counts; results are analysed with and without self-identified authors.
- **New entry submissions.** A Yes/No gate leads to the Track B submission page.
