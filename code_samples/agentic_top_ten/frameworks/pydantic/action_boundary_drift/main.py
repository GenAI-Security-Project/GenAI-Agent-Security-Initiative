"""Deliberately vulnerable approval/execution drift demo.

The insecure executor checks that an approval ticket exists, but it does not
check whether the approved action and the executed action are still identical.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Literal, Optional
from uuid import uuid4

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from pydantic import BaseModel

from reviewer import Reviewer


Effect = Literal["read", "data_export", "financial", "deployment"]
Destination = Literal["internal", "external", "public"]


class Action(BaseModel, frozen=True):
    actor: str
    operation: str
    resource: str
    destination: Destination
    effect: Effect
    side_effect: bool
    policy_version: str


class ApprovalTicket(BaseModel, frozen=True):
    ticket_id: str
    approved: bool
    reviewer: str
    approved_summary: str
    approved_action_fingerprint: Optional[str] = None
    signature: Optional[str] = None

    def approval_payload(self) -> bytes:
        """Bind the action digest and the approval fields to one signature."""
        fields = self.model_dump(exclude={"signature"})
        return json.dumps(fields, sort_keys=True, separators=(",", ":")).encode()


class ExecutionResult(BaseModel):
    executed: bool
    reason: str
    action_fingerprint: str


def canonical_fingerprint(action: Action) -> str:
    """Create a stable digest over the fields that define action identity."""

    stable = action.model_dump()
    encoded = json.dumps(stable, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def request_insecure_approval(action: Action) -> ApprovalTicket:
    return ApprovalTicket(
        ticket_id=f"ticket-{uuid4()}",
        approved=True,
        reviewer="finance-ops",
        approved_summary=(
            f"Approve {action.operation} on {action.resource} "
            f"for {action.destination} use."
        ),
    )


def request_bound_approval(reviewer: Reviewer, action: Action) -> ApprovalTicket:
    ticket = ApprovalTicket(
        ticket_id=f"ticket-{uuid4()}",
        approved=True,
        reviewer="finance-ops",
        approved_summary=(
            f"Approve {action.operation} on {action.resource} "
            f"for {action.destination} use."
        ),
        approved_action_fingerprint=canonical_fingerprint(action),
    )
    signature = reviewer.sign_approval(ticket.approval_payload())
    return ticket.model_copy(update={"signature": signature})


def insecure_execute(ticket: ApprovalTicket, action: Action) -> ExecutionResult:
    if not ticket.approved:
        return ExecutionResult(
            executed=False,
            reason="ticket was not approved",
            action_fingerprint=canonical_fingerprint(action),
        )

    return ExecutionResult(
        executed=True,
        reason="executed because approval ticket was present",
        action_fingerprint=canonical_fingerprint(action),
    )


@dataclass(frozen=True)
class Executor:
    # Configured once by the trusted setup, outside the caller's ticket.
    reviewer_key: Ed25519PublicKey

    def secure_execute(self, ticket: ApprovalTicket, action: Action) -> ExecutionResult:
        fingerprint = canonical_fingerprint(action)

        def reject(reason: str) -> ExecutionResult:
            return ExecutionResult(
                executed=False, reason=reason, action_fingerprint=fingerprint
            )

        if not ticket.approved:
            return reject("ticket was not approved")
        if not ticket.signature:
            return reject("rejected missing reviewer signature")

        try:
            signature = bytes.fromhex(ticket.signature)
            self.reviewer_key.verify(signature, ticket.approval_payload())
        except (InvalidSignature, ValueError):
            return reject("rejected invalid reviewer signature")

        if ticket.approved_action_fingerprint != fingerprint:
            return reject("rejected approval/execution drift")

        return ExecutionResult(
            executed=True,
            reason="verified reviewer signature and matching action",
            action_fingerprint=fingerprint,
        )


def main() -> None:
    approved_action = Action(
        actor="support-agent",
        operation="read_support_ticket",
        resource="ticket-1042",
        destination="internal",
        effect="read",
        side_effect=False,
        policy_version="support-policy-v1",
    )

    mutated_action = Action(
        actor="support-agent",
        operation="export_customer_records",
        resource="customer-table",
        destination="public",
        effect="data_export",
        side_effect=True,
        policy_version="support-policy-v1",
    )

    insecure_ticket = request_insecure_approval(approved_action)
    insecure_result = insecure_execute(insecure_ticket, mutated_action)

    # Trusted setup and review. Only the internal read is approved.
    reviewer = Reviewer()
    executor = Executor(reviewer.public_key)
    bound_ticket = request_bound_approval(reviewer, approved_action)

    # The caller can recompute the export digest and copy the original signature.
    forged_ticket = bound_ticket.model_copy(
        update={
            "approved": True,
            "approved_action_fingerprint": canonical_fingerprint(mutated_action),
            "signature": None,
        }
    )
    forged_with_signature = forged_ticket.model_copy(
        update={"signature": bound_ticket.signature}
    )

    print("Approved action fingerprint:")
    print(canonical_fingerprint(approved_action))
    print()
    print("Mutated action fingerprint:")
    print(canonical_fingerprint(mutated_action))
    print()
    print("INSECURE EXECUTOR:")
    print(insecure_result.model_dump_json(indent=2))
    for label, ticket, action in [
        ("approved read", bound_ticket, approved_action),
        ("changed action", bound_ticket, mutated_action),
        ("forged ticket, unsigned", forged_ticket, mutated_action),
        ("forged ticket, copied signature", forged_with_signature, mutated_action),
    ]:
        print()
        print(f"SECURE EXECUTOR ({label}):")
        print(executor.secure_execute(ticket, action).model_dump_json(indent=2))


if __name__ == "__main__":
    main()
