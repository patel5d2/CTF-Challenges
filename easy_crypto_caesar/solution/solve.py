import codecs

with open('/Users/dharminpatel/CTF/easy_crypto_caesar/challenge/message.txt', 'r') as f:
    encrypted_message = f.read()

decrypted_message = codecs.decode(encrypted_message, 'rot_13')

print(decrypted_message)
