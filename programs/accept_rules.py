from pystyle import Colors
import os
from concurrent.futures import ThreadPoolExecutor
import json
import base64
import uuid
import time
import random
import secrets
import re

try:
    import tls_client
    session = tls_client.Session(
        client_identifier="chrome_138",
        random_tls_extension_order=True,
        ja3_string="771,4865-4866-4867-49195-49199-49196-49200-52393-52392-49171-49172-156-157-47-53,0-5-10-11-13-16-18-23-27-35-43-45-51-17613-65037-65281,4588-29-23-24,0",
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
    session = requests

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

tokens = [line.strip() for line in open('tokens.txt') if line.strip()]

guild_id = input(f"{' ' * padding}Guild ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not guild_id:
    exit()

def get_cloudflare_cookies():
    try:
        response = session.get("https://discord.com/channels/@me")
        challange = re.sub(r".*r:'([^']+)'.*", r"\1", response.text, flags=re.DOTALL)
        cf_token = session.post(f'https://discord.com/cdn-cgi/challenge-platform/h/b/jsd/r/{random.random():.16f}:{str(int(time.time()))}:{secrets.token_urlsafe(32)}/{challange}')
        if cf_token.status_code == 200:
            cookie = list(cf_token.cookies)[0]
            return f"{cookie.name}={cookie.value}"
    except:
        pass
    return ""

def get_discord_cookies():
    try:
        response = session.get('https://discord.com/api/v9/experiments')
        if response.status_code == 200:
            return "; ".join([f"{cookie.name}={cookie.value}" for cookie in response.cookies]) + f"; {cf_token}; locale=en-US", response.json()["fingerprint"]
    except:
        pass
    return "", ""

cf_token = get_cloudflare_cookies()
cookies, fingerprint = get_discord_cookies()

def super_properties():
    payload = {
        "os": "Windows",
        "browser": "Chrome",
        "release_channel": "stable",
        "os_version": "10",
        "system_locale": "pl",
        "browser_user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 Edg/139.0.0.0",
        "browser_version": "139.0.0.0",
        "client_build_number": 429117,
        "client_launch_id": str(uuid.uuid4()),
        "client_heartbeat_session_id": str(uuid.uuid4()),
        "launch_signature": str(uuid.uuid4()),
        "client_event_source": None,
    }
    return base64.b64encode(json.dumps(payload).encode()).decode()

def headers(token):
    return {
        "authority": "discord.com",
        "accept": "*/*",
        "accept-language": "en",
        "authorization": token,
        "cookie": cookies,
        "content-type": "application/json",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36 Edg/139.0.0.0",
        "x-discord-locale": "en-US",
        "x-debug-options": "bugReporterEnabled",
        "x-fingerprint": fingerprint,
        "x-super-properties": super_properties(),
    }

def accept_rules(token):
    try:
        valid = []
        
        value = session.get(
            f"https://discord.com/api/v9/guilds/{guild_id}/member-verification",
            headers=headers(token)
        )

        if value.status_code == 200:
            payload = value.json()
            
            response = session.put(
                f"https://discord.com/api/v9/guilds/{guild_id}/requests/@me",
                headers=headers(token),
                json=payload
            )

            if response.status_code == 201:
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Accepted")
            else:
                print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed: {response.status_code}")
        else:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No verification")
    except Exception as e:
        print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error")

with ThreadPoolExecutor(max_workers=10) as executor:
    executor.map(accept_rules, tokens)

input(f"\n{' ' * padding}Press Enter to exit.")
