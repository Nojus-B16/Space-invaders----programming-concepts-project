from Defender import Defender
import pygame
import sys
import invader_code_array_remake as ica
import random

pygame.init()
#==========================================Game seetings and variables
SCREEN_HEIGHT = 1000
SCREEN_WIDTH = 1280
FPS = 120
clock = pygame.time.Clock()
dt = clock.tick(FPS) / 1000
running = True
elapsed = dt
player_lives = 3
Score = 0
level = 1
High_score = 0
GREEN = (0, 255, 0)
pygame.font.init()
font = pygame.font.Font(None, 40)
end = False
alien_shoot_timer = 0
alien_shoot_delay = 4.0
base_fleet_speed = 50

#==================================================================create game window 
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
#===========================================Creates Barriers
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

#============================================================Reset function
def reset_game():
    global player_lives, Score, end, level
    global invaderArray, player, bullet_group, Alien_bullets
    global fleet_direction, fleet_speed, fleet_drop
    global alien_shoot_timer, alien_shoot_delay
    
    player_lives = 3
    Score = 0
    level = 1
    alien_shoot_timer = 0
    alien_shoot_delay = 4.0
    
    end = False
    
    player = Defender(SCREEN_WIDTH, SCREEN_HEIGHT)

    bullet_group.empty()
    Alien_bullets.clear()
    invaderArray = ica.alien_type(5,11,screen)
    ica.Bullet.bullet_speed = 2
    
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

#================================================================level system
def next_level():
    global invaderArray, level, fleet_speed, fleet_direction
    global alien_shoot_timer, alien_shoot_delay
    
    level += 1

    invaderArray = ica.alien_type(5, 11, screen)

    fleet_direction = 1

    fleet_speed = base_fleet_speed

    alien_shoot_delay = max(0.4, alien_shoot_delay - 0.2)
    alien_shoot_timer = 0
    
    ica.Bullet.bullet_speed += 0.2


#===============================================================================Load game image and backup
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
    #player_img = pygame.Surface((91, 91), pygame.SRCALPHA)      player not working currently
    pygame.draw.polygon(player_img, (0, 255, 0), [(45, 0), (0, 91), (91, 91)])
    
    
    
    # Fallback floor if image fails to load
    floor_img = pygame.Surface((1080, 40))
    floor_img.fill((173, 98, 66))





#=============================================================================MAIN GAME LOOP
while running:
#=============================================================================GAME OVER screen
    if end:
        screen.blit(bg_image, (0, 0))
        #creates text
        end_text = font.render("GAME OVER!", True, (255, 0, 0))
        restart_text = font.render("PRESS R TO RESTART", True ,(255,255,255))
        quit_text = font.render("PRESS ESC TO QUIT", True, (255,255,255))
        high_score_text = font.render(f"HIGH SCORE: {High_score}", True, (255,255,0))
        

        #displays text on screen
        screen.blit(end_text, (SCREEN_WIDTH // 2 - 100, 460))
        screen.blit(restart_text, (640 - 150, 540))
        screen.blit(quit_text, (640 - 150, 620))
        screen.blit(high_score_text, (640 - 100, 300))
        #update display
        pygame.display.flip()
        
        #checks player input
        for event in pygame.event.get():
            #window closed
            if event.type == pygame.QUIT:
                running = False
            #check keyboard input
            if event.type == pygame.KEYDOWN:
                #reset key and escape key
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
    #time per frame rate
    dt = clock.tick(FPS) / 1000
    elapsed = dt

    screen.blit(bg_image, (0,0))
#===============================================Alien Fleet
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
#============================================================Checks if alien reaches blocks, if yes end game screen
    for row in invaderArray.invaders:

        for alien in row:

            for barrier in barriers:

                for block in barrier:

                    if alien.colliderect(block):
                        print("ALIENS REACHED THE BARRIERS!")
                        end = True
                        break
                
                if end:
                    break

            if end:
                break

        if end:
            break
#================skips rest if game ended
    if end:
        continue


#==============================================================Alien shooting system  
#======cooldowns
    alien_shoot_timer += dt

    if alien_shoot_timer >= alien_shoot_delay:

        Alien_bullets.append(ica.Bullet(invaderArray, screen))

        alien_shoot_timer = 0
        
#==Loops through a copy of alien bullet list
    for bullet in Alien_bullets[:]:
        bullet.update(screen)
        
        if bullet.bulletRect.top > SCREEN_HEIGHT:
            Alien_bullets.remove(bullet)

#==== empty alien loop not sure if it works
    for row in invaderArray.invaders:
        for column in row:
            pass






    
#===================================Player bullets
    bullet = player.update(dt)

    if bullet:
        bullet_group.add(bullet)
        
    bullet_group.update(dt)  

    #player.update(dt)           
    
    screen.blit(player.image, player.rect)
    bullet_group.draw(screen)
    
    #bullet_group.update(dt)
    
#==============================================Bullet collisions with blocks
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
        
#=============================================Alien bullet collision with blocks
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

#==============================================================Alien collision with player
    for alien_bullet in Alien_bullets[:]:
        
        if alien_bullet.bulletRect.colliderect(player.rect):
            
            Alien_bullets.remove(alien_bullet)
            player_lives -= 1

            if player_lives <= 0:
                print("GAME OVER!")
                end = True
#=======================================================Player kills alien with scoring                 
    for player_bullet in bullet_group.sprites():

        hit = False

        for row in invaderArray.invaders:

            for alien in row[:]:

                if player_bullet.rect.colliderect(alien):

                    row.remove(alien)
                    player_bullet.kill()

                    Score += 10
                    #increases fleet speed with less enemies
                    aliens_remaining = sum(len(row) for row in invaderArray.invaders)

                    fleet_speed = base_fleet_speed + (55 - aliens_remaining) * 1.5


                    
                    if Score > High_score:
                        High_score = Score
                        
                    print("ALIEN DESTROYED!")
                    print(Score)
                    hit = True
                    break

            if hit:
                break
        
                print("PLAYER HIT!")

#=====================================================================checks if aliens remain then next level
    aliens_remaining = sum(len(row) for row in invaderArray.invaders)

    if aliens_remaining == 0:
        next_level()

    # --- DRAW BORDERS & FLOORS & barriers---
    
    #pygame.draw.rect(screen, (0, 0, 0), (0, 0, 100, (SCREEN_HEIGHT)), 0)
    #pygame.draw.rect(screen, (0, 0, 0), (1180, 0, 100, (SCREEN_HEIGHT)), 0)
    screen.blit(floor_img, (0, 970))

    score_text = font.render(f"SCORE: {Score}", True, (255,255,255))
    screen.blit(score_text, (30,20))

    high_score_text = font.render(f"HIGH SCORE: {High_score}", True, (255,255,255))
    screen.blit(high_score_text, (30,940))
    
    lives_text = font.render(f"LIVES: {player_lives}", True, (255,255,255))
    screen.blit(lives_text, (SCREEN_WIDTH - 200, 940))

    level_text = font.render(f"LEVEL: {level}", True, (255,255,255))
    screen.blit(level_text, (640,15))
    
    for barrier in barriers:
        for block in barrier:
            pygame.draw.rect(screen, GREEN, block)
            
   
    # Update Display
    pygame.display.update()
    pygame.display.flip()
    
    
        
pygame.quit()
sys.exit()





