package com.acme.ledger.api;

import java.security.KeyPairGenerator;
import java.security.MessageDigest;
import javax.crypto.Cipher;
import javax.net.ssl.SSLContext;

/** Legacy cryptography for the ACME Ledger admin API. Deliberately weak. */
public class LegacyCrypto {

    /** RSA-2048 key pair used to sign admin API tokens. */
    public KeyPairGenerator rsaKeyGen() throws Exception {
        KeyPairGenerator kpg = KeyPairGenerator.getInstance("RSA");
        kpg.initialize(2048);
        return kpg;
    }

    /** MD5 digest inherited from the 2015 codebase. */
    public MessageDigest legacyDigest() throws Exception {
        return MessageDigest.getInstance("MD5");
    }

    /** 3DES cipher kept for an old settlement partner. */
    public Cipher legacyCipher() throws Exception {
        return Cipher.getInstance("DESede/CBC/PKCS5Padding");
    }

    /** TLS 1.0 context for a legacy device. */
    public SSLContext legacyTls() throws Exception {
        return SSLContext.getInstance("TLSv1");
    }
}
