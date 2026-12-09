
import sys
import random

import pygame

from player import Player
from pickups import CoinPickup, HealthPickup
from data_manager import DataManager
from shop import Shop
from slime import Slime
from bat import Bat
from giant import Giant
from event_handler import handle_events

class Main:
    def __init__ (self):
        pygame.init() # constructor
        size = 1280, 720
        self.screen = pygame.display.set_mode(size,pygame.RESIZABLE)
        self.clock = pygame.time.Clock() # controls frame rate
        self.fps=0
        self.font = pygame.font.Font(None, 28)
        self.damage_popups = []
        self.state="mainmenu"
        # add the background image for the main menu
        self.background_image=pygame.image.load(f"images/mainMenuBG.png").convert_alpha()
        #load menu theme indefinitely
        pygame.mixer.music.load("audios/menu_theme.wav")
        pygame.mixer.music.play(-1)
        # load sounds
        self.sound_hover = pygame.mixer.Sound("audios/button_hover.wav")
        self.sound_click = pygame.mixer.Sound("audios/button_click.wav")
        self.sound_enemy_death = pygame.mixer.Sound("audios/enemy_death.wav")
        self.sound_coin_pickup = pygame.mixer.Sound("audios/coin_pickup.wav")
        self.sound_heart_pickup = pygame.mixer.Sound("audios/heart_pickup.wav")
        # create the buttons on the main menu
        self.play_button_rect = None
        self.settings_button_rect = None
        self.credits_button_rect = None
        self.achievements_button_rect = None
        # load player
        self.player = None
        # load hover button
        self.hovered_button = None
        # load game data manager
        self.data_manager = DataManager()
        # pickups (dropped from enemies)
        self.coins=[]
        self.hearts=[]
        # enemies
        self.enemies=[]
        self.enemy_spawn_delay=random.randint(3000,3500) # spawn delay of enemies is between 3 and 3.5 seconds
        self.last_enemy_spawn_time=pygame.time.get_ticks()

    def run(self):
        running=True
        while running:
            dt = self.clock.tick(self.fps) / 1000

            events = pygame.event.get()
            running = handle_events(self, events)
            if not running:
                break

            #update player every frame
            if self.state=="play" and self.player:
                self.update_play(dt)

            if self.state == "shop":
                self.update_shop(events)
            # show appropriate screen based on game scene:
            self.show_screen()
            
            pygame.display.set_caption(f"Boss Slash - {self.clock.get_fps():.2f} FPS") # caption (currently shows fps also)
            pygame.display.flip() # update display

    def update_play(self, dt):
        self.player.update(dt)
        # if player dies, save coin amount and go to shop
        if self.player.player_died():
            self.state="shop"
            pygame.mixer.music.stop() # stop menu theme
            pygame.mixer.music.load("audios/shop_theme.wav")
            pygame.mixer.music.play(-1)
        else:
            # update damage popups
            for popup in self.damage_popups[:]:
                popup["pos"].y -= 50 * dt
                popup["timer"] -= dt
                if popup["timer"] <= 0:
                    self.damage_popups.remove(popup)
            # spawn enemies
            current_time=pygame.time.get_ticks()
            if current_time-self.last_enemy_spawn_time>self.enemy_spawn_delay:
                screen_w, _ = self.screen.get_size() # height not needed
                enemy_x = random.randint(0, screen_w - 40)  # enemy width=40
                enemy_type = random.choice([Slime, Bat, Giant])
                enemy = enemy_type(enemy_x, -30) # spawn above screen
                self.enemies.append(enemy)
                self.last_enemy_spawn_time = current_time
                self.enemy_spawn_delay = random.randint(3000, 3500)  # reset delay
            # update enemies
            for enemy in self.enemies[:]:
                enemy.update(dt)

                if enemy.off_screen(self.screen.get_size()): # if enemy is off screen before player kills, player loses health
                    self.player.player_took_damage(10)
                    self.enemies.remove(enemy)
            # update coins
            for coin in self.coins[:]:
                coin.update(dt)

                if coin.off_screen(self.screen.get_size()): # coin inherits enemy, so uses same logic
                    self.coins.remove(coin)
            # update hearts
            for heart in self.hearts[:]:
                heart.update(dt)

                if heart.off_screen(self.screen.get_size()):
                    self.hearts.remove(heart)

            # updates / checks
            self.update_bullets_and_enemies()
            self.player.check_player_and_enemy_collide(self.enemies) # check if the enemy and player are touching
            self.check_coin_pickup() # check if player and a coin are touching
            self.check_heart_pickup()

    def update_shop(self, events):
        self.shop.update(events)

    def show_screen(self):
        if self.state=="mainmenu":
            self.draw_mainmenu()
        elif self.state=="play":
            self.draw_play()
        elif self.state=="pausemenu":
            self.draw_pausemenu()
        elif self.state=="settings":
            self.draw_settings()
        elif self.state=="achievements":
            self.draw_achievements()
        elif self.state=="credits":
            self.draw_credits()
        elif self.state == "shop": # shop is handled in its own class
            self.shop.draw()
        
    def draw_mainmenu(self):
        self.update_mainmenu_buttons() # dynamically update menu button hitboxes
        # scale the image appropriately
        scaled_image = pygame.transform.scale(self.background_image, (self.screen.get_width(), self.screen.get_height())) # scale image based on user's window
        self.screen.blit(scaled_image,(0,0))

    def draw_play(self):
        self.screen.fill((50,50,50))
        if self.player:
            self.screen.blit(self.player.image,self.player.rect)
            # draw bullets
            for bullet in self.player.bullets:
                bullet.draw(self.screen)
            # draw enemies
            for enemy in self.enemies:
                enemy.draw(self.screen)
            # draw coin pickups
            for coin in self.coins:
                coin.draw(self.screen)
            # draw health pickups
            for heart in self.hearts:
                heart.draw(self.screen)
            # draw damage popups
            for popup in self.damage_popups:
                self.screen.blit(popup["surf"], popup["pos"])
            # below are drawn last to appear on top
            self.draw_player_health() #hp bar
            self.draw_player_coins() # coins bar

    def draw_settings(self):
        self.screen.fill((50,50,50))

    def draw_credits(self):
        self.screen.fill((50,50,50))

    def draw_achievements(self):
        self.screen.fill((50,50,50))

    def draw_pausemenu(self):
        self.screen.fill((20,60,20))

    def update_mainmenu_buttons(self):
        # size of each button's hitbox
        screen_w, screen_h = self.screen.get_size()
        play_width = int(screen_w * 0.26)
        settings_width = int(screen_w * 0.45)
        credits_width = int(screen_w * 0.45)
        achievements_width = int(screen_w * 0.75)
        button_height = int(screen_h * 0.12) # all have same height
        # position of each button as fractions of the width and height
        play_x = int(screen_w * 0.36)
        play_y = int(screen_h * 0.26)
        # add gaps between each button and manually align positions on screen
        settings_x = play_x-110
        settings_y = play_y + button_height + 20
        credits_x = play_x-110
        credits_y = settings_y + button_height + 20
        achievements_x = play_x-310
        achievements_y = credits_y + button_height + 30 # 25 instead of 20 to cover all the text
        # add the hitboxes
        self.play_button_rect = pygame.Rect(play_x, play_y, play_width, button_height)
        self.settings_button_rect = pygame.Rect(settings_x, settings_y, settings_width, button_height)
        self.credits_button_rect = pygame.Rect(credits_x, credits_y, credits_width, button_height)
        self.achievements_button_rect = pygame.Rect(achievements_x, achievements_y, achievements_width, button_height)

    def draw_player_health(self):
        if self.player:
            x,y=20,20 # health in top left corner
            health_width,health_height=100,20
            ratio=self.player.current_health / self.player.max_health
            pygame.draw.rect(self.screen, (50, 50, 50), (x, y, health_width, health_height))
            pygame.draw.rect(self.screen, (255, 0, 0), (x, y, int(health_width * ratio), health_height))
            pygame.draw.rect(self.screen, (255, 255, 255), (x, y, health_width, health_height), 2) # health border
            font = pygame.font.Font(None, 20)
            health_text = font.render(f"{self.player.current_health}", True, (255, 255, 255))
            self.screen.blit(health_text, (x + 36, y + 4))

    def draw_player_coins(self):
        if self.player:
            x,y=20,50 # coins under health bar
            font = pygame.font.SysFont(None, 18)
            text = font.render(f"Coins: {self.data_manager.data['coins']}", True, (255, 215, 0))
            self.screen.blit(text, (x,y))



    def buttons_ready(self):
        return (
            self.play_button_rect is not None and
            self.settings_button_rect is not None and
            self.credits_button_rect is not None and
            self.achievements_button_rect is not None
        )
        
    def reposition_player_x(self,before_width,before_height,after_width,after_height): # make sure the player stays in the correct relative x position after the window is resized
        if self.player:
            if before_width!=0:
                relative_x=self.player.rect.centerx / before_width
            else:
                relative_x=0.5 # default to center otherwise
            new_center=int(relative_x * after_width)
            # make sure the player stays 20 pixels above the bottom, while maintaining the correct x
            new_midbottom=(new_center,after_height-20)
            self.player.rect.midbottom=new_midbottom

    def update_bullets_and_enemies(self):
        for bullet in self.player.bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.rect.colliderect(enemy.rect): # if a bullet hits an enemy
                    self.handle_enemy_damage(enemy, bullet)
                    break # bullet should only hit one enemy each


    def show_damage(self, enemy):
        amount = self.player.damage_dealt
        remaining_health = enemy.health
        color = "red" if remaining_health / enemy.max_health < 0.5 else "white"
        surf = self.font.render(f"-{amount}", True, color)

        # Near the top-center of the enemy, with slight horizontal jitter
        pos = pygame.Vector2(
            enemy.rect.centerx - surf.get_width() / 2 + random.randint(-8, 8),
            enemy.rect.top - 10,
        )

        self.damage_popups.append({
            "surf": surf,
            "pos": pos,
            "timer": 0.7,
        })

    def handle_enemy_damage(self, enemy, bullet):
        self.player.bullets.remove(bullet)
        enemy.took_damage(self.player.damage_dealt)
        self.show_damage(enemy)

        if enemy.is_dead():
            self.handle_enemy_death(enemy)

    def check_coin_pickup(self): # checks if the player collided with an on-screen coin
        for coin in self.coins[:]:
            if self.player.rect.colliderect(coin.rect):
                self.data_manager.store_flat_value("coins", self.data_manager.data["coins"] + 1)
                self.sound_coin_pickup.play()
                self.coins.remove(coin)

    def check_heart_pickup(self): # checks if the player collided with an on-screen heart
        for heart in self.hearts[:]:
            if self.player.rect.colliderect(heart.rect):
                if (self.player.current_health+5>=self.player.max_health):
                    self.player.current_health = self.player.max_health
                else:
                    self.player.current_health+=5
                self.sound_heart_pickup.play()
                self.hearts.remove(heart)

    def try_generate_pickup(self, enemy):
        if (random.random()<0.25): # 25% chance for enemy to drop coin on death
            coin=CoinPickup(enemy.rect.x,enemy.rect.y)
            self.coins.append(coin)
        elif random.random()<0.25: # chance to drop health if a coin does not drop
            heart=HealthPickup(enemy.rect.x,enemy.rect.y)
            self.hearts.append(heart)

    def handle_enemy_death(self, enemy):
        self.sound_enemy_death.play()
        self.enemies.remove(enemy)
        self.try_generate_pickup(enemy)

    def reset_game(self):
        screen_w, screen_h = self.screen.get_size()
        # load the stored upgrades
        upgrades = {key: value for key, value in self.data_manager.data["upgrade_levels"].items()}

        self.player = Player(screen_w // 2, screen_h - 20,upgrades=upgrades) # reset player position
        self.shop = Shop(self.screen,self.data_manager)
        self.enemies = [] # clear enemies
        self.coins = [] # clear coins
        self.hearts = [] # clear hearts
        self.last_enemy_spawn_time = pygame.time.get_ticks()
        self.enemy_spawn_delay = random.randint(3000, 3500)

if __name__=="__main__":
    game=Main()
    game.run()
    pygame.quit()
    sys.exit()