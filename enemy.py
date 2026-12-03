import pygame
from entity import Entity

class Enemy(Entity):
    def __init__ (self,x,y,speed=1.5,health=25):
        super().__init__(x, y, speed)
        self.health = health

    def took_damage(self,amount):
        self.health-=amount

    def is_dead(self):
        return self.health<=0