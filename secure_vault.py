'''main

docstring

:Authors:
    Joshua Boat,
:Version: 0.0.1
:Date: 11/10/2025
'''

import sys
import socket
import getpass
from pathlib import Path

from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding


def out_encrypt(file_name: str, return_message: str) -> bytes:
    '''Docstring'''
    try:
        with Path(file_name).open('rb') as pub_key:
            public_key = serialization.load_pem_public_key(pub_key.read())
    except:
        ...
    try:
        encrypted_message = public_key.encrypt(return_message.encode(), padding=padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        ))
    except:
        ...
    else:
        return encrypted_message


def in_decrypt(message: str) -> str:
    '''Docstring'''
    try:
        with Path('system/secure_vault_private.key').open('rb') as priv_key:
            private_key = serialization.load_pem_private_key(priv_key.read(), password=None)
    except:
        ...
    try:
        decrypted_message: str = private_key.decrypt(message, padding=padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )).decode()
    except:
        ...
    else:
        return decrypted_message


def server_start():
    '''Docstring'''
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('localhost', 1337))
            s.listen()
            close = False
            while True:
                connection, _ = s.accept()
                with connection:
                    stream = connection.recv(1024)
                    decypted_message = in_decrypt(stream)
                    if decypted_message == 'close':
                        close = True
                    msg_enc = out_encrypt('public_certs/key2.pem', 'hello')
                    print(decypted_message)
                    connection.sendall(msg_enc)

                if close == True:
                    break

    except KeyboardInterrupt as _:
        sys.exit()
    return True


def boot_server():
    '''Docstring'''
    # vault_password = getpass.getpass()
    # decrypt private keys
    # decrypt vault

    return True


def main() -> None:
    '''Docstring'''
    boot_server()
    server_start()


if __name__ == '__main__':
    main()
