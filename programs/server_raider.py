from pystyle import Colors
import requests
import threading
import time
import msvcrt
import urllib3
import os
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

session = None

def get_session():
    global session
    if session is None:
        session = requests.Session()
        
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["POST"]
        )
        
        adapter = HTTPAdapter(
            max_retries=retry_strategy,
            pool_connections=20,
            pool_maxsize=50
        )
        session.mount("http://", adapter)
        session.mount("https://", adapter)
    return session

def leave_server(token, guild_id):
    try:
        headers = {'Authorization': token}
        response = requests.delete(f'https://discord.com/api/v9/users/@me/guilds/{guild_id}', headers=headers)
        return response.status_code == 204
    except:
        return False

def spam_messages(token, channel_id, message, stats, stop_event):
    headers = {
        'Authorization': token,
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36 Edg/132.0.0.0',
        'Connection': 'keep-alive'
    }
    
    while not stop_event.is_set():
        try:
            response = get_session().post(
                f'https://discord.com/api/v9/channels/{channel_id}/messages',
                headers=headers,
                json={'content': message},
                verify=False,
                timeout=(5, 15)
            )
            
            if response.status_code == 200:
                stats['sent'] += 1
            elif response.status_code == 429:
                retry_after = response.headers.get('Retry-After', '1')
                time.sleep(float(retry_after))
                continue
            else:
                stats['failed'] += 1
                break
                
        except:
            stats['failed'] += 1
            time.sleep(0.5)
            continue

os.system('cls')

with open('tokens.txt') as f:
    tokens = [line.strip() for line in f if line.strip()]

if not tokens:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No tokens found in tokens.txt\n")
    input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter to return")
    exit()

width = os.get_terminal_size().columns
padding = (width - 35) // 2

guild_id = input(f"{' ' * padding}Guild ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ").strip()
if not guild_id:
    exit()

channel_input = input(f"{' ' * padding}Channel IDs {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if ',' in channel_input:
    channel_ids = [ch.strip() for ch in channel_input.split(',')]
else:
    channel_ids = [ch.strip() for ch in channel_input.split()]

if not channel_ids:
    exit()

message = input(f"{' ' * padding}Message {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ").strip()
if not message:
    exit()

delay = float(input(f"{' ' * padding}Delay {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ") or "0")

stats = {'sent': 0, 'failed': 0}
stop_event = threading.Event()

def raid_worker():
    while not stop_event.is_set():
        threads = []
        for token in tokens:
            for channel_id in channel_ids:
                thread = threading.Thread(
                    target=spam_messages,
                    args=(token, channel_id, message, stats, stop_event)
                )
                thread.daemon = True
                thread.start()
                threads.append(thread)
                if delay > 0:
                    time.sleep(delay)
        
        for thread in threads:
            thread.join(timeout=30)

raid_thread = threading.Thread(target=raid_worker)
raid_thread.daemon = True
raid_thread.start()

try:
    while True:
        print(f"\r                                          Sent: {stats['sent']} | Failed: {stats['failed']}", end='', flush=True)
        
        if msvcrt.kbhit():
            key = msvcrt.getch().decode('utf-8').lower()
            if key == 'l':
                stop_event.set()
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor(max_workers=20) as executor:
                    results = list(executor.map(lambda token: leave_server(token, guild_id), tokens))
                left_count = sum(results)
                print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} {left_count}/{len(tokens)} left")
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Total sent: {stats['sent']}")
                break
            else:
                stop_event.set()
                print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Total: {stats['sent']}")
                break
        
        time.sleep(0.1)
        
except KeyboardInterrupt:
    stop_event.set()

input(f"\n                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter to return")
