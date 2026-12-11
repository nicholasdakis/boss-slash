import pygame
from entity import Entity

class Pickup(Entity):
    def __init__(self, x, y, icon_font, icon, color):
        super().__init__(x, y)
        self.image = icon_font.render(icon, True, color)


class CoinPickup(Pickup):
    def __init__(self, x, y, icon_font):
        super().__init__(x, y, icon_font, "\uf51e", (255, 215, 0))


class HealthPickup(Pickup):
    def __init__(self, x, y, icon_font):
        super().__init__(x, y, icon_font, "\uf004", (255, 50, 80))