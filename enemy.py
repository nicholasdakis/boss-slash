import pygame
from entity import Entity

class Enemy(Entity):
    def __init__(self, x, y, speed=1.5, max_health = 25, health=25, size=(40, 30), color=(200, 50, 50)):
        super().__init__(x, y, speed)
        self.image = pygame.Surface(size)
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.max_health = max_health
        self.health = health

    def took_damage(self,amount):
        self.health = max(0, self.health-amount)

    def is_dead(self):
        return self.health==0