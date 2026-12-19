"""Post-quantum migration — already on NIST FIPS 203 / 204 standards.

Kyber768 is the ML-KEM-768 parameter set (FIPS 203); Dilithium3 is ML-DSA-65
(FIPS 204). A good scanner should recognise these as post-quantum SAFE.
"""
from kyber_py.kyber import Kyber768
from dilithium_py.dilithium import Dilithium3


def pq_key_exchange():
    """ML-KEM-768 (Kyber768) key encapsulation for new session establishment."""
    public_key, secret_key = Kyber768.keygen()
    return public_key, secret_key


def pq_signing_key():
    """ML-DSA-65 (Dilithium3) signatures for the next-gen token format."""
    public_key, secret_key = Dilithium3.keygen()
    return public_key, secret_key
