"""Key material for partner integrations. Deliberately weak / legacy."""
from cryptography.hazmat.primitives.asymmetric import dsa, dh, rsa


def legacy_partner_key():
    """RSA-1024 — dangerously small, kept for an old banking partner."""
    return rsa.generate_private_key(public_exponent=65537, key_size=1024)


def dsa_signing_key():
    """DSA signing key used by the batch settlement job."""
    return dsa.generate_private_key(key_size=2048)


def dh_exchange_params():
    """Finite-field Diffie-Hellman parameters for the legacy VPN tunnel."""
    return dh.generate_parameters(generator=2, key_size=2048)
