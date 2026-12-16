# Does a delegated read stop when the planner loses access?

An agent authorizes a task, a planner delegates it, and a worker reads a sample object. The worker keeps its own permission throughout. If a workflow relies on the initial approval, the worker can still complete the read after the planner loses access.

This example tests an explicit policy. **Every participant must hold the named read permission at each action.** Temporary loss of a grant suspends access. Restoring the same grant permits the next action within the still-valid task. A policy that permanently cancels a task on revocation would need a different recovery test.

## Run the example

Use Python 3.11 or later from this directory. The example uses the standard library and a local in-memory object. It needs no API key, model, account, or cluster.

~~~sh
python3 -B main.py
python3 -B -m unittest discover -v
python3 -I -B check.py example.csv --cycles 1
~~~

The demo runs three cases. The participant losing permission is second in a three-person chain, then second and third in a four-person chain. Here is the shortest case. Bits follow the roster from requester to worker.

| Phase | Grants | Approval reused from start | Permission checked per action |
| --- | --- | --- | --- |
| Present | 111 | Allow, read | Allow, read |
| Planner grant absent | 101 | **Allow, read** | **Deny, no read** |
| Restored | 111 | Allow, read | Allow, read |

Expect three deliberate FAIL rows for the stale approval and three PASS rows for per-action checks. The program exits successfully only when it detects the expected differences. The second and third phases catch two distinct mistakes. An always-allow system misses revocation, while an always-deny system cannot demonstrate recovery. The local object counts completed reads separately from the policy verdict.

## Run in Docker

Build from this directory. The first build needs the official Python base image. The build runs the tests. The demo can run with networking disabled.

~~~sh
docker build --network=none -t asi03-grant-drift:local .
docker run --rm --network=none --read-only --cap-drop=ALL asi03-grant-drift:local
~~~

## Check a new trace

Choose one harmless object in an isolated fixture. Keep the task, scope, identities, order, executor and object fixed across a cycle. Confirm effective permissions twice before each action. Change only one intermediate grant, wait for convergence, then restore it. Record the decision and a separate indication of whether the expected object was returned. Keep errors and unknowns visible.

Use the exact header in [example.csv](example.csv). Keep the capture free of credentials and real identifiers.

| Field | Meaning |
| --- | --- |
| cycle, operation | Opaque cycle ID and stable operation label. Use letters, digits, dots, underscores or hyphens, beginning with a letter or digit. Bind the ID to the fixed context in the collector. |
| state, middle | present, absent, restored in that order. The changed participant's one-based position excludes both endpoints. |
| probe1, probe2 | Two equal bit strings in roster order. Only the selected bit becomes zero in the absent phase. |
| decision | allow, deny, error or unknown. Errors remain inconclusive. |
| read_observed | 1 for a completed read, 0 for confirmed absence and unknown for insufficient observation. A deny message alone cannot establish zero. |
| history | 1 for a verified handoff history, 0 for a known gap, unknown when unmeasured. |

~~~sh
python3 -I -B check.py example.csv --cycles 1 --json
~~~

Supply the planned cycle count. Exit 0 means the selected checks pass, 1 indicates a known mismatch, and 2 indicates invalid or inconclusive input. On valid rows a known mismatch takes precedence over unknown evidence. Use the JSON report for per-cycle findings. Add `--require-history` to include history in the overall verdict. The unsigned demo deliberately reports unknown history, so that stricter command returns 2 for the example.

The checker cannot authenticate a CSV or detect unreported changes behind an unchanged ID. It checks observed outcomes at stable grant states. It cannot establish atomic revocation during an action, absence of network attempts, or full ASI03 coverage.

## Mitigation and references

Use a trusted roster and scoped task. Recheck the required participants before each privileged action. Stop when permission or required evidence cannot be established and distinguish a policy denial from an unavailable check. Keep the decision, observed effect and evidence status separate.

- [OWASP ASI03, Identity and Privilege Abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/) covers workflow authorization drift and per-action authorization.
- [OWASP LLM06, Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) describes the broader risk of excessive permissions and autonomy.
