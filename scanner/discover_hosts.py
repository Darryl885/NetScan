import subprocess
from pathlib import Path

def discover_hosts(network):
    Path("scans").mkdir(exist_ok=True)
    print(f"[+] Discovering hosts on {network}")
    cmd = f"nmap -sn {network} -oX scans/hosts.xml"
    subprocess.run(cmd, shell=True)
    return "scans/hosts.xml"
