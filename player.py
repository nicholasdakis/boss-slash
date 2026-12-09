import pygame
from bullet import Bullet

class Player:
    def __init__(self, x, y, speed=450, base_health=100, damage_dealt=12.5, upgrades=None):
        self.upgrades=upgrades or {}
        # placeholder player
        self.image = pygame.Surface((50,30))
        self.image.fill((50,30,30)) # player visual
        self.rect=self.image.get_rect(midbottom=(x,y)) # player hitbox
        self.x = float(self.rect.x)
        # bullets / firing
        self.bullets=[] # holds active bullets
        self.last_fire_time=0
        # the upgradeable perks: default + the effect of the purchased upgrades, if any
        fire_rate_level = self.upgrades.get("fire_rate", 0)
        damage_level = self.upgrades.get("damage", 0)
        vitality_level = self.upgrades.get("vitality", 0)
        speed_level = self.upgrades.get("speed", 0)
        fire_rate = 1 + 0.2 * fire_rate_level
        self.damage_dealt = damage_dealt + 2 * damage_level
        self.max_health = base_health + 5 * vitality_level
        self.speed = speed + 0.5 * speed_level
        self.fire_delay = int(1000 / fire_rate)
        self.current_health = self.max_health

        # player hurt sound
        self.sound_player_hurt = pygame.mixer.Sound("audios/player_hurt.wav")
        # player bullet sound
        self.player_bullet_shot = pygame.mixer.Sound("audios/player_bullet_shot.wav")
        self.player_bullet_shot.set_volume(0.08) # less annoying
        
    def player_took_damage(self,damage_count):
        self.current_health-=damage_count
        self.sound_player_hurt.play()
        if self.current_health<0:
            self.current_health=0

    def player_died(self):
        return self.current_health<=0

    def draw(self,screen):
        screen.blit(self.image,self.rect)

    def update(self, dt):
        keys = pygame.key.get_pressed()  # get all key states
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed * dt
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed * dt
        self.rect.x = round(self.x)

            # stay in screen bounds based on user's window
        if self.rect.right > pygame.display.get_surface().get_width():
            self.rect.right = pygame.display.get_surface().get_width()
            self.x = float(self.rect.x)
        if self.rect.left < 0:
            self.rect.left=0
            self.x = float(self.rect.x)

        # handle firing
        current_time=pygame.time.get_ticks()
        if current_time - self.last_fire_time >= self.fire_delay: # shoot every fire_delay milliseconds
            self.fire()
            self.last_fire_time=current_time
        
        # update bullets
        screen_height=pygame.display.get_surface().get_height()
        for bullet in self.bullets[:]: # slice the list
            bullet.update(dt)
            if bullet.off_screen(screen_height):
                self.bullets.remove(bullet)
            
    def fire(self):
        bullet_x=self.rect.centerx # bullets are shot from the player
        bullet_y=self.rect.top
        self.player_bullet_shot.play() # bullet sfx, one per bullet
        self.bullets.append(Bullet(bullet_x,bullet_y)) # add to list of active bullets

    def check_player_and_enemy_collide(self, enemies):
        for enemy in enemies:
            if self.rect.colliderect(enemy.rect):
                self.player_took_damage(10) # if enemy touches player lose 10 health (fixed amount)
                enemies.remove(enemy)
