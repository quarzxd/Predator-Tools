from pystyle import Colors
import os
from concurrent.futures import ThreadPoolExecutor

try:
    import tls_client
    session = tls_client.Session(client_identifier="chrome_132")
except:
    import requests
    session = requests

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

guild_id = input(f"{' ' * padding}Guild ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not guild_id:
    exit()

nickname = input(f"{' ' * padding}Nickname {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not nickname:
    exit()

with open('tokens.txt') as f:
    tokens = [line.strip() for line in f if line.strip()]

if not tokens:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No tokens found\n")
    input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
    exit()

def change_nick(token):
    try:
        resp = session.patch(
            f'https://discord.com/api/v9/guilds/{guild_id}/members/@me',
            headers={'Authorization': token, 'Content-Type': 'application/json'},
            json={'nick': nickname}
        )
        if resp.status_code == 200:
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Changed: {token[:20]}")
        else:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed: {token[:20]}")
    except:
        print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error: {token[:20]}")

with ThreadPoolExecutor(max_workers=5) as executor:
    executor.map(change_nick, tokens)

input(f"\n                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
