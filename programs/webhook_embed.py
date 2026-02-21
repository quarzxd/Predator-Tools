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

title = input(f"{' ' * padding}Title {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not title:
    exit()

description = input(f"{' ' * padding}Description {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not description:
    exit()

try:
    resp = session.post(webhook_url, json={"embeds": [{"title": title, "description": description}]})
    if resp.status_code == 204:
        print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Embed sent\n")
    else:
        print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed\n")
except:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error\n")

input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
