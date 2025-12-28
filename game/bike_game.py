import pygame
import sys
import os

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gesture Controlled Bike Game")

clock = pygame.time.Clock()

# -------- PATH SETUP --------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "..", "assets")

# -------- LOAD ASSETS --------
bike_img = pygame.image.load(os.path.join(ASSETS_DIR, "bike.jpg")).convert_alpha()
bike_img = pygame.transform.scale(bike_img, (60, 100))

road_img = pygame.image.load(os.path.join(ASSETS_DIR, "road.jpg")).convert()
road_img = pygame.transform.scale(road_img, (WIDTH // 2, HEIGHT))

# -------- BIKE SETTINGS --------
bike_x = WIDTH // 2 - 30
bike_y = HEIGHT - 120
bike_speed_x = 8

# -------- ROAD SETTINGS --------
road_y = 0
road_speed = 5

# -------- READ CONTROLS FROM FILE --------
def read_controls():
    try:
        with open("controls.txt", "r") as f:
            direction, speed = f.read().strip().split()
            return direction, speed
    except:
        return "STRAIGHT", "NORMAL"

def update_speed(speed_state):
    if speed_state == "FASTER":
        return 12
    elif speed_state == "SLOWER":
        return 3
    return 7

def draw_road():
    global road_y
    road_y += road_speed
    if road_y >= HEIGHT:
        road_y = 0

    screen.blit(road_img, (WIDTH // 4, road_y))
    screen.blit(road_img, (WIDTH // 4, road_y - HEIGHT))

def draw_environment():
    screen.fill((34, 139, 34))

    draw_road()

    pygame.draw.line(screen, (255, 255, 255),
                     (WIDTH // 4, 0), (WIDTH // 4, HEIGHT), 4)
    pygame.draw.line(screen, (255, 255, 255),
                     (WIDTH * 3 // 4, 0), (WIDTH * 3 // 4, HEIGHT), 4)

def draw_bike(direction):
    angle = 0
    if direction == "LEFT":
        angle = 15
    elif direction == "RIGHT":
        angle = -15

    rotated_bike = pygame.transform.rotate(bike_img, angle)
    rect = rotated_bike.get_rect(center=(bike_x + 30, bike_y + 50))
    screen.blit(rotated_bike, rect.topleft)

def draw_speed_bar(speed_state):
    if speed_state == "FASTER":
        width = 150
    elif speed_state == "SLOWER":
        width = 60
    else:
        width = 100

    pygame.draw.rect(screen, (0, 0, 0), (20, 20, 160, 20), 2)
    pygame.draw.rect(screen, (255, 0, 0), (22, 22, width, 16))

def run_bike_game():
    global bike_x, road_speed

    running = True
    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # 🔥 READ GESTURE INPUT
        direction, speed_state = read_controls()

        # MOVE BIKE
        if direction == "LEFT":
            bike_x -= bike_speed_x
        elif direction == "RIGHT":
            bike_x += bike_speed_x

        bike_x = max(WIDTH // 4, min(bike_x, WIDTH * 3 // 4 - 60))

        road_speed = update_speed(speed_state)

        draw_environment()
        draw_bike(direction)
        draw_speed_bar(speed_state)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    run_bike_game()
