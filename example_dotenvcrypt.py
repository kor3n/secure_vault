'''Title

<description>

:Authors:
    Joshua Boat,
:Version: 0.0.1
:Date: 11/10/2025
'''
import os

from dotenv import load_dotenv, find_dotenv
from core.dotenv_crypt import decrypt as dec_dotenv


def main() -> None:
    '''Main Function

    This is the main function that calls any other functions to complete its task.
    '''

    ip = os.getenv('IP_ADDR')
    user_name = os.getenv('NETWORK_USER')
    pass_word = os.getenv('NETWORK_PASS')
    api_key = os.getenv('API_KEY')

    print(ip, user_name, pass_word, api_key)


if __name__ == '__main__':
    dec_dotenv('dotenv://bad35/sjkhdgf.env.vault')
    # load_dotenv(find_dotenv())
    main()
