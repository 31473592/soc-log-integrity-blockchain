import time
import hashlib
import os

LOG_FILE = "system.log"

def get_hash():
    with open(LOG_FILE, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def alert():
    print("⚠ ALERT: Log modification detected!")
    os.system('echo "SOC ALERT: Log changed"')

last_hash = get_hash()

print("Monitoring logs...")

while True:
    time.sleep(3)

    current_hash = get_hash()

    if current_hash != last_hash:
        alert()
        last_hash = current_hash

