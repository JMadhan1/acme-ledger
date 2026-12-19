"""Post-quantum migration — already on NIST FIPS 203 / 204 standards."""
from pqc.kem import ml_kem_768
from pqc.sign import ml_dsa_65


def pq_key_exchange():
    """ML-KEM-768 (FIPS 203) key encapsulation for new session establishment."""
    public_key, secret_key = ml_kem_768.keypair()
    return public_key, secret_key


def pq_signing_key():
    """ML-DSA-65 (FIPS 204) signatures for the next-gen token format."""
    public_key, secret_key = ml_dsa_65.keypair()
    return public_key, secret_key
