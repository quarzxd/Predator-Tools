from pystyle import Colors
import os
import json
import threading
import time
import websocket

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

tokens = [line.strip() for line in open('tokens.txt') if line.strip()]

guild_id = input(f"{' ' * padding}Guild ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not guild_id:
    exit()

channel_id = input(f"{' ' * padding}Channel ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not channel_id:
    exit()

mute = input(f"{' ' * padding}Mute (y/n) {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ").lower() == 'y'
deaf = input(f"{' ' * padding}Deaf (y/n) {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ").lower() == 'y'

def voice_connect(token):
    def on_message(ws, message):
        data = json.loads(message)
        
        if data['op'] == 10:
            ws.send(json.dumps({
                "op": 2,
                "d": {
                    "token": token,
                    "properties": {
                        "os": "Windows",
                        "browser": "Discord Client",
                        "device": "desktop"
                    }
                }
            }))
            
            ws.send(json.dumps({
                "op": 4,
                "d": {
                    "guild_id": guild_id,
                    "channel_id": channel_id,
                    "self_mute": mute,
                    "self_deaf": deaf
                }
            }))
            
            threading.Thread(target=heartbeat, args=(ws, data['d']['heartbeat_interval'])).start()
    
    def heartbeat(ws, interval):
        while True:
            try:
                time.sleep(interval / 1000)
                ws.send(json.dumps({"op": 1, "d": None}))
            except:
                break
    
    def on_close(ws, close_status_code, close_msg):
        time.sleep(3)
        voice_connect(token)
    
    ws = websocket.WebSocketApp(
        "wss://gateway.discord.gg/?v=9&encoding=json",
        on_message=on_message,
        on_close=on_close
    )
    
    ws.run_forever()

for token in tokens:
    threading.Thread(target=voice_connect, args=(token,), daemon=True).start()

while True:
    time.sleep(1)
