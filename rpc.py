import time
from itertools import cycle
from pypresence import Presence

# =========================
# APPLICATION ID (CLIENT ID)
# =========================
CLIENT_ID = "1464694895162953738"  # <-- GANTI DENGAN APPLICATION ID DISCORD KAMU

# =========================
# 2 CONFIG RPC
# =========================
RPC_1 = {
    "title": "PhpStorm IDE",
    "image": "https://i.imgur.com/rDLTz3p.png",
    "text": "IDE.2025.3"
}

RPC_2 = {
    "title": " IntelliJ IDEA",
    "image": "https://i.imgur.com/HzDwN1c.png",
    "text": "IDE.2025.3"
}

# =========================
# SETUP RPC
# =========================
rpc = Presence(CLIENT_ID)
rpc.connect()

modes = cycle([RPC_1, RPC_2])

print("RPC aktif...")

# =========================
# LOOP (GANTI TIAP 4 JAM)
# =========================
while True:
    m = next(modes)

    rpc.update(
        details=m["title"],        # ini yang jadi "Playing ..."
        large_image=m["image"],    # langsung link IMGUR
        large_text=m["text"]
    )

    # 4 jam = 14400 detik
    time.sleep(14400)
