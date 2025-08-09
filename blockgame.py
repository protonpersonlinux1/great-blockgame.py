import pygame
import random

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge the Blocks")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Fonts
font = pygame.font.SysFont("Arial", 30)

# Player setup
player_size = 50
player_pos = [WIDTH // 2, HEIGHT - player_size]

# Enemy setup
enemy_size = 50
enemy_pos = [random.randint(0, WIDTH - enemy_size), 0]
enemy_speed = 5

# Score
score = 0

# Clock
clock = pygame.time.Clock()

# Game loop
running = True
game_over = False

def detect_collision(player, enemy):
    px, py = player
    ex, ey = enemy
    return (px < ex + enemy_size and px + player_size > ex and
            py < ey + enemy_size and py + player_size > ey)

while running:
    screen.fill(WHITE)

    if not game_over:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_pos[0] > 0:
            player_pos[0] -= 5
        if keys[pygame.K_RIGHT] and player_pos[0] < WIDTH - player_size:
            player_pos[0] += 5

        # Enemy movement
        enemy_pos[1] += enemy_speed
        if enemy_pos[1] > HEIGHT:
            enemy_pos[1] = 0
            enemy_pos[0] = random.randint(0, WIDTH - enemy_size)
            score += 1  # Increase score when enemy resets

        # Collision check
        if detect_collision(player_pos, enemy_pos):
            game_over = True

        # Draw player and enemy
        pygame.draw.rect(screen, BLUE, (player_pos[0], player_pos[1], player_size, player_size))
        pygame.draw.rect(screen, RED, (enemy_pos[0], enemy_pos[1], enemy_size, enemy_size))

        # Draw score
        score_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))

    else:
        # Game Over screen
        over_text = font.render("Game Over!", True, RED)
        score_text = font.render(f"Final Score: {score}", True, BLACK)
        screen.blit(over_text, (WIDTH // 2 - 80, HEIGHT // 2 - 40))
        screen.blit(score_text, (WIDTH // 2 - 100, HEIGHT // 2))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.display.update()
    clock.tick(30)

pygame.quit()
