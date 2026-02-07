RED = "\033[91m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
CYAN = "\033[96m"
RESET = "\033[0m"

def banner():
    print(f"""{CYAN}
==========================================
   ⚔️VULNCRAWL⚔️
   Passive Web Vulnerability Scanner
   Author : Mr.mystix
==========================================
{RESET}""")

def alert(level, vuln, url, reason):
    color = RED if level == "HIGH" else YELLOW
    print(f"""{color}
[{level}] {vuln}
 Location : {url}
 Reason   : {reason}
{RESET}""")

def info(msg):
    print(f"{GREEN}[+] {msg}{RESET}")
