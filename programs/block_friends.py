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

token = input(f"{' ' * padding}Token {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not token:
    exit()

try:
    resp = session.get('https://discord.com/api/v9/users/@me/relationships', headers={'Authorization': token})
    
    if resp.status_code != 200:
        print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed to get friends\n")
        input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
        exit()
    
    friends = [f for f in resp.json() if f['type'] == 1]
    
    if not friends:
        print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No friends found\n")
        input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
        exit()
    
    def block_friend(friend):
        resp = session.put(f'https://discord.com/api/v9/users/@me/relationships/{friend["id"]}', headers={'Authorization': token, 'Content-Type': 'application/json'}, json={'type': 2})
        if resp.status_code == 204:
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Blocked: {friend['user']['username']}")
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(block_friend, friends)
    
    print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Blocked {len(friends)} friends\n")
except:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error\n")

input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
