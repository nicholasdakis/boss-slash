import pygame

class Entity:
    def __init__(self, x, y, speed=150):
        self.image = pygame.Surface((40,30))
        self.image.fill((200,50,50))
        self.rect = self.image.get_rect(topleft=(x,y))
        self.speed = speed
        self.y = float(self.rect.y)

    def update(self, dt):
        self.y += self.speed * dt
        self.rect.y = round(self.y)

    def draw(self,screen):
        screen.blit(self.image,self.rect)

    def off_screen(self,screen_size):
        screen_width,screen_height=screen_size
        return self.rect.top > screen_height