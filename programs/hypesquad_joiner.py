from pystyle import Colors
import requests
import os
from concurrent.futures import ThreadPoolExecutor

os.system('cls')

width = os.get_terminal_size().columns
padding = (width - 35) // 2

tokens = [line.strip() for line in open('tokens.txt') if line.strip()]

print(f"{' ' * padding}{Colors.blue}[{Colors.reset}1{Colors.blue}]{Colors.reset} Bravery")
print(f"{' ' * padding}{Colors.blue}[{Colors.reset}2{Colors.blue}]{Colors.reset} Brilliance")
print(f"{' ' * padding}{Colors.blue}[{Colors.reset}3{Colors.blue}]{Colors.reset} Balance")
print(f"{' ' * padding}{Colors.blue}[{Colors.reset}4{Colors.blue}]{Colors.reset} Leave\n")

choice = input(f"{' ' * padding}House {Colors.blue}[{Colors.reset}>{Colors.blue}]{Colors.reset} ")

houses = {'1': 1, '2': 2, '3': 3}

if choice == '4':
    def leave_hypesquad(token):
        try:
            r = requests.delete('https://discord.com/api/v9/hypesquad/online', headers={'Authorization': token})
            if r.status_code == 204:
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Left")
            else:
                print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed")
        except:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error")
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(leave_hypesquad, tokens)
elif choice in houses:
    house_id = houses[choice]
    
    def join_hypesquad(token):
        try:
            r = requests.post('https://discord.com/api/v9/hypesquad/online', 
                             headers={'Authorization': token},
                             json={'house_id': house_id})
            if r.status_code == 204:
                print(f"                                          {Colors.blue}[{Colors.reset}+{Colors.blue}]{Colors.reset} Joined")
            else:
                print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Failed")
        except:
            print(f"                                          {Colors.blue}[{Colors.reset}-{Colors.blue}]{Colors.reset} Error")
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(join_hypesquad, tokens)
else:
    exit()

input(f"\n{' ' * padding}Press Enter to exit.")
