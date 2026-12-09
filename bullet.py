import pygame

class Bullet:
    def __init__ (self,x,y,speed=550):
        self.image=pygame.Surface((5,10))
        self.image.fill((255,255,0))
        self.rect = self.image.get_rect(center=(x, y))
        self.speed=speed

    def update(self, dt):
        self.rect.y-=self.speed * dt # move bullet upward

    def draw(self,screen):
        screen.blit(self.image,self.rect)

    def off_screen(self,height_of_screen):
        return self.rect.bottom<0 # if bullet is off screen, remove it
