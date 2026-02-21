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

webhook_url = input(f"{' ' * padding}Webhook URL {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not webhook_url:
    exit()

message = input(f"{' ' * padding}Message {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not message:
    exit()

while True:
    try:
        resp = session.post(webhook_url, json={"content": message})
        if resp.status_code == 204:
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Message sent")
        elif resp.status_code == 429:
            retry = resp.json().get('retry_after', 1)
            print(f"                                          {Colors.blue}[{Colors.reset}!{Colors.blue}]{Colors.reset} Ratelimit")
            time.sleep(retry)
        else:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed")
    except:
        print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error")
