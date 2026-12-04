# Community Review Polling

OWASP Top 10 for Agentic Applications 2027: community review and voting.

This folder holds everything needed to run the community vote and the feedback issues. One Google Form covers the published 2026 entries; this cycle has no new candidates. One GitHub issue per entry collects qualitative comments.

## Folder layout

```
polling/
├── README.md                              # this file
├── .gitignore
├── .github/
│   └── ISSUE_TEMPLATE/
│       ├── feedback-track-a.yml           # issue form for feedback on a published entry
│       ├── feedback-track-b.yml           # issue form for new entry submissions
│       └── config.yml                     # disables blank issues, adds the vote link
├── forms/
│   ├── create_form.gs                     # Apps Script: builds the Google Form
│   ├── ballot.json                        # the form structure the script embeds
│   ├── blueprint.md                       # human-readable form spec
│   └── update_guide.md                    # how to change the form before and after launch
└── scripts/
    ├── issues.json                        # labels and rendered issue payloads
    └── create_issues.py                   # bulk issue creator
```

GitHub serves issue forms only from the repository-root `.github/ISSUE_TEMPLATE/`. The files under `polling/.github/ISSUE_TEMPLATE/` must be copied there, and their labels created, before the issue links work. The rest stays where it is.

## Run order

Each step gates the next.

### 1. Create the form (Apps Script)

Paste `forms/create_form.gs` into a new Apps Script project and run `createBallotForm()`. The execution log prints the Published URL, the Edit URL, the Form ID and one `SETTINGS:` line. After the run, set Settings > Responses > Collect email addresses to Verified and confirm it.

### 2. Create the feedback issues

`scripts/issues.json` holds every label and every rendered issue. The script creates the labels first, then posts the issues as written.

```bash
python3 agentic-top-10/2027/working/polling/scripts/create_issues.py --form-url <Published URL> --dry-run
GH_TOKEN="$(gh auth token)" python3 agentic-top-10/2027/working/polling/scripts/create_issues.py --form-url <Published URL>
```

`--form-url` must equal `_meta.form_url` in `issues.json`. The script is idempotent on labels but **not** on issues. Re-running creates duplicates.

### 3. Land the issue templates

Once step 2 has created the labels and the ballot URL is final, copy `polling/.github/ISSUE_TEMPLATE/*.yml` to `.github/ISSUE_TEMPLATE/` in the repository root.

## Why one form

One URL to promote and one audience. A voter rates every published entry in one sitting.

## Voter integrity

A public OWASP vote is a brigading target. The integrity story:

- **Verified email collection** is on, and the form accepts one response per signed-in account. The last response per verified email counts.
- **GitHub username** is optional and used only as a soft cross-check against repository activity.
- **Affiliation, role and familiarity** allow stratified analysis without disqualifying any voter.
- **Authorship**: voters say which published entries they wrote or contributed to. Results are analysed with and without self-identified authors.
- **Can't judge** is offered on every rating row, so voters who do not know an entry need not guess.

## Known limitations

- **Section deep-linking**: Google Forms always opens at page 1. Voters arriving from an entry's GitHub issue must page through to the rating section.
- **Fixed order**: entries and ordering columns always appear in id order, ASI01 to ASI10 and then the candidates. Nothing is shuffled.
- **Brigading risk**: a public form is a brigading target. One response per verified account limits it.
- **Comment-vote correlation is weak**: voters who comment may not vote.
