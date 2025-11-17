# Solution for easy_crypto_caesar

This document explains how to solve the `easy_crypto_caesar` cryptography challenge.

## 1. Initial Analysis

The challenge provides a single text file, `message.txt`, containing an encrypted message:

```
Jrypbzr gb gur PGS! Gur synt vf synt{pelcgb_vf_sha_gbb}. Tbbq yhpx!
```

## 2. Identifying the Cipher

The message appears to be a simple substitution cipher. A common and easy-to-check substitution cipher is the Caesar cipher, and specifically ROT13 (a shift of 13 places).

We can test this hypothesis by applying a ROT13 decryption to the message.

## 3. Getting the Flag

Using an online tool or a simple script, we can decrypt the message using ROT13:

```python
import codecs

encrypted_message = "Jrypbzr gb gur PGS! Gur synt vf synt{pelcgb_vf_sha_gbb}. Tbbq yhpx!"
decrypted_message = codecs.decode(encrypted_message, 'rot_13')
print(decrypted_message)
```

This will output the decrypted message containing the flag:

```
Welcome to the CTF! The flag is flag{crypto_is_fun_too}. Good luck!
```

The flag is `flag{crypto_is_fun_too}`.
