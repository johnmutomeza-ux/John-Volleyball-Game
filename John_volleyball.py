
import pygame
import random
import math

pygame.init()

W, H = 480, 800
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("John's Volleyball Game")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
GREEN = (35, 145, 65)
BLUE = (35, 100, 220)
RED = (220, 55, 55)
YELLOW = (255, 220, 20)
BLACK = (20, 20, 20)

font = pygame.font.SysFont(None, 32)
big = pygame.font.SysFont(None, 48)

# Players
player_x = 110
enemy_x = 370
player_y = 570
enemy_y = 570
player_jump = 0
enemy_jump = 0

# Ball
ball_x = 110
ball_y = 500
ball_vx = 0
ball_vy = 0
ball_radius = 14
ball_active = False

# Scores
my_score = 0
enemy_score = 0
game_over = False
message = "PRESS SERVE TO START"

held = set()

buttons = {
    "LEFT": pygame.Rect(15, 700, 95, 65),
    "RIGHT": pygame.Rect(120, 700, 95, 65),
    "JUMP": pygame.Rect(265, 700, 95, 65),
    "SERVE": pygame.Rect(370, 700, 95, 65)
}

def text(words, x, y, size=font, color=WHITE):
    img = size.render(words, True, color)
    screen.blit(img, (x, y))

def reset_ball():
    global ball_x, ball_y, ball_vx, ball_vy
    global ball_active, player_x, enemy_x

    ball_x = player_x
    ball_y = 500
    ball_vx = 0
    ball_vy = 0
    ball_active = False

def draw_player(x, y, color):
    pygame.draw.circle(screen, color, (int(x), int(y-35)), 18)
    pygame.draw.line(screen, color,
                     (int(x), int(y-17)),
                     (int(x), int(y+25)), 8)
    pygame.draw.line(screen, color,
                     (int(x), int(y)),
                     (int(x-20), int(y+15)), 6)
    pygame.draw.line(screen, color,
                     (int(x), int(y)),
                     (int(x+20), int(y+15)), 6)
    pygame.draw.line(screen, color,
                     (int(x), int(y+25)),
                     (int(x-15), int(y+48)), 6)
    pygame.draw.line(screen, color,
                     (int(x), int(y+25)),
                     (int(x+15), int(y+48)), 6)

def draw_game():
    screen.fill(GREEN)

    # Court
    pygame.draw.rect(screen, WHITE, (15, 180, 450, 445), 4)
    pygame.draw.line(screen, WHITE, (240, 180), (240, 625), 3)

    # Net
    pygame.draw.line(screen, BLACK, (240, 310), (240, 625), 7)
    for y in range(320, 620, 20):
        pygame.draw.line(screen, WHITE, (225, y), (255, y), 2)

    # Players
    draw_player(player_x, player_y-player_jump, BLUE)
    draw_player(enemy_x, enemy_y-enemy_jump, RED)

    # Ball
    pygame.draw.circle(screen, YELLOW,
                       (int(ball_x), int(ball_y)), ball_radius)
    pygame.draw.circle(screen, WHITE,
                       (int(ball_x-4), int(ball_y-4)), 4)

    # Scoreboard
    pygame.draw.rect(screen, BLACK, (80, 30, 320, 100))
    text("JOHN'S VOLLEYBALL", 105, 38, font)
    text(str(my_score) + "   -   " + str(enemy_score),
         190, 75, big, YELLOW)

    text(message, 35, 645, font)

    # Controls
    for name, rect in buttons.items():
        pygame.draw.rect(screen, BLUE, rect, border_radius=12)
        label = font.render(name, True, WHITE)
        screen.blit(label, label.get_rect(center=rect.center))

def move_ball():
    global ball_x, ball_y, ball_vx, ball_vy
    global my_score, enemy_score, ball_active, message
    global game_over

    if not ball_active:
        return

    ball_vy += 0.38
    ball_x += ball_vx
    ball_y += ball_vy

    # Side walls
    if ball_x < 25 or ball_x > 455:
        ball_vx *= -0.8
        ball_x = max(25, min(455, ball_x))

    # Net collision
    if 228 < ball_x < 252 and ball_y > 310:
        if ball_y > 310:
            ball_vx *= -0.8
            ball_x = 225 if ball_x < 240 else 255

    # Player collision
    distance = math.hypot(
        ball_x-player_x,
        ball_y-(player_y-player_jump-15)
    )

    if distance < 43 and ball_vy > 0 and ball_x < 230:
        ball_vy = -10
        ball_vx = 5
        message = "NICE HIT!"

    # Opponent collision
    distance = math.hypot(
        ball_x-enemy_x,
        ball_y-(enemy_y-enemy_jump-15)
    )

    if distance < 43 and ball_vy > 0 and ball_x > 250:
        ball_vy = -10
        ball_vx = -5
        message = "OPPONENT HIT!"

    # Ground: award point
    if ball_y > 620:
        if ball_x < 240:
            enemy_score += 1
            message = "OPPONENT SCORES!"
        else:
            my_score += 1
            message = "YOU SCORED!"

        ball_active = False

        if my_score >= 5 or enemy_score >= 5:
            game_over = True
            message = "YOU WIN!" if my_score > enemy_score else "YOU LOSE!"

def start_serve():
    global ball_active, ball_x, ball_y
    global ball_vx, ball_vy, message

    if not ball_active and not game_over:
        ball_x = player_x
        ball_y = player_y - 90
        ball_vx = 5
        ball_vy = -10
        ball_active = True
        message = "PLAY!"

running = True

while running:

    # Player movement
    if "LEFT" in held:
        player_x = max(45, player_x-5)

    if "RIGHT" in held:
        player_x = min(205, player_x+5)

    if "JUMP" in held:
        player_jump = min(90, player_jump+6)
    else:
        player_jump = max(0, player_jump-5)

    # Computer opponent
    if ball_active and ball_x > 250:
        if enemy_x < ball_x:
            enemy_x = min(430, enemy_x+3)
        else:
            enemy_x = max(275, enemy_x-3)

    enemy_jump = 0
    if ball_active and ball_x > 250 and ball_y > 450:
        if abs(enemy_x-ball_x) < 65:
            enemy_jump = 45

    move_ball()
    draw_game()
    pygame.display.flip()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            if game_over:
                my_score = 0
                enemy_score = 0
                game_over = False
                enemy_x = 370
                player_x = 110
                message = "PRESS SERVE TO START"
                reset_ball()

            else:
                for name, rect in buttons.items():
                    if rect.collidepoint(pos):
                        held.add(name)

                        if name == "SERVE":
                            start_serve()

        if event.type == pygame.MOUSEBUTTONUP:
            held.clear()

    clock.tick(60)

pygame.quit()
