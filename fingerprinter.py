import subprocess
import re
import argparse
import platform
from datetime import datetime

parser = argparse.ArgumentParser(
        description="TTL OS Fingeprinter"
)

parser.add_argument("ip", help="Target IP address")

args = parser.parse_args()

ip = args.ip

print("=" * 40)
print("     TTL OS Fingerprinter")
print("=" * 40)

start = datetime.now()

param = "-n" if platform.system().lower() == "windows" else "-c"

resultado = subprocess.run(
    ["ping", param, "1", ip],
    capture_output=True,
    text=True
)

match = re.search(r"ttl=(\d+)", resultado.stdout, re.IGNORECASE)

if not match:
    print("[!] Could not determine TTL")
    exit()

ttl = int(match.group(1))

if ttl <= 64:
    sistema = "Linux / Unix"
elif ttl <= 128:
    sistema = "Windows"
else:
    sistema = "Unknown"

end = datetime.now()

print(f"[+] Target: {ip}")
print(f"[+] TTL: {ttl}")
print(f"[+] Probable OS: {sistema}")
print(f"[+] Scan Time: {end - start}")
