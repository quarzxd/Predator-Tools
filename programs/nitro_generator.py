from pystyle import Colors
import requests
import random
import string
import os

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

use_webhook = input(f"{' ' * padding}Use webhook? (y/n) {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ").lower()
webhook_url = None

if use_webhook == 'y':
    webhook_url = input(f"{' ' * padding}Webhook URL {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
    if not webhook_url:
        exit()

checked = 0
while True:
    code = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
    checked += 1
    
    try:
        r = requests.get(f'https://discord.com/api/v9/entitlements/gift-codes/{code}', timeout=5)
        if r.status_code == 200:
            print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} VALID: https://discord.gift/{code}")
            if webhook_url:
                try:
                    requests.post(webhook_url, json={'content': f'@everyone Valid Nitro: https://discord.gift/{code}'})
                except:
                    pass
        else:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Invalid | Checked: {checked}", end='\r')
    except:
        print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Invalid | Checked: {checked}", end='\r')
