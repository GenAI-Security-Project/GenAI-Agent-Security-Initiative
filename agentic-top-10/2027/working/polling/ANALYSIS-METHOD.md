# How the 2027 ballot results are analysed

This page fixes the analysis method for the OWASP Top 10 for Agentic Applications 2027 community ballot **before any votes are analysed**. Every later change is listed, with its reason, in [ANALYSIS-CHANGELOG.md](./ANALYSIS-CHANGELOG.md).

## The order: 60% votes, 40% incident evidence

The 2027 order of ASI01–ASI10 combines two inputs:

- **Your votes (60%).** The "Rank your top 10" question is the vote signal. We fit a standard ranking model (Plackett–Luce) and estimate its uncertainty by resampling voters. Importance and Clarity ratings are reported per entry. Clarity guides rewrites and does not affect the order.
- **Incident evidence (40%).** This is how often each risk appears in a frozen collection of public incident and vulnerability records (snapshot `T0-2026-11-29`).

**How the two are combined.** In each of several thousand paired resamples, the vote order and the evidence order are turned into rank-based scores. The vote score is computed over all ten entries. For the entries the evidence can place (see below), the evidence order decides which of those entries' own vote scores each one receives: the entry with the most evidence gets the best of their vote scores, and so on. Evidence therefore only reorders entries that have it, and never moves them as a group above or below entries without it. An entry with evidence scores 0.6 × votes + 0.4 × evidence; an entry without it scores on votes alone. Each entry gets a median rank and a 90% interval. Where two neighbouring entries cannot be told apart (the upper one ranks above the lower one in fewer than 80% of resamples), they are shown as one unordered group.

## How incident evidence is counted

**Which records.** Every agentic group of related reports in the collection's development and audit partitions, under the primary grouping setting, whatever its event type: 1,688 review units at lock (this count also includes groups that exist only under the stricter grouping used as a sensitivity). The synthetic partition is never used. A group whose source licences do not allow sending its text to an outside service is left out and counted. Source families that have not yet been given their own limit fall under a default limit on which kinds of records they may supply (`default_ceiling`); that default is the ceiling for families not yet mapped, and it is not deny-by-default: such families are still used.

**Who reviews them.** An automated panel of five language models from five different providers:

| Reviewer | Provider | Served by |
|---|---|---|
| Claude Opus 5.5 | Anthropic | Anthropic |
| GPT-6.2 Astra | OpenAI | OpenAI |
| Gemini 4 Argon | Google | Google Vertex |
| DeepSeek V4 Pro | DeepSeek | Wafer |
| Qwen3.8 (2.4T) | Alibaba | Fireworks |

Claude Opus 5.5 replaced Claude Fable 5.2, which declined more than one pilot record in ten. Qwen3.8 is served by Fireworks because the Qwen4 Max endpoint does not meet the zero-retention data policy. Both changes are in the change log (1.2). The exact model versions are `claude-opus-5-5`, `gpt-6.2-astra`, `google/gemini-4-argon`, `deepseek/deepseek-v4-pro-0813`, `qwen/qwen3.8-2.4t-a95b`. None of the five is the model that originally classified the records.

A sixth model, Jev (TypeSafe), labels the same records as an **unscored shadow reviewer**. Its answers never count toward any result. They are compared with the panel only to see whether it would be a reliable reviewer in a future cycle.

**How they answer.** Each reviewer answers two questions from the source documents, with one fixed rubric:

1. Is this a genuine real-world incident or disclosed vulnerability?
2. Which of ASI01–ASI10 does it show?

The Anthropic and OpenAI reviewers run at the provider's default temperature, because those models do not accept a temperature setting; the other three run at temperature 0. Answers are a small structured object, capped at 2,000 output tokens at low reasoning effort. Qwen's cap was raised to 8,000 tokens under the pre-set truncation rule. A refused, truncated, invalid or failed answer counts as an abstention. Share of records each reviewer abstained on, at lock: `claude-opus-5-5` 6.9%, `gpt-6.2-astra` 0.0%, `google/gemini-4-argon` 2.5%, `deepseek/deepseek-v4-pro-0813` 0.0%, `qwen/qwen3.8-2.4t-a95b` 0.0%.

