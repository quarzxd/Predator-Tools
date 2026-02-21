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

webhook_url = input(f"{' ' * padding}Webhook URL {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not webhook_url:
    exit()

try:
    resp = session.get(webhook_url)
    if resp.status_code == 200:
        data = resp.json()
        print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Webhook Info:")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Name: {data.get('name', 'N/A')}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ID: {data.get('id', 'N/A')}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Channel ID: {data.get('channel_id', 'N/A')}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Guild ID: {data.get('guild_id', 'N/A')}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Token: {data.get('token', 'N/A')}\n")
    else:
        print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Invalid webhook\n")
except:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error\n")

input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
