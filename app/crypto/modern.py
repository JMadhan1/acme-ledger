"""Modern symmetric encryption — AES-256-GCM is quantum-safe and stays."""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt_record(plaintext: bytes, key: bytes) -> bytes:
    """AES-256-GCM authenticated encryption for ledger records at rest."""
    nonce = os.urandom(12)
    return nonce + AESGCM(key).encrypt(nonce, plaintext, None)
