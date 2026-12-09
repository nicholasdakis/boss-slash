import pygame
from entity import Entity

class Enemy(Entity):
    def __init__(self, x, y, speed=90, max_health = 25, health=25, size=(40, 30), color=(200, 50, 50)):
        super().__init__(x, y, speed)
        self.image = pygame.Surface(size)
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.max_health = max_health
        self.health = health
        self.hit_flash_timer = 0.0

    def took_damage(self,amount):
        self.health = max(0, self.health-amount)
        self.hit_flash_timer = 0.2

    def update(self, dt):
        super().update(dt)
        if self.hit_flash_timer > 0:
            self.hit_flash_timer = max(0.0, self.hit_flash_timer - dt)

    def draw(self, screen):
        super().draw(screen)
        if self.hit_flash_timer > 0:
            flash_surf = pygame.Surface(self.rect.size, pygame.SRCALPHA)
            flash_surf.fill((255, 255, 255, 75))
            screen.blit(flash_surf, self.rect)

    def is_dead(self):
        return self.health<=0