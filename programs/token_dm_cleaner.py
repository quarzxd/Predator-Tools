from pystyle import Colors
import os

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

channel_id = input(f"{' ' * padding}Channel ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not channel_id:
    exit()

try:
    me = session.get('https://discord.com/api/v9/users/@me', headers={'Authorization': token}).json()
    user_id = me['id']
    
    deleted = 0
    while True:
        resp = session.get(
            f'https://discord.com/api/v9/channels/{channel_id}/messages?limit=100',
            headers={'Authorization': token}
        )
        
        if resp.status_code != 200:
            break
        
        messages = [msg for msg in resp.json() if msg['author']['id'] == user_id]
        
        if not messages:
            break
        
        for msg in messages:
            del_resp = session.delete(
                f'https://discord.com/api/v9/channels/{channel_id}/messages/{msg["id"]}',
                headers={'Authorization': token}
            )
            if del_resp.status_code == 204:
                deleted += 1
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Deleted: {deleted}")
    
    print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Total deleted: {deleted}\n")
except:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error\n")

input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
