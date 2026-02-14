# client.py
import pygame, socket, threading, json, math, random

SERVER = ("127.0.0.1", 5555)  # Sunucunun IP'sini buraya yaz (arkadaşının IP’si)
pid = str(random.randint(1000,9999))

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setblocking(False)
sock.sendto(json.dumps({"type":"join","pid":pid}).encode(), SERVER)

pygame.init()
win = pygame.display.set_mode((640,480))
clock = pygame.time.Clock()

players = {}
bullets = []
running = True
winner = None

def listen():
    global players, bullets, winner
    while running:
        try:
            data, _ = sock.recvfrom(4096)
            msg = json.loads(data.decode())
            if msg["type"]=="state":
                players = msg["players"]
                bullets = msg["bullets"]
            elif msg["type"]=="gameover":
                winner = msg["winner"]
        except:
            pass
threading.Thread(target=listen, daemon=True).start()

while running:
    clock.tick(60)
    keys = pygame.key.get_pressed()
    dx = dy = 0
    if keys[pygame.K_w]: dy -= 5
    if keys[pygame.K_s]: dy += 5
    if keys[pygame.K_a]: dx -= 5
    if keys[pygame.K_d]: dx += 5
    if dx or dy:
        sock.sendto(json.dumps({"type":"move","pid":pid,"dx":dx,"dy":dy}).encode(), SERVER)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            mx,my = pygame.mouse.get_pos()
            if pid in players:
                px,py = players[pid]["x"], players[pid]["y"]
                angle = math.atan2(my-py,mx-px)
                vx,vy = math.cos(angle), math.sin(angle)
                sock.sendto(json.dumps({"type":"fire","pid":pid,"vx":vx,"vy":vy}).encode(), SERVER)

    win.fill((30,30,30))
    for p in players.values():
        color = (0,150,255) if p==players.get(pid) else (255,50,50)
        pygame.draw.rect(win,color,(p["x"],p["y"],20,20))
        pygame.draw.rect(win,(0,255,0),(p["x"],p["y"]-10,p["hp"],5))
    for b in bullets:
        pygame.draw.circle(win,(255,255,0),(int(b["x"]),int(b["y"])),5)
    if winner:
        text = pygame.font.SysFont(None,50).render(
            "Winner: "+winner,True,(255,255,255))
        win.blit(text,(200,200))
    pygame.display.flip()

pygame.quit()
