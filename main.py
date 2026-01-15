from pystyle import Colorate, Colors, Center
import os
import requests
from concurrent.futures import ThreadPoolExecutor

os.system('cls')

for file in ['tokens.txt', 'proxies.txt']:
    if not os.path.exists(file):
        open(file, 'w').close()


ascii_text = r"""
    ____                __      __            
   / __ \________  ____/ /___ _/ /_____  _____
  / /_/ / ___/ _ \/ __  / __ `/ __/ __ \/ ___/
 / ____/ /  /  __/ /_/ / /_/ / /_/ /_/ / /    
/_/   /_/   \___/\__,_/\__,_/\__/\____/_/     
                                                                   
"""
print(Colorate.Horizontal(Colors.blue_to_white, Center.XCenter(ascii_text)))

def check_token(token):
    try:
        r = requests.get('https://discord.com/api/v9/users/@me', headers={'Authorization': token}, timeout=3)
        return token if r.status_code == 200 else None
    except:
        return None

def check_proxy(proxy):
    try:
        r = requests.get('https://discord.com/api/v9', proxies={'http': proxy, 'https': proxy}, timeout=2)
        return proxy if r.status_code == 200 else None
    except:
        return None

try:
    tokens = [line.strip() for line in open('tokens.txt') if line.strip()]
    with ThreadPoolExecutor(max_workers=50) as executor:
        valid = [t for t in executor.map(check_token, tokens) if t]
    open('tokens.txt', 'w').write('\n'.join(valid))
    token_info = f"{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Tokens: {len(valid)}"
except:
    token_info = f"{Colors.blue}[{Colors.reset}!{Colors.blue}]{Colors.reset} tokens.txt not found"

try:
    proxies = [line.strip() for line in open('proxies.txt') if line.strip()]
    with ThreadPoolExecutor(max_workers=75) as executor:
        valid_proxies = [p for p in executor.map(check_proxy, proxies) if p]
    open('proxies.txt', 'w').write('\n'.join(valid_proxies))
    proxy_info = f"{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Proxies: {len(valid_proxies)}"
except:
    proxy_info = f"{Colors.blue}[{Colors.reset}!{Colors.blue}]{Colors.reset} proxies.txt not found"

print(f"\n                                          {token_info} | {proxy_info}")

programs = {
    '1': 'server_joiner.py',
    '2': 'server_leaver.py',
    '3': 'server_raider.py',
    '4': 'server_info.py',
    '5': 'server_nuker.py',
    '6': 'server_cloner.py',
    '7': 'message_spammer.py',
    '8': 'webhook_spammer.py',
    '9': 'webhook_deleter.py',
    '10': 'webhook_info.py',
    '11': 'webhook_embed.py',
    '12': 'token_info.py',
    '13': 'token_onliner.py',
    '14': 'token_mass_dm.py',
    '15': 'token_dm_deleter.py',
    '16': 'token_dm_cleaner.py',
    '17': 'delete_friends.py',
    '18': 'block_friends.py',
    '19': 'language_changer.py',
    '20': 'nickname_changer.py',
    '21': 'group_spammer.py',
    '22': 'group_leaver.py',
    '23': 'groupname_changer.py',
    '24': 'nitro_generator.py',
    '25': 'hypesquad_joiner.py',
    '26': 'fake_typer.py',
    '27': 'reply_spammer.py',
    '28': 'id_to_invite.py',
    '29': 'accept_rules.py',
    '30': 'status_changer.py',
    '31': 'voice_joiner.py',
    '0': 'exit'
}

