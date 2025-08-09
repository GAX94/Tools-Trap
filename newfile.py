import time
import random
import os
import webbrowser
from colorama import Fore

choice = "€^&", "-^¢", "$!_", "¥&$", "£&-", "£&#"
ran = random.choice
t = time.sleep
url = "https://gax94.github.io/Ransomwarehtml/ransomware.html"

print(Fore.GREEN + "==========================")
print("=      GAX    TRAP       =")
print("==========================")
t(1)
print("Waiting")
t(3)
print("program Active")
t(0.5)
print("YOU ARE " + Fore.RED + "IDIOT")


for i in range(10000):
	t(0.1)
	print(Fore.RED + ran(choice) + ran(choice) + ran(choice) + ran(choice) + ran(choice) +  ran(choice))
	if "termux" in os.getenv("PREFIX", "").lower():
		os.system(f"termux-open-url {url}")
	else:
		webbrowser.open(url)