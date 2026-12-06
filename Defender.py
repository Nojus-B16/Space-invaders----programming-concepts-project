import pygame
import sys

class Defender(pygame.sprite.Sprite):
    def __init__(self, screen_width, screen_height):
        super().__init__()
        self.screen_width = screen_width

        self.image = pygame.image.load("player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (118,118))
        self.rect = self.image.get_rect(midbottom=(screen_width // 2 , screen_height - 20))
                
        self.speed = 200
        self.ready_to_shoot = True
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

        if keys[pygame.K_SPACE] or keys[pygame.K_w] and self.ready_to_shoot:
             self.ready_to_shoot = False
             self.last_bullet = pygame.time.get_ticks()

             return Bullet(
                 self.rect.centerx,
                 self.rect.top
            )
            
        
        
        if keys[pygame.K_ESCAPE]:
            pygame.quit()
            sys.exit()

        return None


    def player_boundary(self):
        if self.rect.left < 75:
            self.rect.left = 0 + 75
            self.pos_x = self.rect.x
            
        if self.rect.right > self.screen_width - 75:
            self.rect.right = self.screen_width - 75
            self.pos_x = self.rect.x

    def recharge_cooldown(self):
        if not self.ready_to_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.last_bullet >= self.cooldown:
                self.ready_to_shoot = True

    def shoot(self):
        if self.ready_to_shoot:

            self.ready_to_shoot = False
            self.last_bullet = pygame.time.get_ticks()

            return Bullet(
                self.rect.centerx,
                self.rect.top
            )
        return None


    def update(self, dt):
        self.get_input(dt)
        self.player_boundary()
        self.recharge_cooldown()
       




class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 15))
        self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect(center=(x, y))
        self.mask = pygame.mask.from_surface(self.image)
        self.speed = 600 
        

    def check_collision(self,other_sprite):
        return self.rect.colliderect(other_sprite.rect)

        
    def update(self, dt):
        self.rect.y -= self.speed * dt
        if self.rect.bottom < 0:
            self.kill()
