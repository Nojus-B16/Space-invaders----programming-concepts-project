from Defender import Defender
import pygame
import sys
import invader_code_array_remake as ica
import random

pygame.init()

SCREEN_HEIGHT = 1000
SCREEN_WIDTH = 1280
FPS = 120
clock = pygame.time.Clock()
dt = clock.tick(FPS) / 1000
running = True
elapsed = dt
player_lives = 3
Score = 0
Temp = Score
High_score = Temp
GREEN = (0, 255, 0)
pygame.font.init()
font = pygame.font.Font(None, 40)
end = False
screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
player = Defender(SCREEN_WIDTH, SCREEN_HEIGHT)
bullet_group = pygame.sprite.Group()

Alien_bullets = []
#======================================================INVADER CREATION: 
invaderArray = ica.alien_type(5, 11, screen) #, WIDTH, HEIGHT, screen


fleet_direction = 1
fleet_speed = 50
fleet_drop = 18
fleet_offset = 1
frame_bin = 0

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


def reset_game():
    global player_lives, Score, end
    global invaderArray, player, bullet_group, Alien_bullets
    global fleet_direction, fleet_speed, fleet_drop

    player_lives = 3
    Score = 0
    end = False

    player = Defender(SCREEN_WIDTH, SCREEN_HEIGHT)

    bullet_group.empty()
    Alien_bullets.clear()
    invaderArray = ica.alien_type(5,11,screen)

    fleet_direction = 1
    fleet_speed = 50
    fleet_drop = 18

    # Restore barriers
    barriers.clear()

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
  
    floor_img = pygame.transform.scale(floor_img, (1280, 70))
    
    

   
    
    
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
    if end:
        screen.blit(bg_image, (0, 0))

        end_text = font.render("GAME OVER!", True, (255, 0, 0))
        restart_text = font.render("PRESS R TO RESTART", True ,(255,255,255))
        quit_text = font.render("PRESS ESC TO QUIT", True, (255,255,255))
        
        screen.blit(end_text, (SCREEN_WIDTH // 2 - 50, 460))
        screen.blit(restart_text, (640 - 50, 540))
        screen.blit(quit_text, (640 - 50, 620))

        pygame.display.flip()
        

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset_game()
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
        continue

    current_time = pygame.time.get_ticks()

    for event in pygame.event.get(): 

        if event.type == pygame.QUIT:
            running = False

    dt = clock.tick(FPS) / 1000
    elapsed = dt

    screen.blit(bg_image, (0,0))
    
    fleet_direction = ica.update_fleet(
        screen,
        invaderArray,
        fleet_direction,
        fleet_speed,
        fleet_drop,
        fleet_offset,
        elapsed,
        SCREEN_WIDTH,
        frame_bin) 

    randomSpawn = random.randint(0,100)
    
    if randomSpawn == 5:
        Alien_bullets.append(ica.Bullet(invaderArray, screen))

    for bullet in Alien_bullets[:]:
        bullet.update(screen)
        
        if bullet.bulletRect.top > SCREEN_HEIGHT:
            Alien_bullets.remove(bullet)

    
    for row in invaderArray.invaders:
        for column in row:
            pass






    

    bullet = player.update(dt)

    if bullet:
        bullet_group.add(bullet)
        
    bullet_group.update(dt)  

    #player.update(dt)           
    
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
        

    for alien_bullet in Alien_bullets[:]:

        for barrier in barriers:

            for block in barrier[:]:

                if alien_bullet.bulletRect.colliderect(block):

                    barrier.remove(block)
                    Alien_bullets.remove(alien_bullet)

                    break

            else:
                continue

            break


    for alien_bullet in Alien_bullets[:]:
        
        if alien_bullet.bulletRect.colliderect(player.rect):
            
            Alien_bullets.remove(alien_bullet)
            player_lives -= 1

            if player_lives <= 0:
                print("GAME OVER!")
                end = True
                
    for player_bullet in bullet_group.sprites():

        hit = False

        for row in invaderArray.invaders:

            for alien in row[:]:

                if player_bullet.rect.colliderect(alien):

                    row.remove(alien)
                    player_bullet.kill()

                    Score += 10
                    print("ALIEN DESTROYED!")
                    print(Score)
                    hit = True
                    break

            if hit:
                break
        
                print("PLAYER HIT!")
    # --- DRAW BORDERS & FLOORS ---
    
    

    # Side black borders & road outline
   
    #pygame.draw.rect(screen, (0, 0, 0), (0, 0, 100, (SCREEN_HEIGHT)), 0)
    #pygame.draw.rect(screen, (0, 0, 0), (1180, 0, 100, (SCREEN_HEIGHT)), 0)
    screen.blit(floor_img, (0, 970))

    score_text = font.render(f"SCORE: {Score}", True, (255,255,255))
    screen.blit(score_text, (30,20))

    lives_text = font.render(f"LIVES: {player_lives}", True, (255,255,255))
    screen.blit(lives_text, (SCREEN_WIDTH - 200, 20))

    
    for barrier in barriers:
        for block in barrier:
            pygame.draw.rect(screen, GREEN, block)
            
   
    # Update Display
    pygame.display.update()
    pygame.display.flip()
    
    
        
pygame.quit()
sys.exit()





