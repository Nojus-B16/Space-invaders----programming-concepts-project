import pygame as pg 
import invader_code_array_remake as ica
import random

#======================================================PYGAME ADMIN
WIDTH = 1280 
HEIGHT = 950 #1000
FPS = 60

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption("Spece Invaders Alien Testing")
clock = pg.time.Clock()

screen.fill((10, 12, 24))
 
#======================================================PLAYER STUFF, NOT MY PROBLEM
player_rect = pg.Rect(0, 0, 35, 30)
player_rect.midbottom = (WIDTH // 2, HEIGHT - 30)
player_x = float(player_rect.x)
player_speed = 300

#======================================================INVADER CREATION: 
invaderArray = ica.alien_type(5, 11, screen) #, WIDTH, HEIGHT, screen
#print(invaderArray)

fleet_direction = 1
fleet_speed = 5
fleet_drop = 18
fleet_offset = 1
frame_bin = 0

#====================================================== WHILE GAME RUNNING ... IDK WHAT ELAPSED MEANS
running = True
elapsed = 0.0
#lastAnim = 1
#lastDown = 1

#====================================================== MAIN GAME LOOP START:
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    
    elapsed = clock.tick(FPS) / 100
    #cooldown = 5
    
    fleet_direction = ica.update_fleet(
        screen,
        invaderArray,
        fleet_direction,
        fleet_speed,
        fleet_drop,
        fleet_offset,
        elapsed,
        WIDTH,
        frame_bin) 

    randomSpawn = random.randint(0,100)
    
    if randomSpawn == 5:
        bullet = ica.Bullet(invaderArray,screen)

    for row in invaderArray.invaders:
        for column in row:
            pass
                #print("CHECK COLLISION NEXT")
                #ica.Collide(column,bullet)
    #print("Direction - ",runStill)
    
    
    #================================================== MORE PLAYER STUFF, ALSO NOT MY PROBLEM
    keys = pg.key.get_pressed()
    player_direction = 0
    
    if keys[pg.K_LEFT]:
        player_direction -= 1
    if keys[pg.K_RIGHT]:
        player_direction += 1
    
    player_x += player_direction * player_speed * elapsed
    player_x = max(0, min(player_x, WIDTH - player_rect.width))
    player_rect.x = round(player_x)

    pg.draw.rect(screen, (80, 220, 140), player_rect)
    
    #==================================================ADMIN STUFF THAT I DONT UNDERSTAND FULLY
    pg.display.update()
    pg.display.flip()

    screen.fill((10, 12, 24))

pg.quit()


