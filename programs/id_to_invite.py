from pystyle import Colors
import os

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

bot_id = input(f"{' ' * padding}Bot ID {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")
if not bot_id:
    exit()

invite = f"https://discord.com/api/oauth2/authorize?client_id={bot_id}&permissions=8&scope=bot"

print(f"\n{' ' * padding}{Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Invite: {invite}")

input(f"\n{' ' * padding}Press Enter to exit.")
