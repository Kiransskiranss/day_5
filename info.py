import os
import socket
import datetime

print("=== SYSTEM INFO ===")
print("Time:", datetime.datetime.now())
print("Hostname:", socket.gethostname())
print("Current Files:", os.listdir())

# Safe way to get user inside Docker
try:
    user = os.getlogin()
except OSError:
    user = os.environ.get("USER", "unknown")

print("User:", user)
