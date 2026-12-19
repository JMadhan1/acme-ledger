"""Legacy symmetric ciphers kept for backward compatibility. Broken — replace."""
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def triple_des_cipher(key: bytes, iv: bytes):
    """3DES in CBC mode, still used by an old payment-processor integration."""
    return Cipher(algorithms.TripleDES(key), modes.CBC(iv))


def rc4_stream(key: bytes):
    """RC4 stream cipher — used by a deprecated reporting export."""
    return Cipher(algorithms.ARC4(key), mode=None)
