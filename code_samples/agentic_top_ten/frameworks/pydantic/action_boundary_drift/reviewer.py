"""Reviewer-side signing component for the local demonstration."""

from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)


class Reviewer:
    def __init__(self) -> None:
        self._key = Ed25519PrivateKey.generate()

    @property
    def public_key(self) -> Ed25519PublicKey:
        return self._key.public_key()

    def sign_approval(self, reviewed_payload: bytes) -> str:
        """Called only by the trusted review step after approval."""
        return self._key.sign(reviewed_payload).hex()
