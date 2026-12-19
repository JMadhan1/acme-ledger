"""Signing keys for API access tokens and short-lived session tokens."""
from cryptography.hazmat.primitives.asymmetric import rsa, ec, padding
from cryptography.hazmat.primitives import hashes, serialization


def new_access_token_key():
    """RSA-2048 key used to sign long-lived API access tokens."""
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def new_session_key():
    """ECDSA on the NIST P-256 curve for short-lived session tokens."""
    return ec.generate_private_key(ec.SECP256R1())


def sign_token(private_key, payload: bytes) -> bytes:
    return private_key.sign(
        payload,
        padding.PKCS1v15(),
        hashes.SHA256(),
    )
