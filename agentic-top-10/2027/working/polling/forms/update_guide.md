# Form Update Guide

Use case: a change to the ballot (an entry title, a candidate, a help sentence) before or after the form goes out.

## How the form is built

`create_form.gs` builds a **new** form every time it runs. It never opens or edits an existing form, so there is no in-place rebuild. The form structure is the `BALLOT` constant inside the script, the same data as `ballot.json`. Both files are written by the ballot package build; neither is edited by hand.

## Before launch: rebuild

1. Make the change at its source (the entry, the candidate draft, or the ballot configuration).
2. Rebuild the package. `create_form.gs`, `ballot.json` and `blueprint.md` are rewritten together.
3. Paste the new `create_form.gs` into a new Apps Script project and run `createBallotForm()`.
4. Trash the old form so only one live URL exists.
5. Rebuild the package with the new Published URL, so the issue templates and `issues.json` carry it.

The ballot URL changes on every rebuild. Do not share a URL until the final build.

## After launch: a new form

Once responses are in, do not rebuild. A rebuilt form changes question IDs, and responses split across two forms cannot be merged cleanly.

A wording change after launch means a new form and a follow-up pull request. Announce the new URL on every feedback issue and close the old form.

## Verification after a build

1. Open the Published URL in a private window, signed in to an account outside the working group. Page through every section.
2. Check the `SETTINGS:` line in the execution log, then confirm Settings > Responses > Collect email addresses is set to Verified.
3. Export the form structure and compare it with `ballot.json` before anything is pushed.

## What a rebuild changes and what it keeps

| Asset | After a rebuild | Notes |
| --- | --- | --- |
| Form URL (Published, Edit) | New | The issue templates and `issues.json` must be rebuilt with it |
| Form title and description | From `ballot.json` | |
| Questions and pages | From `ballot.json` | Question IDs are new |
| Submitted responses | Stay with the old form | Delete the old form only before launch |
| Feedback issues | Unchanged | Bodies carry the URL they were created with |
