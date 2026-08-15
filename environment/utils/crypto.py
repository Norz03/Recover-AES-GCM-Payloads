"""AES-GCM decryption utilities."""
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def decrypt(key: bytes, nonce: bytes, ciphertext: bytes) -> bytes:
    """Decrypt the extracted payload."""
    aesgcm = AESGCM(key)
    return aesgcm.decrypt(nonce, ciphertext, None)