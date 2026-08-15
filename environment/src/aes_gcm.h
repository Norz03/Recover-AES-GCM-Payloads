#ifndef AES_GCM_H
#define AES_GCM_H

int decrypt_payload(const unsigned char *ciphertext, int ciphertext_len, const unsigned char *key, const unsigned char *iv, unsigned char *plaintext);

#endif