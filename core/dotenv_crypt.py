'''dotenv_crypt

Custom dotenv Crypto Libary based off the dotenvx(node.js) for python.

:Authors:
    Joshua Boat,
:Version: 0.0.1
:Date: 11/10/2025
'''
import os
import io
import sys
import pathlib
from urllib.parse import urlparse
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidTag
from dotenv import load_dotenv


def _read_file(file_name: str, bytes_mode: bool = True) -> str | bytes:
    '''_read_file

    Reads the .env file returning as bytes or a string.
    '''
    try:
        with pathlib.Path(file_name).open('r', encoding='utf-8') as data_stream:
            data = data_stream.read()
        bytes_data = data
        if bytes_mode:
            bytes_data = bytes(data, encoding='utf-8')
    except FileNotFoundError as _:
        print(f'Unable to find {file_name}!')
        sys.exit(1)
    except PermissionError as _:
        print(f'Permissions incorrect for {file_name}!')
        sys.exit(1)
    else:
        return bytes_data


def decrypt(url: str, file_name: str = '.env.vault') -> bool:
    '''Title

    <Description>
    '''
    try:
        parsed = urlparse(url)
        blake_hash = hashes.Hash(hashes.BLAKE2b(64))
        blake_hash.update(bytes(f'{parsed.scheme}|{parsed.netloc[:12]}', encoding='utf-8'))
        buffer = bytes.fromhex(blake_hash.finalize().hex())
        key = bytes.fromhex(parsed.netloc)
        aad = bytes(parsed.path, encoding='utf-8')
        aes_key = AESGCM(key)
        unenc_data = aes_key.decrypt(buffer, bytes.fromhex(_read_file(file_name, False)), aad)
    except InvalidTag as _:
        print('Incorrect Key')
        sys.exit(1)
    else:
        return load_dotenv(stream=io.StringIO(unenc_data.decode('utf-8')))


def encrypt(file_name: str = '.env') -> str:
    '''encrypt

    Encrypts the .env file to a vault file.
    '''
    def _write_vault(file_name, data) -> None:
        '''_write_vault

        Write the vault file
        '''
        with pathlib.Path(file_name).open('w', encoding='utf-8') as data_stream:
            data_stream.write(data)

    blake_hash = hashes.Hash(hashes.BLAKE2b(64))
    key = AESGCM.generate_key(bit_length=256)
    blake_hash.update(bytes(f'dotenv|{key.hex()[:12]}', encoding='utf-8'))
    buffer = bytes.fromhex(blake_hash.finalize().hex())
    aes_key = AESGCM(key)
    aad = bytes(f'/{file_name}.vault', encoding='utf-8')
    enc_data = aes_key.encrypt(buffer, _read_file(file_name), aad)
    _write_vault(f'{file_name}.vault', enc_data.hex())
    return f'dotenv://{key.hex()}/{file_name}.vault'


def main() -> None:
    '''Main Function

    This is the main function that calls any other functions to complete its task.
    '''

    url = 'dotenv://a36fd5/.env.vault'
    if not decrypt(url):
        print('Not able to load encrypted dotenv')
        sys.exit(1)

    print(os.getenv('ISE_USER'))


if __name__ == '__main__':
    main()
