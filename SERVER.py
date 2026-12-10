import struct
import threading
import time
import socket

host = "127.0.0.1"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((host, 9999))

now = time.time()
counts = {}
window = {}
ban_list = []
lasttime = {}

while True:
    data, addr = sock.recvfrom(1024)

    if addr in ban_list and now - lasttime[addr] >= 15:
        print("THIS DUDE IS ALREADY BANNED WHO DOES HE THINK HE IS")
        lasttime[addr] = set()
        lasttime.add(addr) == now
        continue

    if addr not in window or now - window <=3:
        window[addr] = now
        counts[addr] = 0

    counts[addr] += 1

    if counts[addr] >= 15 and now - window <=3:
        ban_list.append(addr)
        print(f"Banned {addr}")
        continue

    gyaat = struct.unpack("!HI", data[:6])
    code = gyaat[0]
    number = gyaat[1]
    boobies = data[6:].decode("utf-8", errors="ignore")
    boobies = boobies[1:]
    print(f"secret code: {code}"
          f"Packet number: {number}"
          f"Message: {boobies}")