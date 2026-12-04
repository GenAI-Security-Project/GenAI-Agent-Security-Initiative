# Analysis method change log

Every change to [ANALYSIS-METHOD.md](./ANALYSIS-METHOD.md) after it was first published is listed here, newest first. Each entry gives the version, the date, the flaw that required the change, the evidence, the order before and after (once results exist), and who approved it.

| version | date | flaw | evidence | order before | order after | approver |
|---|---|---|---|---|---|---|
| 1.2 | 2026-12-04 | The Anthropic reviewer is Claude Opus 5.5. The Qwen reviewer is Qwen3.8 (2.4T) served by Fireworks, because the Qwen4 Max endpoint does not meet the zero-retention data policy. Qwen's output cap was raised to 8,000 tokens under the pre-set truncation rule. | Claude Fable 5.2 declined 17 of 100 pilot records, above the pre-set 10% threshold; Opus declined 5 of 100. | — | — | project lead |
| 1.1 | 2026-12-04 | Among entries that have measurable evidence, the incident term now reorders those entries' own vote scores by evidence rank, so that an entry with average evidence is not ranked below entries with no evidence. | Found while testing, before any votes were analysed. | — | — | project lead |
| 1.0.1 | 2026-12-03 | Names the five reviewer models and the unscored shadow reviewer. Wording only; the method is unchanged. | — | — | — | project lead |
| 1.0 | 2026-12-03 | The method was first published before any votes were analysed. The lock record (snapshot hash, code commit, response count) is added when the analysis code is complete. | — | — | — | project lead |
