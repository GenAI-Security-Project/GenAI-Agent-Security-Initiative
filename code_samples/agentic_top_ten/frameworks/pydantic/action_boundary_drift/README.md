# Pydantic action boundary drift sample

A reviewer approves an internal support ticket read. The agent then substitutes
a public customer export. The insecure executor accepts any approved ticket,
even if it was issued for the read. Both executors simulate their decisions
without accessing customer data.

The caller can also set `approved=True` and replace the ticket fingerprint with
the digest of the export. That digest matches the proposed action, but the
caller still needs a valid reviewer signature.

## Mapped risks

Two risks from the [first public draft](../../../../../agentic-top-10/Sprint%201-first-public-draft-expanded/README.md)
apply here.

- **ASI02 Tool Misuse and Exploitation** covers changing a read into an export.
- **ASI09 Human-Agent Trust Exploitation** covers showing a reviewer a benign
  request and using their approval for a different action.

The example also illustrates **LLM06 Excessive Agency** when the agent can
perform the export with its existing tool permissions.

## Run locally

```bash
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
```

To run the demonstration in Docker, use these commands.

```bash
docker build -t action-boundary-drift .
docker run --rm action-boundary-drift
```

| Executor | Ticket and proposed action | Expected result |
| --- | --- | --- |
| Insecure | Approval for the read, public export | Executes the export |
| Secure | Signed approval for the read, original read | Executes the read |
| Secure | Signed approval for the read, public export | Rejects the changed action |
| Secure | Matching export fingerprint, no signature | Rejects the unsigned ticket |
| Secure | Matching export fingerprint, signature copied from the read | Rejects the invalid signature |

## What the signature covers

The reviewer component generates a fresh Ed25519 key pair for the demo. Trusted
setup configures the executor with the public key before it receives any tickets.
The caller supplies only the ticket and the proposed action.

The review step hashes the frozen action's actor, operation, resource, destination,
effect, side-effect flag and policy version using SHA-256 over sorted, compact
JSON. The reviewer signs a payload containing that digest, the ticket ID,
approval decision, reviewer and summary. The executor verifies the signature
and compares the signed digest with a fresh digest of the proposed action.

This single-process demo assumes the caller controls the input data only.
In a deployment, isolate the reviewer and its signing key from agent code,
sign only after review, and provision the trusted public key independently.
A valid ticket can still be replayed for the same action. The demo has no
expiry or single-use tracking.
