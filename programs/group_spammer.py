from pystyle import Colors
import os
import time

try:
    import tls_client
    session = tls_client.Session(client_identifier="chrome_132")
except:
    import requests
    session = requests.Session()

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

token = input(f"{' ' * padding}Token {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not token:
    exit()

user_id = input(f"{' ' * padding}User ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not user_id:
    exit()

group_name = input(f"{' ' * padding}Group Name {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not group_name:
    exit()

amount = input(f"{' ' * padding}Amount {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not amount or not amount.isdigit():
    exit()
amount = int(amount)

headers = {'Authorization': token, 'Content-Type': 'application/json'}

for i in range(amount):
    try:
        r = session.post('https://discord.com/api/v9/users/@me/channels', headers=headers, json={'recipients': []})
        jsr = r.json()
        
        if r.status_code != 200:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error: {jsr}")
            continue
        
        group_id = jsr['id']
        time.sleep(0.5)
        
        r1 = session.patch(f'https://discord.com/api/v9/channels/{group_id}', headers=headers, json={'name': group_name})
        
        if r1.status_code == 200:
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Group created")
        
        r2 = session.put(f'https://discord.com/api/v9/channels/{group_id}/recipients/{user_id}', headers={'Authorization': token})
        
        if r2.status_code == 204:
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Group Members: {user_id}")
        else:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed to add user: {r2.status_code}")
    except Exception as e:
        print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error: {e}")
        if 'retry_after' in jsr:
            time.sleep(jsr['retry_after'])

input(f"\n                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
