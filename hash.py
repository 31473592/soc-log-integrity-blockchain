import hashlib

with open("system.log", "rb") as f:
    data = f.read()

hash_value = hashlib.sha256(data).hexdigest()

print("Log Hash:", hash_value)
