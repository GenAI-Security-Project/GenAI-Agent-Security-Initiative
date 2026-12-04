# How the 2027 ballot results are analysed

This page fixes the analysis method for the OWASP Top 10 for Agentic Applications 2027 community ballot **before any votes are analysed**. Every later change is listed, with its reason, in [ANALYSIS-CHANGELOG.md](./ANALYSIS-CHANGELOG.md).

## The order: 60% votes, 40% incident evidence

The 2027 order of ASI01–ASI10 combines two inputs:

- **Your votes (60%).** The "Rank your top 10" question is the vote signal. We fit a standard ranking model (Plackett–Luce) and estimate its uncertainty by resampling voters. Importance and Clarity ratings are reported per entry. Clarity guides rewrites and does not affect the order.
- **Incident evidence (40%).** This is how often each risk appears in a frozen collection of public incident and vulnerability records (snapshot `T0-2026-11-29`).

The two are combined on a common rank scale. Where uncertainty means two entries cannot be told apart, they are shown as tied.

## How incident evidence is counted

Every agentic incident or disclosed-vulnerability record in the collection, about 1,300 groups of related reports, is reviewed by an automated panel of five language models from five different providers:

| Reviewer | Provider |
|---|---|
| Claude Fable 5.2 | Anthropic |
| GPT-6.2 Astra | OpenAI |
| Gemini (current Pro model) | Google |
| DeepSeek V4 Pro | DeepSeek |
| Qwen (current flagship model) | Alibaba |

Exact model versions are recorded in the lock record. None of the five is the model that originally classified the records. If a reviewer declines more than one record in ten, Claude Opus 5.5 takes its place, and the substitution is reported.

A sixth model, Jev (TypeSafe), labels the same records as an **unscored shadow reviewer**. Its answers never count toward any result. They are compared with the panel only to see whether it would be a reliable reviewer in a future cycle. Each reviewer answers two questions from the source documents:

1. Is this a genuine real-world incident or disclosed vulnerability?
2. Which of ASI01–ASI10 does it show?

An answer counts when at least three of the five agree. The panel's agreement statistics and each reviewer's results are published with the results.

**Entries the evidence cannot place.** An entry with no confirmed evidence, or too little to place it within five positions, is ranked on votes alone and marked "position not determinable from incident evidence".

**Robustness.** Results are recomputed under about ten variations: different subsets of the evidence, of the reviewers and of the data sources. Any entry whose position moves three or more places is marked "position not robust".

## Authors and privacy

- **Authors.** Votes from entry authors are handled two ways. In the main result, each voter's ratings of entries they wrote are left out. A second result leaves out self-identified authors entirely. Both are published.
- **Privacy.** Only aggregates are published. Emails, GitHub usernames and free-text answers are never published.
- **Duplicate ballots.** The last response from each verified email counts.

## New entries suggested by the community (Track B)

Suggestions are grouped when they describe the same risk, and counted by how many voters raised each one. They are then checked against the current Agentic Top 10 and LLM Top 10 entries for scope, overlap and distinctness. The project leads review the results. Suggestions with support go to a short follow-up poll.

## Decisions and changes

- **Decisions.** The project lead decides how to handle entries marked "not robust", or entries where votes and evidence disagree by three or more places. The written reason is published in the change log.
- **Who did what.** One person, the project lead, designed this method, curated the incident collection and approves changes.
- **Changes.** The method can be corrected if a real flaw is found. Each change is dated, explains the flaw and its evidence, and shows the order before and after. A change is never justified by where a particular entry lands.

## Lock record

- Incident snapshot manifest hash: *(added at lock)*
- Analysis code commit: *(added at lock)*
- Ballot responses received at lock time: *(added at lock)*
- Exact reviewer model versions: *(added at lock)*
- Lock date: *(added at lock)*
