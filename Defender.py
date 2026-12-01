class Defender(pygame.sprite.Sprite):
    def __init__(self, screen_width, screen_height):
        super().__init__()
        self.screen_width = screen_width

        self.image = pygame.image.load("player.png").convert_alpha()

        self.rect = self.image.get_rect(midbottom=(screen_width // 2, screen_height - 20))
                
        self.speed = 265
        self.ready_to_shoot = True
        self.cooldown = 850
        self.last_bullet = 0
        

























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
