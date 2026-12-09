from enemy import Enemy

class Slime(Enemy):
    def __init__(self, x, y, speed=100, health=30):
        super().__init__(x, y, speed, health, size=(40, 30), color=(50, 200, 50))