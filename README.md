# acme-ledger

A small sample backend for a fictional payments ledger (**ACME Ledger**), built as a
**deliberately quantum-vulnerable** codebase for testing post-quantum readiness tools
such as [ECDAT](https://ecdat.jmadhan.me).

> ⚠️ This repository ships intentionally weak and outdated cryptography on purpose.
> It is a test fixture — do **not** use any of this code in production.

## What's in here (the threats)

| Area | File | Crypto used | Why it's a risk |
|---|---|---|---|
| Auth tokens | `app/auth/tokens.py` | RSA-2048, ECDSA P-256 | Quantum-breakable signatures on long-lived tokens |
| Passwords | `app/auth/passwords.py` | MD5, SHA-1 | Classically broken hashes |
| Key material | `app/crypto/keys.py` | RSA-1024, DSA, Diffie-Hellman | Weak / quantum-vulnerable key exchange & signing |
| Legacy ciphers | `app/crypto/legacy_cipher.py` | 3DES, RC4 | Broken symmetric ciphers |
| Transport | `app/tls/server.py` | TLS 1.0 / 1.1 | Deprecated protocol versions |
| Certificate | `certs/server.crt` | Self-signed RSA-2048 | Quantum-vulnerable certificate key |
| Dependencies | `requirements.txt` | pycrypto, pyOpenSSL, rsa | Unmaintained crypto libraries |

## Already migrated (should show green)

| File | Crypto | Status |
|---|---|---|
| `app/crypto/modern.py` | AES-256-GCM | Quantum-safe symmetric |
| `app/crypto/pqc.py` | ML-KEM-768, ML-DSA-65 | NIST FIPS 203 / 204 — post-quantum safe |

## Scan it

Paste this repo's URL into https://ecdat.jmadhan.me and scan it live, or:

```
https://ecdat.jmadhan.me/app?repo=https://github.com/<your-username>/acme-ledger
```
