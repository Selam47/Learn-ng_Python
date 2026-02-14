# server.py
import socket, json, threading, time

SERVER_ADDR = ("0.0.0.0", 5555)
TICK = 0.05  # 20 tick/sn

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(SERVER_ADDR)

players = {}
bullets = []

def broadcast(data):
    for p in players.values():
        sock.sendto(json.dumps(data).encode(), p["addr"])

def game_loop():
    global bullets
    while True:
        time.sleep(TICK)
        # Mermileri ilerlet
        for b in bullets:
            b["x"] += b["vx"] * 10
            b["y"] += b["vy"] * 10
        # Çarpışma kontrolü
        for pid, p in list(players.items()):
            for b in list(bullets):
                if b["owner"] != pid and abs(p["x"]-b["x"])<20 and abs(p["y"]-b["y"])<20:
                    p["hp"] -= 10
                    bullets.remove(b)
                    if p["hp"] <= 0:
                        broadcast({"type":"gameover","winner":b["owner"]})
                        return
        # Durum gönder
        broadcast({"type":"state","players":players,"bullets":bullets})

def listen():
    while True:
        data, addr = sock.recvfrom(4096)
        msg = json.loads(data.decode())
        if msg["type"]=="join":
            pid = msg["pid"]
            players[pid] = {"x":100 if len(players)==0 else 500, "y":300, "hp":100, "addr":addr}
        elif msg["type"]=="move":
            p = players[msg["pid"]]
            p["x"] += msg["dx"]
            p["y"] += msg["dy"]
        elif msg["type"]=="fire":
            bullets.append({
                "x": players[msg["pid"]]["x"],
                "y": players[msg["pid"]]["y"],
                "vx": msg["vx"], "vy": msg["vy"], "owner": msg["pid"]
            })

threading.Thread(target=game_loop, daemon=True).start()
listen()
