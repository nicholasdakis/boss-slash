from enemy import Enemy
import math

class Bat(Enemy):
    def __init__(self, x, y, speed=3.5, health=5):
        super().__init__(x, y, speed, health, size=(35, 25), color=(150, 60, 200))
        self.start_x = x
        self.time = 0

    def update(self):
        super().update()
        self.time += 0.05
        self.rect.x = self.start_x + math.sin(self.time) * 50