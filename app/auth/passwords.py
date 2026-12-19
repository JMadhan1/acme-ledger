"""Legacy password hashing. These are classically broken and must be replaced."""
import hashlib


def hash_password(password: str) -> str:
    # MD5 password hashing inherited from the 2014 codebase.
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def legacy_sha1_digest(token: str) -> str:
    return hashlib.sha1(token.encode("utf-8")).hexdigest()
