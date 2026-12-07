from Defender import Defender
import pygame
import sys


pygame.init()

SCREEN_HEIGHT = 1000
SCREEN_WIDTH = 1280

clock = pygame.time.Clock()
dt = 0
running = True


GREEN = (0, 255, 0)


screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
player = Defender(SCREEN_WIDTH, SCREEN_HEIGHT)
bullet_group = pygame.sprite.Group()


barriers = []

barrier_positions = [200, 480, 740, 980]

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
                    750 + row * 9,
                    8,
                    8
                )

                blocks.append(block)

    barriers.append(blocks)


try:
    bg_image = pygame.image.load("space_bg.jpg").convert()
    bg_image = pygame.transform.scale(bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

    #Loads the floor image texture
    floor_img = pygame.image.load("mars_surface.jpg").convert_alpha()
    
    #Scale the floor image to perfectly fit the line area (Width: 1080, Height: 40)
  
    floor_img = pygame.transform.scale(floor_img, (1080, 70))
    
    #sets up the player
    player_img = pygame.image.load("player.png").convert_alpha()
    player_img.set_colorkey((255, 255, 255))
    player_img = pygame.transform.scale(player_img, (99, 99))

   
    
    
except pygame.error as e:
    print(f"Asset loading error: {e}. Using placeholders instead.")
    bg_image = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    bg_image.fill((10, 10, 25))
    player_img = pygame.Surface((91, 91), pygame.SRCALPHA)
    pygame.draw.polygon(player_img, (0, 255, 0), [(45, 0), (0, 91), (91, 91)])
    
    
    
    # Fallback floor if image fails to load
    floor_img = pygame.Surface((1080, 40))
    floor_img.fill((173, 98, 66))

while running:
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get(): 

        if event.type == pygame.QUIT:
            running = False

       

    bullet = player.update(dt)

    if bullet:
        bullet_group.add(bullet)
        
    bullet_group.update(dt)  

    #player.update(dt)           
    screen.blit(bg_image, (0,0))
    screen.blit(player.image, player.rect)
    bullet_group.draw(screen)
    
    #bullet_group.update(dt)
    
    
    for bullets in bullet_group.sprites():

            for barrier in barriers:

                for block in barrier[:]:

                   
                    
                    if bullets.rect.colliderect(block):
                        
                        barrier.remove(block)
                        bullets.kill()
                          
                        break

                else:
                    continue
                break
        
    
    
    # --- DRAW BORDERS & FLOORS ---
    
    

    # Side black borders & road outline
   
    pygame.draw.rect(screen, (0, 0, 0), (0, 0, 100, (SCREEN_HEIGHT)), 0)
    pygame.draw.rect(screen, (0, 0, 0), (1180, 0, 100, (SCREEN_HEIGHT)), 0)
    screen.blit(floor_img, (100, 970))
   
    for barrier in barriers:
        for block in barrier:
            pygame.draw.rect(screen, GREEN, block)
            
   
    # Update Display
    pygame.display.flip()
    
    dt = clock.tick(120) / 1000
        
pygame.quit()
sys.exit()





