# Contributing to the 2027 Cycle

Thank you for helping build the **OWASP Top 10 for Agentic Applications — 2027** release. This document is the step-by-step guide for contributing to this folder (`agentic-top-10/2027/`). It covers three distinct tracks:

1. **[Track A — Upgrade an existing entry](#track-a--upgrade-an-existing-entry)** — existing entry owners (and their sub-teams) who are iterating on an `ASI01`–`ASI10` entry already in the repo.
2. **[Track B — Propose a new candidate entry](#track-b--propose-a-new-candidate-entry)** — working group members who are writing up a new candidate entry in `new_entry_candidates/`.
3. **[Track C — Submit your own new entry](#track-c--submit-your-own-new-entry)** — anyone who wants to put forward a vulnerability or risk that is not currently in the list.

Tracks A and B share the same pull-request workflow, style guide, and review rules. Those shared rules live in [Shared workflow](#shared-workflow) — read that section once; you will use it for every PR. Track C uses an issue form instead of a pull request.

> [!IMPORTANT]
> **All changes to this repository must be made through a pull request.** There are no exceptions for contributors — direct pushes to `main` are blocked by the `protect-main` ruleset. This applies to every change: new entries, entry upgrades, typo fixes, link repairs, artifact additions, style-guide edits, and README tweaks. If you are unsure whether your change qualifies, open a PR.

For the broader project-level contributor overview, see the repository-root [`README.md`](../../../README.md). The style guide lives in [`documentation/style/`](../../../documentation/style/README.md) and is required reading before submitting any prose.

---

## Who this is for

<!-- OPEN: the agentic repository has no .github/CODEOWNERS file. The agentic Top 10 leads must supply the owner list, and a maintainer must add the file, before this row is accurate. -->
| You are... | Use this track |
|---|---|
| Named in `CODEOWNERS` or on an entry sub-team and improving `ASI01`–`ASI10` content | [Track A](#track-a--upgrade-an-existing-entry) |
| Fixing a typo, broken link, or small style nit in any 2027 file | [Track A](#track-a--upgrade-an-existing-entry) (treat it as a small upgrade) |
| A working group member writing a new candidate entry for the 2027 list | [Track B](#track-b--propose-a-new-candidate-entry) |
| Anyone with a risk/vulnerability that no existing ASI entry covers | [Track C](#track-c--submit-your-own-new-entry) |
| Adding glossary terms, diagrams, or style updates | Open a PR against [`documentation/`](../../../documentation/) — outside the scope of this file |

---

## Before you start

Complete these once, before your first PR (Track C needs only item 1):

1. **GitHub account.** **Every change lands on `main` through a pull request — no exceptions.** Direct pushes to `main` are blocked by branch protection and will be rejected by the server. You work on a feature branch (in your fork or the upstream repo), open a PR, and merge only after it satisfies every rule in [Branch protection and what reviewers will check](#branch-protection-and-what-reviewers-will-check).
2. **Read the style guide.** Every entry must follow:
   - [`documentation/style/README.md`](../../../documentation/style/README.md) — overview
   - [`documentation/style/general.md`](../../../documentation/style/general.md) — Markdown, headings, tone, US English
   - [`documentation/style/entries.md`](../../../documentation/style/entries.md) — required sections and structure for `ASIXX` entries
   - [`documentation/style/branding.md`](../../../documentation/style/branding.md) — if you reuse project assets
3. **Skim the template.** Every entry (new or upgraded) conforms to [`agentic-top-10/2027/_template.md`](../_template.md). It defines the five required sections: *Description*, *Common Examples of the Vulnerability*, *Example Attack Scenarios*, *Prevention and Mitigation Guidelines*, *References*.
4. **Enable signed commits.** Recommended, though no rule enforces it. See [Signing your commits](#signing-your-commits).
5. **Review existing entries** in [`agentic-top-10/2027/working/`](./) so you understand tone, depth, and scope before you write.

---

## Repository layout (2027 cycle)

```
agentic-top-10/2027/
├── _template.md                # entry template — copy this for new entries (stays at cycle root)
├── working/                    # entries under review and cycle tooling
│   ├── CONTRIBUTING.md         # this file
│   ├── ASI00_Preface.md        # preface (non-numbered)
│   ├── ASI01_AgentGoalHijack.md ... ASI10_RogueAgents.md  # incumbent entries (Track A)
│   ├── new_entry_candidates/   # staging area for candidate (Track B) entries
│   └── artifacts/              # diagrams, PDFs, supporting images
└── final/                      # release surface, created at publication
```

`agentic-top-10/2027/final/` will be the canonical release surface once the cycle publishes — it will hold the release entries and be the authoritative version for readers. `agentic-top-10/2027/working/` holds the entries under review plus cycle tooling; treat its `ASIXX_*.md` files as drafts, not the current release.

Other directories you may touch indirectly:

<!-- OPEN: .github/CODEOWNERS does not exist in the agentic repository. The agentic Top 10 leads must supply the owner list and a maintainer must add the file; link it here once it exists. -->
- `.github/CODEOWNERS` — required reviewers (see [Review process](#review-process)).
- [`documentation/style/`](../../../documentation/style/README.md) — style guide.

---

## Track A — Upgrade an existing entry

Use this track if you own, or are on the sub-team for, one of the numbered entries already present in [`agentic-top-10/2027/working/`](./) (`ASI01_AgentGoalHijack.md` through `ASI10_RogueAgents.md`), or if you are making a small fix (typo, link repair, style alignment) to any 2027 file.

### Step 1 — Confirm ownership

<!-- OPEN: .github/CODEOWNERS does not exist in the agentic repository. The agentic Top 10 leads must supply the owner list before contributors can check it. -->
Check `CODEOWNERS` to confirm you (or your sub-team) are the owner for the file you plan to edit. If you are not listed and the change is non-trivial, coordinate with the listed owner first — they control merge approval.

### Step 2 — Clone or pull

If you already have a fork from previous work, sync it:

```bash
git checkout main
git fetch upstream
git merge --ff-only upstream/main
```

Otherwise, follow Track B [Step 2 — Fork and clone](#step-2--fork-and-clone).

### Step 3 — Create a feature branch

Branch from the latest `main`. Use one of these naming conventions:

- `upgrade/ASI0X-<short-slug>` — substantive upgrades. Example: `upgrade/ASI01-goal-hijack-multimodal`.
- `fix/<short-slug>` — typos, broken links, small style corrections. Example: `fix/asi04-dead-reference-link`.

```bash
git checkout -b upgrade/ASI01-goal-hijack-multimodal upstream/main
```

### Step 4 — Edit the entry in place

Edit the existing file directly — do **not** copy it into `new_entry_candidates/`. Preserve the structure required by [`agentic-top-10/2027/_template.md`](../_template.md) and [`documentation/style/entries.md`](../../../documentation/style/entries.md): the same five sections, the same heading levels, the `ASIXX:` prefix on the level-2 heading.

Scope guidance for sub-teams:

- **Prefer small, incremental PRs** over one large rewrite. Each PR should address one coherent topic (e.g., "add multimodal attack scenarios", "refresh references", "clarify mitigation #3"). Large PRs slow reviews and invite merge conflicts.
<!-- OPEN: CODEOWNERS does not exist in the agentic repository; the agentic Top 10 leads must supply it before owners can be notified this way. -->
- **Coordinate cross-entry changes.** If your upgrade touches terminology, examples, or mitigations referenced by other `ASIXX` entries, notify the affected CODEOWNERS in your PR description.
- **Artifacts go in [`agentic-top-10/2027/working/artifacts/`](./artifacts/).** Diagrams and images live there; reference them with relative links (e.g., `![Architecture](./artifacts/architecture.png)`).
- **Do not renumber entries.** Numbering is owned by the core team; propose renumbering in a separate issue.

### Step 5 — Run the style checks yourself

Before opening the PR, reread [`documentation/style/general.md`](../../../documentation/style/general.md) and [`documentation/style/entries.md`](../../../documentation/style/entries.md) and confirm:

- Heading levels are sequential (no jumps from `##` to `####`).
- Bullet lists use `*`; numbered lists use explicit numbers (`1.`, `2.`, `3.`).
- US English spellings throughout.
- No undefined jargon or acronyms.
- All internal links resolve (click through each one).
- Reference entries follow the `[Title](URL): **Publisher**` format.

### Step 6 — Commit

Signed commits are recommended; see [Signing your commits](#signing-your-commits). Group related changes into one commit; keep unrelated changes in separate commits to ease review.

```bash
git add agentic-top-10/2027/working/ASI01_AgentGoalHijack.md agentic-top-10/2027/working/artifacts/asi01-multimodal.png
git commit -S -m "ASI01: add multimodal goal-hijack attack scenario"
```

### Step 7 — Push and open the PR

```bash
git push -u origin upgrade/ASI01-goal-hijack-multimodal
```

Open the PR against `GenAI-Security-Project/GenAI-Agent-Security-Initiative:main`. Title format: `ASI0X: <short description>`. In the description:

- Summarize what changed and why.
- Note whether the sub-team has internally reviewed the change already.
- Flag any cross-entry impact (affected entries, owners notified).
- Link to the issue or discussion the upgrade responds to, if any.

### Step 8 — Review and merge

See [Review process](#review-process).

---

## Track B — Propose a new candidate entry

Use this track when you are a working group member nominating a **new** risk/vulnerability for inclusion in the 2027 list. Your proposal lives in [`agentic-top-10/2027/working/new_entry_candidates/`](./new_entry_candidates/) until the core team evaluates it for inclusion; if accepted, it is later promoted to a numbered `ASIXX_*.md` slot.

### Step 1 — Open a discussion issue (recommended)

Before writing a full entry, open a GitHub issue describing the proposed risk in a sentence or two. This lets the core team flag overlaps with existing entries (`ASI01`–`ASI10`) early and saves you writing work.

The issue is optional but strongly recommended. Skip it only if the risk is clearly novel.

### Step 2 — Fork and clone

1. Fork this repository to your GitHub account.
2. Clone your fork locally:
   ```bash
   git clone git@github.com:<your-username>/GenAI-Agent-Security-Initiative.git
   cd GenAI-Agent-Security-Initiative
   ```
3. Add the upstream remote so you can stay in sync:
   ```bash
   git remote add upstream git@github.com:GenAI-Security-Project/GenAI-Agent-Security-Initiative.git
   git fetch upstream
   ```

### Step 3 — Create a feature branch

Branch from the latest `main`. Use the naming convention `new-entry/<short-slug>`:

```bash
git checkout -b new-entry/agent-resource-exhaustion upstream/main
```

### Step 4 — Copy the template

Copy [`agentic-top-10/2027/_template.md`](../_template.md) into [`agentic-top-10/2027/working/new_entry_candidates/`](./new_entry_candidates/) and rename it using a descriptive slug (lowercase, hyphenated, no `ASIXX` prefix — numbering is assigned by the core team during promotion):

```bash
cp agentic-top-10/2027/_template.md agentic-top-10/2027/working/new_entry_candidates/agent-resource-exhaustion.md
```

### Step 5 — Fill in every template section

Your entry **must** include all five sections defined in [`agentic-top-10/2027/_template.md`](../_template.md), in the same order, at the same heading levels:

1. `## <Risk Name>` — level-2 heading. Omit the `ASIXX:` prefix for Track B; numbering is assigned at promotion.
2. `### Description` — what the risk is, at a high level. Follow the paragraph style in [`documentation/style/entries.md`](../../../documentation/style/entries.md#description).
3. `### Common Examples of the Vulnerability` — at least one numbered example. High-level categorization, not attack code. See [the *Example of Risk vs. Attack Scenario* guidance](../../../documentation/style/entries.md#technical-guidance).
4. `### Example Attack Scenarios` — at least one concrete scenario, including sample prompts, code, or request flows where applicable. This is where technical specifics belong.
5. `### Prevention and Mitigation Guidelines` — at least one actionable mitigation. Numbered list.
6. `### References` — numbered list of citations. For arXiv papers, follow the arXiv-provided citation guidance. Format: `[Title](URL): **Publisher/Outlet**`.

Follow the project-wide Markdown and tone rules in [`documentation/style/general.md`](../../../documentation/style/general.md): ATX-style headings, US English spellings, no idioms, define jargon on first use, never skip heading levels.

### Step 6 — Commit

Signed commits are recommended; see [Signing your commits](#signing-your-commits). Keep commits small and focused; one logical change per commit.

```bash
git add agentic-top-10/2027/working/new_entry_candidates/agent-resource-exhaustion.md
git commit -S -m "Propose new entry: Agent Resource Exhaustion"
```

### Step 7 — Push and open a pull request

```bash
git push -u origin new-entry/agent-resource-exhaustion
```

Open the PR against `GenAI-Security-Project/GenAI-Agent-Security-Initiative:main`. Use a clear title in the form `New entry: <Risk Name>`. Fill out the PR description with:

- A one-paragraph summary of the proposed risk.
- Why it is distinct from existing `ASI01`–`ASI10` entries.
- Any open questions you want reviewers to weigh in on.
- A link to the discussion issue from Step 1, if you opened one.

### Step 8 — Respond to review

<!-- OPEN: CODEOWNERS does not exist in the agentic repository; the agentic Top 10 leads must supply it. -->
See [Review process](#review-process). New-entry PRs typically go through several rounds of revision; expect scope, wording, and scenario feedback from CODEOWNERS.

### Step 9 — After acceptance

If the core team accepts the proposal, the agentic Top 10 leads, Rock Lambros and Keren Katz, will:

1. Rename your file from `agentic-top-10/2027/working/new_entry_candidates/<slug>.md` to the next available `agentic-top-10/2027/working/ASIXX_<PascalCaseName>.md`.
2. Add the `ASIXX:` prefix to the level-2 heading.
3. Assign a sub-team owner in `CODEOWNERS` for ongoing maintenance (which moves the entry into [Track A](#track-a--upgrade-an-existing-entry)).

---

## Track C — Submit your own new entry

Use this track if you are not on the working group and want to put forward a risk/vulnerability that no existing entry (`ASI01`–`ASI10`) covers. You do not need a fork, a branch, or signed commits: you submit through an issue form.

### Step 1 — Check for overlap

Read the existing entries in [`agentic-top-10/2027/working/`](./) and the candidates in [`agentic-top-10/2027/working/new_entry_candidates/`](./new_entry_candidates/). If your risk is a variant of one of them, leave feedback on that entry instead of submitting a new one.

### Step 2 — Open a Track C submission issue

<!-- OPEN: the Track C issue form (feedback-track-c.yml) does not exist yet. A maintainer must add it under the repository-root .github/ISSUE_TEMPLATE/, and someone with Triage or Write access must create the track-c and submission labels, before this link works. -->
Open a new issue with the [Track C submission form](https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/issues/new?template=feedback-track-c.yml). The form asks for:

1. The entry name.
2. A one-sentence description of the risk.
3. Why no existing ASI entry covers it.
4. Example incidents or links.
5. The closest existing ASI entry.
6. Your consent to publish the submission under the repository's license, the [Creative Commons Attribution-ShareAlike 4.0 International License](../../../LICENSE).

### Step 3 — Respond to questions

Watch the issue. Reviewers may ask for sources, a narrower scope, or a clearer line between your risk and an existing entry. Reply in the issue thread.

### Step 4 — What happens next

The working group reviews each submission. Submissions with support go to a short follow-up poll.

---

## Shared workflow

Everything below applies to Tracks A and B.

### Branch protection and what reviewers will check

**All changes to `main` must go through a pull request.** Direct pushes, force-pushes, and branch deletions from contributor accounts are rejected at the server. Every PR must satisfy **all** of the following before it can merge:

1. **Opened as a pull request.** The only path to `main` is a PR from a feature branch. There is no "direct commit" escape hatch for contributors.
2. **One approving review.** Approvals are dismissed when new commits are pushed, so any new commits after approval require re-approval.
3. **All review conversations resolved.**
4. **No force-pushes or deletions** on `main` (admins may bypass in emergencies; contributors cannot).

These rules are enforced by the `protect-main` ruleset on `main`. Signed commits are recommended but not enforced, and linear history is not required.

Repository admins can bypass these rules only in emergencies. Contributors should assume full enforcement at all times — if in doubt, open a PR.

### Signing your commits

Signed commits are recommended but not enforced by a rule. Set this up once per machine.

**Option 1 — SSH signing (simplest if you already push via SSH).**

1. In [GitHub → Settings → SSH and GPG keys](https://github.com/settings/keys), add your SSH public key a second time, this time with the type **"Signing Key"**.
2. Configure git locally:
   ```bash
   git config --global gpg.format ssh
   git config --global user.signingkey ~/.ssh/id_ed25519.pub
   git config --global commit.gpgsign true
   ```

**Option 2 — GPG signing.**

1. Generate or import a GPG key. Export the public key and paste it into [GitHub → Settings → SSH and GPG keys](https://github.com/settings/keys).
2. Configure git locally:
   ```bash
   git config --global user.signingkey <YOUR-GPG-KEY-ID>
   git config --global commit.gpgsign true
   ```

**Option 3 — Edit in the GitHub web UI.** Commits made through the GitHub web editor are signed automatically by GitHub's web-flow key. This is the easiest path for small fixes.

Verify a commit is signed with `git log --show-signature -1`.

### Keeping your branch current

`main` does not require linear history, but a rebased branch is easier to review. Keep your branch current with rebase:

```bash
git fetch upstream
git rebase upstream/main
# resolve conflicts if any, then:
git push --force-with-lease
```

Use `--force-with-lease` (not `--force`) so you do not clobber reviewer commits that might have been pushed to your branch.

### Commit message style

- Use the imperative mood: `ASI01: add multimodal attack scenario` (not `Added...`).
- For entry changes, prefix with the entry ID: `ASI03:`, `ASI10:`, etc.
- For cross-cutting changes, use a plain description.
- Keep the subject line under ~72 characters; elaborate in the body if needed.

### Review process

1. Open your PR. Fill out the description completely.
2. CI and any hooks run. Address any automated feedback.
<!-- OPEN: CODEOWNERS does not exist in the agentic repository, so GitHub cannot auto-request owners yet. The agentic Top 10 leads must supply the owner list and a maintainer must add the file. -->
3. Request review from at least one reviewer. Once a `CODEOWNERS` file exists, GitHub auto-requests the owners of changed paths.
4. Reviewers leave comments. Respond to each one. Either apply the suggestion or explain why not.
5. When a conversation is resolved, click **"Resolve conversation"** on it — branch protection requires all threads resolved before merge.
6. If you push new commits after approval, the existing approvals are dismissed. Re-request review.
7. Once you have **one approval** and all threads resolved, a maintainer (or you, if you have merge permissions) merges the PR into `main`.

### After merge

- Delete your feature branch from your fork.
- If your change affects other in-flight PRs (e.g., terminology shift), leave a comment on those PRs.

---

## Style and formatting (short reference)

The full style guide is authoritative: [`documentation/style/`](../../../documentation/style/README.md). Highlights:

- **Markdown.** ATX-style headings (`#`, `##`, ...), no skipped levels.
- **Language.** US English. Clear, international, jargon-defined.
- **Lists.** `*` for unordered; explicit numbers for ordered.
- **Emphasis.** `**bold**`, `*italic*`.
- **Links.** Inline, to local paths where a local equivalent exists.
- **Code.** Backticks for inline, triple backticks for blocks.
- **Tables.** Markdown pipe syntax (see [`documentation/style/general.md`](../../../documentation/style/general.md#tables)).
- **Images.** `![alt](path)`, with assets stored in [`agentic-top-10/2027/working/artifacts/`](./artifacts/).

Entry-specific rules (section order, heading level per section, *Example of Risk* vs. *Example Attack Scenario*) are detailed in [`documentation/style/entries.md`](../../../documentation/style/entries.md).

---

## Getting help

<!-- OPEN: CODEOWNERS does not exist in the agentic repository; the agentic Top 10 leads must supply it before contributors can tag owners. -->
- **Content questions** (what belongs in which section, scope of your entry): open a GitHub issue and tag the relevant CODEOWNERS.
- **Style questions**: reread [`documentation/style/entries.md`](../../../documentation/style/entries.md); if unclear, open an issue so the ambiguity gets fixed in the style guide itself.
- **Workflow / tooling questions** (signing, rebasing, branch protection): open an issue or ask in your PR description — reviewers will help.
- **General questions and discussion**: use [GitHub Discussions](https://github.com/GenAI-Security-Project/GenAI-Agent-Security-Initiative/discussions).

Thank you for contributing.
