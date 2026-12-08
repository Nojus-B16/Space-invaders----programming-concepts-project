import pygame as pg 
from pathlib import Path 
import random
 
ASSET_DIRECTORY = Path(__file__).resolve().parent / "assets"
#WIDTH = 1280
#HEIGHT = 1000
#FPS = 60

pg.init()
#============================================================================== ADMIN BITS ^^^

class alien_type():
    def __init__(self,row,column,screen): #, WIDTH, HEIGHT, FPS
        #================================================================== INVADERS ARRAY MADE HERE
        invaders = []
        self.fleet_x = 0.0
        self.fleet_position = 0.0
        width, height = 70, 40
        gap_x, gap_y = 20, 14
        origin_x, origin_y = 50, 60

        #================================================================== IMAGE LOADING
        self.image1 = [pg.image.load(
             "smaAlien01.png"
            ).convert_alpha(),
            pg.image.load(
             "smaAlien02.png"
            ).convert_alpha()]
            #print("IMAGE1:",image1)
        
        self.image2 = [pg.image.load(
             "medAlien01.png"
            ).convert_alpha(),
            pg.image.load(
             "medAlien02.png"
            ).convert_alpha()]
        
        self.image3 = [pg.image.load(
             "bigAlien01.png"
            ).convert_alpha(),
            pg.image.load(
             "bigAlien02.png"
            ).convert_alpha()]

        #================================================================== CREATES INVADER RECTANGLES (HOPEFULLY INVISIBLE)
        for rowi in range(row):
            #print("ROW =",rowi)
            invaders_row = []
            for coli in range(column):
                #print("COL =",coli)
                #print("I am doing my job -", rowi,coli)
                
                x = origin_x + coli * (width + gap_x)
                y = origin_y + rowi * (height + gap_y)
                #print(x)
                #print(y)
                invaders_row.append(pg.Rect(x, y, width, height)) 
                #================================================================== AWARENESS:
                #print("INVADERS =",invaders)
                #print("COLUMN =",column)
                #print("ROW =",row)
                #print("X =",x)
                #print("Y =",y)
                #================================================================== Probably marginally more efficiant to do if rowi = 0, then for ever invader but hey ho
            for invader_rect in invaders_row: 
                #pg.draw.rect(screen, (46, 200, 167), invader_rect)
                #================================================================== BLITHING IMAGE 1 - Small Alien
                if rowi == 0:
                    for i in range(0,len(self.image1)):
                        #print("IMAGE1["+i+"]:",image1[i])
                        self.image1[i] = pg.transform.scale(self.image1[i], invader_rect.size)
                    screen.blit(self.image1[0],invader_rect)
                #================================================================== BLITHING IMAGE 2 - Medium Alien
                elif rowi == 1 or rowi == 2: 
                    for i in range(0,len(self.image2)):
                        self.image2[i] = pg.transform.scale(self.image2[i], invader_rect.size)
                    screen.blit(self.image2[0],invader_rect)
                #================================================================== BLITHING IMAGE 3 - Big Alien
                elif rowi == 3 or rowi == 4:
                    for i in range(0,len(self.image3)):
                        self.image3[i] = pg.transform.scale(self.image3[i], invader_rect.size)
                    screen.blit(self.image3[0],invader_rect)
            invaders.append(invaders_row)
        self.invaders = invaders


