import pygame
import random
import math
pygame.init()
font = pygame.font.Font(None, 25)
info = pygame.display.Info()
screenx, screeny = info.current_w, info.current_h
screen = pygame.display.set_mode((screenx,screeny))
pygame.display.set_caption("Bullet Hellion")
fps = pygame.time.Clock()
running = True
bullet_stats = {
    "size": 20,
    "amount": 1,
    "speed": 5
}
max_bullets = screeny//bullet_stats["size"]
bullet_stats["amount"] = max_bullets-1
player = {
    "size": 10,
    "color": (255,255,255),
    "wavecomplete?": 1,
    "wavescomplete": 0,
    "pos": [screenx//2,screeny//2],
    "speed": 5
}
difficulty = 0
wave_done = 0
bullets = []
def generate_bullet():
    y_rand = random.choice(range(max_bullets))
    return [[screenx-bullet_stats["size"],y_rand*bullet_stats["size"]],[screenx,(y_rand*bullet_stats["size"])-bullet_stats["size"]]]
def spawn_bullets():
    bullets.clear()
    player["color"] = (255,255,255)
    player["wavecomplete?"] = 1
    for i in range(bullet_stats["amount"]):
        bullet = generate_bullet()
        while bullet in bullets:
            bullet = generate_bullet()
        else:
            bullets.append(bullet)
def square_collision(bottomleft: list, topright: list, playerpos: list):
    return (
        bottomleft[0] < playerpos[0] < topright[0]
        and
        bottomleft[1] < playerpos[1] < bottomleft[1] + abs(topright[1] - bottomleft[1])
    )
send = 0
timer = 360
spawn_bullets()
while running:
    if timer > 0:
        timer -= 1
    else:
        send = 1
        spawn_bullets()
        timer = 360
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    screen.fill((0,0,0))
    
    # --- Movement ---
    key = pygame.key.get_pressed()
    dx = 0
    dy = 0
    if key[pygame.K_UP] or key[pygame.K_w]:
        dy -= 1
    if key[pygame.K_DOWN] or key[pygame.K_s]:
        dy += 1
    if key[pygame.K_LEFT] or key[pygame.K_a]:
        dx -= 1
    if key[pygame.K_RIGHT] or key[pygame.K_d]:
        dx += 1
    if dx != 0 and dy != 0:
        dx /= math.sqrt(2)
        dy /= math.sqrt(2)
    player["pos"][0] += dx * player["speed"]
    player["pos"][1] += dy * player["speed"]
    # --- Movement ---
    
    # --- Borders ---
    if player["pos"][0] > screenx - player["size"]:
        player["pos"][0] = screenx - player["size"]
    if player["pos"][0] < 0 + player["size"]:
        player["pos"][0] = 0 + player["size"]
    if player["pos"][1] > screeny - player["size"]:
        player["pos"][1] = screeny - player["size"]
    if player["pos"][1] < 0 + player["size"]:
        player["pos"][1] = 0 + player["size"]
    # --- Borders ---
    
    if send:
        for bullet in bullets:
            bullet[0][0] -= bullet_stats["speed"]
            bullet[1][0] -= bullet_stats["speed"]
            pygame.draw.rect(screen,(255,0,0),(
                bullet[0][0],
                bullet[0][1],
                abs(bullet[1][0]-bullet[0][0]),
                abs(bullet[1][1]-bullet[0][1])
            ))
            if square_collision(bullet[0],bullet[1],player["pos"]):
                player["color"] = (0,255,255)
                player["wavecomplete?"] = 0
        if all(bullet[1][0] <= 0 for bullet in bullets):
            send = 0
            if player["wavecomplete?"]:
                player["wavescomplete"] += 1
            player["wavecomplete?"] = 0
            player["color"] = (255,255,255)
    tim_text = font.render(f"Time Left: {timer//60}",True,(255,255,255))
    text = font.render(f"Waves Complete: {player['wavescomplete']}",True,(255,255,255))
    pygame.draw.circle(screen,player["color"],player["pos"],player["size"])
    screen.blit(text,(0,0))
    screen.blit(tim_text,(0,24))
    pygame.display.flip()
    fps.tick(60)
pygame.quit()