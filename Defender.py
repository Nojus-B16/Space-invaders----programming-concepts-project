import pygame
import sys

class Defender(pygame.sprite.Sprite):
    def __init__(self, screen_width, screen_height):
        super().__init__()
        self.screen_width = screen_width

        self.image = pygame.image.load("player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (118,118))
        self.rect = self.image.get_rect(midbottom=(screen_width // 2 , screen_height - 20))
                
        self.speed = 450
        self.cooldown = 850
        self.last_bullet = 0
        self.pos_x = float(self.rect.x)
        
    def get_input(self, dt):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.pos_x -= self.speed * dt
            
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: 
            self.pos_x += self.speed * dt

        self.rect.x = int(self.pos_x)

        if keys[pygame.K_SPACE]:
             return self.shoot()
        
        
        if keys[pygame.K_ESCAPE]:
            pygame.quit()
            sys.exit()

        return None


    def player_boundary(self):
        if self.rect.left < 0 - 20:
            self.rect.left = 0 - 20
            self.pos_x = self.rect.x
            
        if self.rect.right > self.screen_width + 20 :
            self.rect.right = self.screen_width + 20 
            self.pos_x = self.rect.x

   

    def shoot(self):

        current_time = pygame.time.get_ticks()
        
        if current_time - self.last_bullet >= self.cooldown:

            self.last_bullet = current_time
            
            return Bullet(
                self.rect.centerx,
                self.rect.top
            )
        return None


    def update(self, dt):
        bullet = self.get_input(dt)
        self.player_boundary()
        
       
        return bullet



class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 15))
        self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = pygame.mask.from_surface(self.image)
        self.speed = 750
        

    def check_collision(self,other_sprite):
        self.collision = False
        if self.rect.colliderect(other_sprite):
            self.collision = True
            return True
        else:
            return False
        
        return self.rect.colliderect(other_sprite.rect)

        
    def update(self, dt):
        self.rect.y -= self.speed * dt
        if self.rect.bottom < 0:
            self.kill()
