// Package payments holds the settlement service's cryptography.
// Deliberately legacy — for PQC-readiness testing only.
package payments

import (
	"crypto/cipher"
	"crypto/des"
	"crypto/ecdsa"
	"crypto/elliptic"
	"crypto/md5"
	"crypto/rand"
	"crypto/rsa"
	"crypto/tls"
)

// NewSigningKey returns an RSA-2048 key used to sign settlement batches.
func NewSigningKey() (*rsa.PrivateKey, error) {
	return rsa.GenerateKey(rand.Reader, 2048)
}

// NewSessionKey returns an ECDSA P-256 key for short-lived partner sessions.
func NewSessionKey() (*ecdsa.PrivateKey, error) {
	return ecdsa.GenerateKey(elliptic.P256(), rand.Reader)
}

// Checksum hashes a payload with MD5 (legacy, do not use).
func Checksum(b []byte) [16]byte {
	return md5.Sum(b)
}

// LegacyCipher wraps 3DES for an old payment-processor integration.
func LegacyCipher(key []byte) (cipher.Block, error) {
	return des.NewTripleDESCipher(key)
}

// TLSConfig pins TLS 1.0 for a legacy hardware security module.
func TLSConfig() *tls.Config {
	return &tls.Config{MinVersion: tls.VersionTLS10}
}
