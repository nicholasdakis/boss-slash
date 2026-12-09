from enemy import Enemy
import math

class Bat(Enemy):
    def __init__(self, x, y, speed=80, health=5):
        super().__init__(x, y, speed, health, size=(35, 25), color=(150, 60, 200))
        self.start_x = float(x)
        self.x = float(x)
        self.time = 0

    def update(self, dt):
        super().update(dt)
        self.time += 3 * dt
        self.x = self.start_x + math.sin(self.time) * 50
        self.rect.x = round(self.x)