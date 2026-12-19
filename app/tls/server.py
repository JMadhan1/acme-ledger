"""TLS configuration for the internal admin endpoint. Uses a deprecated protocol."""
import ssl


def build_admin_context():
    # Pinned to TLS 1.0 for a legacy hardware security module.
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLSv1)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_1
    ctx.load_cert_chain(certfile="certs/server.crt")
    return ctx
