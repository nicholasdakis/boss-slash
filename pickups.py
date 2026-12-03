import pygame
from entity import Entity

class Pickup(Entity):
    def __init__(self, x, y, image_path):
        super().__init__(x, y)
        self.image = pygame.image.load(image_path).convert_alpha() # pickup image

class CoinPickup(Pickup):
    def __init__(self, x, y):
        super().__init__(x, y, "images/coin_pickup_texture.png")

class HealthPickup(Pickup):
    def __init__(self,x,y):
        super().__init__(x,y,"images/health_pickup_texture.png")