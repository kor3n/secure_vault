'''TBD

TBD

:Authors:
    Joshua Boat,
:Version: 0.0.1
:Date: 11/10/2025
'''
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization


def main():
    '''Docstring'''

    priv_key_gen = rsa.generate_private_key(public_exponent=65537, key_size=4096)
    priv_key = priv_key_gen.private_bytes(encoding=serialization.Encoding.PEM, format=serialization.PrivateFormat.TraditionalOpenSSL, encryption_algorithm=serialization.NoEncryption())
    pub_key = priv_key_gen.public_key().public_bytes(encoding=serialization.Encoding.PEM, format=serialization.PublicFormat.SubjectPublicKeyInfo)

    with Path('certs/key2.pem').open('w', encoding='utf-8') as file:
        file.write(priv_key.decode())
    with Path('certs/pub2.pem').open('w', encoding='utf-8') as file:
        file.write(pub_key.decode())
    return True


if __name__ == '__main__':
    main()
