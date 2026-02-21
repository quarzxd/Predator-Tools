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

message_id = input(f"{' ' * padding}Message ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not message_id:
    exit()

message = input(f"{' ' * padding}Message {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not message:
    exit()

def spam_reply(token):
    while True:
        try:
            r = requests.post(f'https://discord.com/api/v9/channels/{channel_id}/messages',
                            headers={'Authorization': token},
                            json={'content': message, 'message_reference': {'message_id': message_id}})
            if r.status_code == 200:
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Reply sent")
            elif r.status_code == 429:
                retry = r.json().get('retry_after', 1)
                time.sleep(retry)
            else:
                print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed")
        except:
            pass
        time.sleep(0.5)

for token in tokens:
    threading.Thread(target=spam_reply, args=(token,)).start()

while True:
    time.sleep(1)
