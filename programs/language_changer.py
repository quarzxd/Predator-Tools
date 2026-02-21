from pystyle import Colors
import os
import time

try:
    import tls_client
    session = tls_client.Session(client_identifier="chrome_132")
except:
    import requests
    session = requests

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

token = input(f"{' ' * padding}Token {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not token:
    exit()

languages = ['zh-CN', 'ar', 'ja', 'ko', 'ru', 'tr', 'hi', 'th', 'vi', 'pl', 'uk', 'cs', 'el', 'he', 'fa']
index = 0

while True:
    lang = languages[index]
    try:
        resp = session.patch(
            'https://discord.com/api/v9/users/@me/settings',
            headers={'Authorization': token, 'Content-Type': 'application/json'},
            json={'locale': lang}
        )
        if resp.status_code == 200:
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Changed to: {lang}")
        else:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed")
    except:
        print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error")
    index = (index + 1) % len(languages)
    time.sleep(2)
