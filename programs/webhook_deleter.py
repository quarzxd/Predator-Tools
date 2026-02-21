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
    resp = session.delete(webhook_url)
    if resp.status_code == 204:
        print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Webhook deleted\n")
    else:
        print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed to delete\n")
except:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error\n")

input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
