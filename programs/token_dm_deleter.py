from pystyle import Colors
import os
from threading import Thread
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
    resp = session.get('https://discord.com/api/v9/users/@me/channels', headers={'Authorization': token})
    
    if resp.status_code != 200:
        print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed to get DMs\n")
        input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
        exit()
    
    channels = [ch for ch in resp.json() if ch['type'] == 1]
    
    if not channels:
        print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No DMs found\n")
        input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
        exit()
    
    def close_dm(channel):
        resp = session.delete(f'https://discord.com/api/v9/channels/{channel["id"]}', headers={'Authorization': token})
        if resp.status_code == 200:
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Closed DM: {channel['id']}")
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(close_dm, channels)
    
    print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Closed {len(channels)} DMs\n")
except:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error\n")

input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
