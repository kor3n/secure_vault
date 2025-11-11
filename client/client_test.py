'''main

TBD

:Authors:
    Joshua Boat,
:Version: 0.0.1
:Date: 11/10/2025
'''
import socket
from pathlib import Path

from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding


def main(project_name: str) -> None:
    '''Docstring'''
    # public key of server
    with Path('certs/secure_vault_public.pem').open('rb') as pub_key:
        public_key = serialization.load_pem_public_key(pub_key.read())

    # private key of client
    with Path(f'certs/{project_name}.key').open('rb') as priv_key:
        private_key = serialization.load_pem_private_key(priv_key.read(), password=None)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # msg = f'secvault://bad65d283842068aa20c34a47f1ccd1cdd0da58a817bcc5a9c66c39d30fd3c35/{project_name}'.encode()
        msg = b'close'

        msg_enc = public_key.encrypt(msg, padding=padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        ))

        s.connect(('localhost', 1337))
        s.sendall(msg_enc)
        data = s.recv(1024)
        s.close()

    dec_msg = private_key.decrypt(
        data,
        padding=padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    ).decode()
    print(dec_msg)


if __name__ == '__main__':
    main('key2')
