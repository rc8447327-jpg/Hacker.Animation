#!/usr/bin/env python3

import os
import platform
import psutil

# Colors (optional 😎)
GREEN = "\033[1;32m"
CYAN = "\033[1;36m"
RESET = "\033[0m"

# User
user = os.getlogin()

# OS info
system = platform.system()
release = platform.release()

# CPU
cpu = platform.processor()

# RAM
ram = round(psutil.virtual_memory().total / (1024**3), 2)

# Output
print(CYAN + "============================")
print("   SYSTEM INFO TOOL 😎")
print("============================" + RESET)

print(GREEN + f"User      : {user}")
print(f"OS        : {system} {release}")
print(f"CPU       : {cpu}")
print(f"RAM       : {ram} GB" + RESET)