def update_fleet(
        screen,
        invaderX,
        fleet_direction,
        fleet_speed,
        fleet_drop,
        fleet_offset,
        elapsed,
        screen_width,
        frame_bin):
    
    change = fleet_direction * fleet_speed * elapsed ##posOrNeg * speed * something to do with framerate

    invaderX.fleet_position += change

    movement = int(invaderX.fleet_position)
    invaderX.fleet_position -= movement
    
    #print(fleet_direction,"x",fleet_speed,"x",elapsed)
    #print("CHANGE = ",change)

    #print(invaderX[1])
    #=====================================================================Checks for the first and last invaders (leftmost and rightmost)
    alive_invaders = [
        alien
        for row in invaderX.invaders
        for alien in row
    ]

    if not alive_invaders:
        return fleet_driection

    leftx = min(alien.left for alien in alive_invaders)
    rightx = max(alien.right for alien in alive_invaders)
    #print("LEFT =",left) 
    #print("RIGHT =",right) 


     
    #print("LEFT X = ",leftx)
    #print("RIGHT X = ",rightx)
    
    #try:
    #    lastDown = lastDown
    #except:
    #    lastDown = 1
    #    #print("lastDown Manual =",lastDown)

    if leftx + change < 1 or rightx + change > screen_width:
        fleet_direction *= -1
       

        #now = pg.time.get_ticks()
        #print("DownTime (now) = ",now)

    #if now - lastDown <= cooldown:
        for row in invaderX.invaders:
            for collumn in row:
                collumn.y += fleet_drop
                #lastDown = pg.time.get_ticks()
                #print("DroppedNow (lastDown) = ",lastDown)
    else:
        
 
        for row in invaderX.invaders:
            for collumn in row:
                collumn.x += movement
    
    #now = pg.time.get_ticks()
    #if now - lastAnim >= cooldown:
    #    lastAnim = now
    for invader in invaderX.invaders:
        if invader == invaderX.invaders[0]:
            for specific in invader:
                screen.blit(invaderX.image1[frame_bin],specific) #pg.Rect(x, y, width, height)
    #               lastAnim = pg.time.get_ticks()
                if frame_bin <= 0:
                    frame_bin += 1 
                else:
                    frame_bin -= 1
        elif invader == invaderX.invaders[1] or invader == invaderX.invaders[2]: 
            for specific in invader:
                screen.blit(invaderX.image2[frame_bin],specific)
    #               lastAnim = pg.time.get_ticks()
                if frame_bin <= 0:
                    frame_bin += 1 
                else:
                    frame_bin -= 1
        elif invader == invaderX.invaders[3] or invader == invaderX.invaders[4]: 
            for specific in invader:
                screen.blit(invaderX.image3[frame_bin],specific) 
    #               lastAnim = pg.time.get_ticks()
                if frame_bin <= 0:
                    frame_bin += 1 
                else:
                    frame_bin -= 1
    
    return fleet_direction


class Bullet():
    bullet_speed = 2
    def __init__(self,invaderArr,screen):

        
        alive_invaders  = [
            alien
            for row in invaderArr.invaders
            for alien in row
        ]

        if not alive_invaders:
            return

        shooter = random.choice(alive_invaders)

        spawnX = shooter.x + 35
        spawnY = shooter.y + 40
        
       
        
        #print("spawnX =",spawnX)
        #print("spawnY =",spawnY)
        
        bulletRectCreator = pg.Rect((spawnX, spawnY, 10, 15))
        #print("BulletRect =",bulletRectCreator)
        #bulletRectCreator.fill((12,12,12))
        self.bulletRect = bulletRectCreator
        bulletType = random.randint(0,1)
        
        
        if bulletType == 0:
            Bullet.Laser(self,
                         bulletRectCreator,
                         screen)
            speed = 0.005
            #print("Laser Spawned at",randLoc,"...?")
            
        elif bulletType == 1:
            Bullet.Bomb(self,
                        bulletRectCreator,
                        screen)
            speed = 0.001
            #print("Bomb Spawned at",randLoc,"...?")

        
    def Laser(self,
              bulletRect,
              screen):
        self.bulletImage = [pg.image.load(
                     "laser01.png"
                    ).convert_alpha()]
        
       # print("bulletRect = ",bulletRect)
        #print("IMAGE LASER =",self.bulletImage)

        self.bulletImage = pg.transform.scale(self.bulletImage[0], bulletRect.size)
        screen.blit(self.bulletImage,bulletRect)#======================================????
        #print("IMAGE BOMB =",self.bulletImage)
        self.bulletSpeed = Bullet.bullet_speed
        
    def Bomb(self,
             bulletRect,
             screen):
        self.bulletImage = [pg.image.load(
                     "bomb01.png"
                    ).convert_alpha()]
        
        #print("IMAGE BOMB =",self.bulletImage)
        #print("bulletRect = ",bulletRect)

        self.bulletImage = pg.transform.scale(self.bulletImage[0], bulletRect.size)
        screen.blit(self.bulletImage,bulletRect)
        #print("IMAGE BOMB =",self.bulletImage)
        self.bulletSpeed = Bullet.bullet_speed - 0.5

#def bulletUpdate():

    def update(self, screen):
        self.bulletRect.y += self.bulletSpeed

        screen.blit(self.bulletImage, self.bulletRect)
    

class Collide():
    def __init__(self,hitter,hitterWidth,hitting,hittingWidth):
        # if hitter.x is between hitting.x and hitting.x+hitting.width
        if hitter.x < hitting.x and hitter.x > hittingWidth: 
            if hitter.y + hitterWidth < hitting.y + hittingWidth:
                hitter.fill((10, 12, 24))
