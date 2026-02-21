from pystyle import Colors
import requests
import os
import threading
import time

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

tokens = [line.strip() for line in open('tokens.txt') if line.strip()]

channel_id = input(f"{' ' * padding}Channel ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not channel_id:
    exit()

def fake_type(token):
    while True:
        try:
            r = requests.post(f'https://discord.com/api/v9/channels/{channel_id}/typing',
                            headers={'Authorization': token})
            if r.status_code == 204:
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Typing", end='\r')
            time.sleep(9)
        except:
            time.sleep(9)

for token in tokens:
    threading.Thread(target=fake_type, args=(token,)).start()

while True:
    time.sleep(1)
