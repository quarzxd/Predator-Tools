from pystyle import Colors
import os
from concurrent.futures import ThreadPoolExecutor

try:
    import tls_client
    def new_session():
        return tls_client.Session(client_identifier="chrome_132")
except:
    import requests
    def new_session():
        return requests.Session()

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

with open('tokens.txt') as f:
    tokens = [line.strip() for line in f if line.strip()]

if not tokens:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No tokens found\n")
    input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
    exit()

print(f"\n{' ' * padding}{Colors.blue}[{Colors.reset}1{Colors.blue}]{Colors.reset} Leave all groups")
print(f"{' ' * padding}{Colors.blue}[{Colors.reset}2{Colors.blue}]{Colors.reset} Leave specific group\n")

choice = input(f"{' ' * padding}Choice {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")

if choice == '1':
    def leave_all(token):
        session = new_session()
        try:
            resp = session.get('https://discord.com/api/v9/users/@me/channels', headers={'Authorization': token})
            if resp.status_code != 200:
                print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed: {token[:20]}")
                return
            
            groups = [ch for ch in resp.json() if ch['type'] == 3]
            
            for group in groups:
                session.delete(f'https://discord.com/api/v9/channels/{group["id"]}', headers={'Authorization': token})
            
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Left {len(groups)} groups: {token[:20]}")
        except:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error: {token[:20]}")
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        executor.map(leave_all, tokens)

elif choice == '2':
    group_id = input(f"\n{' ' * padding}Group ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
    if not group_id:
        exit()
    
    def leave_specific(token):
        session = new_session()
        try:
            resp = session.delete(f'https://discord.com/api/v9/channels/{group_id}', headers={'Authorization': token})
            if resp.status_code == 200:
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Left group: {token[:20]}")
            else:
                print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed: {token[:20]}")
        except:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error: {token[:20]}")
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        executor.map(leave_specific, tokens)

input(f"\n                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
