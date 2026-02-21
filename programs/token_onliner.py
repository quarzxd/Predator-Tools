from pystyle import Colors
import os
import json
import time
from threading import Thread
from websocket import WebSocketApp

os.system('cls')

with open('tokens.txt') as f:
    tokens = [line.strip() for line in f if line.strip()]

if not tokens:
    print(f"\n                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} No tokens found\n")
    input(f"                                          {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} Press Enter")
    exit()

def onliner(token):
    def on_open(ws):
        ws.send(json.dumps({"op": 2, "d": {"token": token, "properties": {"$os": "windows", "$browser": "chrome", "$device": "pc"}}}))
        print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Connected: {token[:20]}")
    
    def on_message(ws, msg):
        data = json.loads(msg)
        if data['op'] == 10:
            ws.send(json.dumps({"op": 3, "d": {"status": "online", "since": 0, "activities": [{"name": "https://github.com/quarzxd/Predator-Tools", "type": 1, "url": "https://twitch.tv/discord"}], "afk": False}}))
            Thread(target=lambda: heartbeat(ws, data['d']['heartbeat_interval']), daemon=True).start()
        elif data['op'] == 1:
            ws.send(json.dumps({"op": 1, "d": None}))
    
    def heartbeat(ws, interval):
        while True:
            time.sleep(interval / 1000)
            try:
                ws.send(json.dumps({"op": 1, "d": None}))
            except:
                break
    
    def on_close(ws, close_code, close_msg):
        time.sleep(3)
        onliner(token)
    
    ws = WebSocketApp("wss://gateway.discord.gg/?v=9&encoding=json", on_open=on_open, on_message=on_message, on_close=on_close)
    ws.run_forever()

for token in tokens:
    Thread(target=onliner, args=(token,), daemon=True).start()

while True:
    time.sleep(1)