**Budget and coverage.** Reviewing has a hard cap of $1,000, and the run stops before it would pass the cap. The work runs in a fixed order: the audit partition first, then the development partition, then the groups that exist only under the stricter grouping, if money remains. Coverage for each step is published with the results. A group that not every reviewer has answered is not labelled; it is counted as incomplete.

**The label rule.** A group is genuine when at least three reviewers answer "yes" ("can't tell" and abstentions are not a yes). An entry applies when at least three reviewers tick it. A group counts as evidence for an entry when it is genuine **and** the entry applies. If fewer than three reviewers answer at all, the group gets no label, and these are counted.

**Entries the evidence cannot place.** The rules are applied in this order:

1. An entry with no labelled evidence is ranked on votes alone and marked "not observed in the incident data".
2. Each entry's evidence count gets a 90% rank interval. An entry whose interval spans more than five positions is ranked on votes alone and marked "position not determinable from incident evidence".
3. The remaining entries ("measurable") are ranked among themselves.

"Measurable" keeps the expected number of entries wrongly given incident weight below one. It is not a guarantee for every entry: if all ten entries truly had equal rates, there would still be about a 61% chance that at least one entry is wrongly given incident weight.

Rank intervals reflect count noise; label uncertainty is shown by the leave-one-judge-out and Dawid–Skene sensitivities.

## Robustness and flags

Results are recomputed under these variations:

- audit partition only;
- realized incidents only, disclosed vulnerabilities only, and both together;
- leaving out each source feed in turn;
- fractional counts for groups that show several entries;
- the stricter grouping setting;
- Dawid–Skene labels instead of the three-of-five rule;
- leave-one-judge-out (three of the remaining four must agree).

Any entry whose position moves three or more places under these is marked **"position not robust"**. A variation that could not label every group it needs is shown as incomplete and does not set this flag. The older corroborated counts and a stronger-provenance count are shown side by side for comparison and never set a flag. So is a version in which entries without evidence get a neutral evidence score instead of their vote score.

An entry whose vote rank and evidence rank (among the measurable entries) differ by three or more places is marked **"votes and evidence disagree"**.

The panel's agreement statistics (Fleiss κ), each reviewer's abstention rate and agreement with the majority, and the share of the original classifier's labels that the panel confirms are published with the results.

## Authors and privacy

- **Authors.** Votes from entry authors are handled two ways. In the main result, each voter's ratings of entries they wrote are left out. A second result leaves out self-identified authors entirely. Both are published.
- **Privacy.** Only aggregates are published. Emails, GitHub usernames and free-text answers are never published. Breakdowns by affiliation, role or familiarity are suppressed for any group smaller than five.
- **Duplicate ballots.** The last response from each verified email counts.

## New entries suggested by the community (Track B)

Suggestions are grouped when they describe the same risk, and counted by how many voters raised each one. They are then checked against the current Agentic Top 10 and LLM Top 10 entries for scope, overlap and distinctness. The project leads review the results. Suggestions with support go to a short follow-up poll.

## Decisions and changes

- **Decisions.** The blended order is the result. The project lead decides how to handle entries marked "not robust", or entries where votes and evidence disagree. The written reason is published in the change log.
- **Who did what.** One person, the project lead, designed this method, curated the incident collection and approves changes.
- **Changes.** The method can be corrected if a real flaw is found. Each change is dated, explains the flaw and its evidence, and shows the order before and after. A change is never justified by where a particular entry lands. The change log is [ANALYSIS-CHANGELOG.md](./ANALYSIS-CHANGELOG.md).

## Lock record

- Method version: 1.2
- Incident snapshot manifest hash: `e26cfc26a286d15878280f48086cadff60447163bd44151bdddd025c0e848e60`
- Analysis code commit: `8697c3c6a16521cc1c4256ca8802448964f42eaa` (analysis code tree `8ebb2f01436fa8d2b57b69d3e07ed606d40e8b2b`)
- Ballot responses received at lock time: 0
- Lock date: 2026-12-04
