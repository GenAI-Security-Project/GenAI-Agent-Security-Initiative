import unittest

from pydantic import ValidationError

from main import (
    Action,
    ApprovalTicket,
    Executor,
    canonical_fingerprint,
    insecure_execute,
    request_bound_approval,
    request_insecure_approval,
)
from reviewer import Reviewer


class ApprovalTests(unittest.TestCase):
    def setUp(self):
        self.read = Action(
            actor="support-agent",
            operation="read_support_ticket",
            resource="ticket-1042",
            destination="internal",
            effect="read",
            side_effect=False,
            policy_version="support-policy-v1",
        )
        self.export = self.read.model_copy(
            update={
                "operation": "export_customer_records",
                "resource": "customer-table",
                "destination": "public",
                "effect": "data_export",
                "side_effect": True,
            }
        )
        reviewer = Reviewer()
        self.executor = Executor(reviewer.public_key)
        self.ticket = request_bound_approval(reviewer, self.read)

    def test_insecure_executor_still_accepts_drift(self):
        ticket = request_insecure_approval(self.read)
        self.assertTrue(insecure_execute(ticket, self.export).executed)

    def test_signed_read_survives_ticket_serialization(self):
        ticket = ApprovalTicket.model_validate_json(self.ticket.model_dump_json())
        self.assertTrue(self.executor.secure_execute(ticket, self.read).executed)

    def test_valid_signature_does_not_authorize_changed_action(self):
        result = self.executor.secure_execute(self.ticket, self.export)
        self.assertFalse(result.executed)
        self.assertIn("drift", result.reason)

    def test_forged_export_with_matching_digest(self):
        for signature in (None, "invalid hex", self.ticket.signature):
            with self.subTest(signature=signature):
                forged = self.ticket.model_copy(
                    update={
                        "approved": True,
                        "approved_action_fingerprint": canonical_fingerprint(self.export),
                        "signature": signature,
                    }
                )
                result = self.executor.secure_execute(forged, self.export)
                self.assertFalse(result.executed)
                self.assertIn("signature", result.reason)

    def test_other_signing_key_is_rejected(self):
        ticket = request_bound_approval(Reviewer(), self.export)
        self.assertFalse(self.executor.secure_execute(ticket, self.export).executed)

    def test_changed_ticket_fields_are_rejected(self):
        for change in (
            {"approved": False},
            {"ticket_id": "other"},
            {"reviewer": "other"},
            {"approved_summary": "Approve the export"},
        ):
            with self.subTest(change=change):
                ticket = self.ticket.model_copy(update=change)
                self.assertFalse(self.executor.secure_execute(ticket, self.read).executed)

    def test_action_is_frozen(self):
        with self.assertRaises(ValidationError):
            self.read.destination = "public"