while True:
    menu = f"""
        {Colors.blue}[{Colors.reset}01{Colors.blue}]{Colors.reset} Server Joiner           {Colors.blue}[{Colors.reset}09{Colors.blue}]{Colors.reset} Webhook Deleter         {Colors.blue}[{Colors.reset}17{Colors.blue}]{Colors.reset} Delete Friends           {Colors.blue}[{Colors.reset}25{Colors.blue}]{Colors.reset} HypeSquad Joiner
        {Colors.blue}[{Colors.reset}02{Colors.blue}]{Colors.reset} Server Leaver           {Colors.blue}[{Colors.reset}10{Colors.blue}]{Colors.reset} Webhook Info            {Colors.blue}[{Colors.reset}18{Colors.blue}]{Colors.reset} Block Friends            {Colors.blue}[{Colors.reset}26{Colors.blue}]{Colors.reset} Fake Typer
        {Colors.blue}[{Colors.reset}03{Colors.blue}]{Colors.reset} Server Raider           {Colors.blue}[{Colors.reset}11{Colors.blue}]{Colors.reset} Webhook Embed           {Colors.blue}[{Colors.reset}19{Colors.blue}]{Colors.reset} Language Changer         {Colors.blue}[{Colors.reset}27{Colors.blue}]{Colors.reset} Reply Spammer
        {Colors.blue}[{Colors.reset}04{Colors.blue}]{Colors.reset} Server Info             {Colors.blue}[{Colors.reset}12{Colors.blue}]{Colors.reset} Token Info              {Colors.blue}[{Colors.reset}20{Colors.blue}]{Colors.reset} NickName Changer         {Colors.blue}[{Colors.reset}28{Colors.blue}]{Colors.reset} ID To Invite
        {Colors.blue}[{Colors.reset}05{Colors.blue}]{Colors.reset} Server Nuker            {Colors.blue}[{Colors.reset}13{Colors.blue}]{Colors.reset} Token Onliner           {Colors.blue}[{Colors.reset}21{Colors.blue}]{Colors.reset} Group Spammer            {Colors.blue}[{Colors.reset}29{Colors.blue}]{Colors.reset} Accept Rules
        {Colors.blue}[{Colors.reset}06{Colors.blue}]{Colors.reset} Server Cloner           {Colors.blue}[{Colors.reset}14{Colors.blue}]{Colors.reset} Token Mass DM           {Colors.blue}[{Colors.reset}22{Colors.blue}]{Colors.reset} Group Leaver             {Colors.blue}[{Colors.reset}30{Colors.blue}]{Colors.reset} Status Changer
        {Colors.blue}[{Colors.reset}07{Colors.blue}]{Colors.reset} Message Spammer         {Colors.blue}[{Colors.reset}15{Colors.blue}]{Colors.reset} Token Dm Deleter        {Colors.blue}[{Colors.reset}23{Colors.blue}]{Colors.reset} GroupName Changer        {Colors.blue}[{Colors.reset}31{Colors.blue}]{Colors.reset} Voice Joiner
        {Colors.blue}[{Colors.reset}08{Colors.blue}]{Colors.reset} Webhook Spammer         {Colors.blue}[{Colors.reset}16{Colors.blue}]{Colors.reset} Token Dm Cleaner        {Colors.blue}[{Colors.reset}24{Colors.blue}]{Colors.reset} Nitro Generator          {Colors.blue}[{Colors.reset}00{Colors.blue}]{Colors.reset} Exit
"""
    
    print(menu)
    print(f"\n                                                     Select {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ", end='')
    choice = input()
    
    if choice in programs:
        if choice == '0':
            exit()
        else:
            program_path = f'programs/{programs[choice]}'
            if os.path.exists(program_path):
                os.system(f'python {program_path}')
                os.system('cls')
                print(Colorate.Horizontal(Colors.blue_to_white, Center.XCenter(ascii_text)))
                print(f"\n                                          {token_info} | {proxy_info}")
            else:
                os.system('cls')
                print(Colorate.Horizontal(Colors.blue_to_white, Center.XCenter(ascii_text)))
                print(f"\n                                          {token_info} | {proxy_info}")
    else:
        os.system('cls')
        print(Colorate.Horizontal(Colors.blue_to_white, Center.XCenter(ascii_text)))
        print(f"\n                                          {token_info} | {proxy_info}")
