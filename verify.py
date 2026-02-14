import hashlib
import subprocess

# Calculate current log hash
with open("system.log", "rb") as f:
    data = f.read()

current_hash = hashlib.sha256(data).hexdigest()
print("Current Log Hash:", current_hash)

# Get blockchain hash
result = subprocess.check_output(
    ["npx", "hardhat", "run", "scripts/getHash.js"]
)

stored_hash = result.decode().strip()
print("Blockchain Hash:", stored_hash)

if current_hash == stored_hash:
    print("✅ Logs are intact")
else:
    print("❌ Logs have been tampered!")

