from enemy import Enemy

class Giant(Enemy):
    def __init__(self, x, y, speed=0.7, health=100):
        super().__init__(x, y, speed, health, size=(65, 65), color=(100, 80, 60))