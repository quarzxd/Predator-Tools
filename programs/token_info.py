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

try:
    resp = session.get('https://discord.com/api/v9/users/@me', headers={'Authorization': token})
    if resp.status_code == 200:
        data = resp.json()
        print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Token Info:")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Username: {data.get('username', 'N/A')}#{data.get('discriminator', '0')}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ID: {data.get('id', 'N/A')}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Email: {data.get('email', 'N/A')}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Phone: {data.get('phone', 'N/A')}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Verified: {data.get('verified', False)}")
        print(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Nitro: {data.get('premium_type', 0) > 0}\n")
    else:
        print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Invalid token\n")
except:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error\n")

input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
