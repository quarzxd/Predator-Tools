from pystyle import Colors
import base64
import json
import os
import random
import re
import secrets
import time
import uuid
from threading import Thread

try:
    import tls_client
    session = tls_client.Session(
        client_identifier="chrome_132",
        random_tls_extension_order=True,
        ja3_string="771,4865-4866-4867-49195-49199-49196-49200-52393-52392-49171-49172-156-157-47-53,0-23-65281-10-11-35-16-5-13-51-45-43-27-21,29-23-24,0",
        h2_settings={"HEADER_TABLE_SIZE": 65536, "ENABLE_PUSH": 0, "INITIAL_WINDOW_SIZE": 6291456, "MAX_HEADER_LIST_SIZE": 262144},
        h2_settings_order=["HEADER_TABLE_SIZE", "ENABLE_PUSH", "INITIAL_WINDOW_SIZE", "MAX_HEADER_LIST_SIZE"],
        supported_signature_algorithms=["ecdsa_secp256r1_sha256", "rsa_pss_rsae_sha256", "rsa_pkcs1_sha256", "ecdsa_secp384r1_sha384", "rsa_pss_rsae_sha384", "rsa_pkcs1_sha384", "rsa_pss_rsae_sha512", "rsa_pkcs1_sha512"],
        supported_versions=["TLS_1_3", "TLS_1_2"],
        key_share_curves=["GREASE", "X25519MLKEM768", "X25519", "secp256r1", "secp384r1"],
        pseudo_header_order=[":method", ":authority", ":scheme", ":path"],
        connection_flow=15663105,
        priority_frames=[]
    )
except:
    import requests
    session = requests.Session()

def get_cloudflare_cookies():
    try:
        response = session.get("https://discord.com/channels/@me")
        challange = re.sub(r".*r:'([^']+)'.*", r"\1", response.text, flags=re.DOTALL)
        cf_token = session.post(f'https://discord.com/cdn-cgi/challenge-platform/h/b/jsd/r/{random.random():.16f}:{str(int(time.time()))}:{secrets.token_urlsafe(32)}/{challange}')
        if cf_token.status_code == 200:
            cookie = list(cf_token.cookies)[0]
            return f"{cookie.name}={cookie.value}"
    except:
        return None

def get_discord_cookies():
    try:
        cf_token = get_cloudflare_cookies()
        response = session.get('https://discord.com/api/v9/experiments')
        if response.status_code == 200:
            cookies = "; ".join([f"{cookie.name}={cookie.value}" for cookie in response.cookies])
            return f"{cookies}; {cf_token}; locale=en-US", response.json()["fingerprint"]
    except:
        return None, None

def super_properties():
    payload = {
        "os": "Windows",
        "browser": "Edge",
        "release_channel": "stable",
        "os_version": "10",
        "system_locale": "en-US",
        "browser_user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36 Edg/132.0.0.0",
        "browser_version": "132.0.0.0",
        "client_build_number": 429117,
        "client_launch_id": str(uuid.uuid4()),
        "client_heartbeat_session_id": str(uuid.uuid4()),
        "launch_signature": str(uuid.uuid4()),
        "client_event_source": None,
    }
    return base64.b64encode(json.dumps(payload).encode()).decode()

cookies, fingerprint = get_discord_cookies()

def headers(token):
    return {
        "authority": "discord.com",
        "accept": "*/*",
        "accept-language": "en",
        "authorization": token,
        "cookie": cookies,
        "content-type": "application/json",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36 Edg/132.0.0.0",
        "x-discord-locale": "en-US",
        "x-debug-options": "bugReporterEnabled",
        "x-fingerprint": fingerprint,
        "x-super-properties": super_properties(),
    }

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

with open('tokens.txt') as f:
    tokens = [line.strip() for line in f if line.strip()]

if not tokens:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No tokens found\n")
    input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
    exit()

group_id = input(f"{' ' * padding}Group ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not group_id:
    exit()

name1 = input(f"{' ' * padding}Name 1 {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not name1:
    exit()

name2 = input(f"{' ' * padding}Name 2 {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not name2:
    exit()

valid_tokens = []
for token in tokens:
    try:
        resp = session.get('https://discord.com/api/v9/users/@me/channels', headers=headers(token))
        if resp.status_code == 200:
            groups = [ch['id'] for ch in resp.json() if ch['type'] == 3]
            if group_id in groups:
                valid_tokens.append(token)
    except:
        pass

if not valid_tokens:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No tokens in this group\n")
    input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
    exit()

print(f"\n                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Found {len(valid_tokens)} tokens in group\n")

def change_name(token):
    index = 0
    names = [name1, name2]
    while True:
        try:
            resp = session.patch(f'https://discord.com/api/v9/channels/{group_id}', headers=headers(token), json={'name': names[index]})
            if resp.status_code == 200:
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Changed to: {names[index]} - {token[:20]}")
                index = (index + 1) % 2
            elif resp.status_code == 429:
                retry = resp.json().get('retry_after', 10)
                time.sleep(retry)
                continue
        except:
            pass
        time.sleep(random.uniform(10, 15))

for token in valid_tokens:
    Thread(target=change_name, args=(token,), daemon=True).start()
    time.sleep(1)

while True:
    time.sleep(1)
