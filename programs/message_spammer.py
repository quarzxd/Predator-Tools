from pystyle import Colors
import os
import time
from threading import Thread

try:
    import tls_client
    def new_session():
        return tls_client.Session(client_identifier="chrome_132")
except:
    import requests
    def new_session():
        return requests

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

channel_id = input(f"{' ' * padding}Channel ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not channel_id:
    exit()

message = input(f"{' ' * padding}Message {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not message:
    exit()

with open('tokens.txt') as f:
    tokens = [line.strip() for line in f if line.strip()]

if not tokens:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No tokens found\n")
    input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
    exit()

def spam(token):
    session = new_session()
    while True:
        try:
            resp = session.post(
                f"https://discord.com/api/v9/channels/{channel_id}/messages",
                headers={"Authorization": token, "Content-Type": "application/json"},
                json={"content": message}
            )
            if resp.status_code == 200:
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Sent: {token[:20]}")
            elif resp.status_code == 429:
                retry = resp.json().get('retry_after', 1)
                print(f"                                          {Colors.blue}[{Colors.reset}!{Colors.blue}]{Colors.reset} Ratelimit: {token[:20]}")
                time.sleep(retry)
            else:
                print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed: {token[:20]}")
        except:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error: {token[:20]}")
        time.sleep(0.5)

for token in tokens:
    Thread(target=spam, args=(token,), daemon=True).start()

while True:
    time.sleep(1)
