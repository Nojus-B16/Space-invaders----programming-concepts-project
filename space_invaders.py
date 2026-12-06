
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

clock = pygame.time.Clock()

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

# Player and alien
player = pygame.Rect(375, 535, 50, 30)
alien = pygame.Rect(375, 60, 50, 30)

# Bullets
player_bullets = []
alien_bullets = []

# Four arcade-style destructible shields
barriers = []

barrier_positions = [65, 250, 440, 630]

shape = [
    "001111111100",
    "011111111110",
    "111111111111",
    "111111111111",
    "111111111111",
    "111111111111",
    "111000000111",
    "110000000011"
]

for x in barrier_positions:
    blocks = []

    for row in range(len(shape)):
        for col in range(len(shape[row])):

            if shape[row][col] == "1":
                block = pygame.Rect(
                    x + col * 9,
                    390 + row * 9,
                    8,
                    8
                )

                blocks.append(block)

    barriers.append(blocks)

alien_speed = 2
last_player_shot = 0
last_alien_shot = 0

running = True

while running:

    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= 5

    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += 5

    # Player shooting
    if keys[pygame.K_SPACE] and current_time - last_player_shot > 300:
        player_bullets.append(
            pygame.Rect(player.centerx - 3, player.top - 12, 6, 12)
        )
        last_player_shot = current_time

    # Alien movement
    alien.x += alien_speed

    if alien.left <= 0 or alien.right >= WIDTH:
        alien_speed *= -1

    # Alien shooting
    if current_time - last_alien_shot > 900:
        alien_bullets.append(
            pygame.Rect(alien.centerx - 3, alien.bottom, 6, 12)
        )
        last_alien_shot = current_time

    # Move bullets
    for bullet in player_bullets:
        bullet.y -= 8

    for bullet in alien_bullets:
        bullet.y += 4

    player_bullets = [b for b in player_bullets if b.bottom > 0]
    alien_bullets = [b for b in alien_bullets if b.top < HEIGHT]

    # Detect bullet collisions with barriers
    for bullets in [player_bullets, alien_bullets]:

        for bullet in bullets[:]:

            hit = False

            for barrier in barriers:

                for block in barrier:

                    if bullet.colliderect(block):
                        barrier.remove(block)
                        bullets.remove(bullet)
                        hit = True
                        break

                if hit:
                    break

    # Draw everything
    screen.fill(BLACK)

    pygame.draw.rect(screen, GREEN, player)
    pygame.draw.rect(screen, RED, alien)

    # Draw the four shields
    for barrier in barriers:
        for block in barrier:
            pygame.draw.rect(screen, GREEN, block)

    # Draw bullets
    for bullet in player_bullets:
        pygame.draw.rect(screen, YELLOW, bullet)

    for bullet in alien_bullets:
        pygame.draw.rect(screen, RED, bullet)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
