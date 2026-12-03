import pygame

class Button: # buttons in the shop
    def __init__(self,rect,text,font,button_clicked):
        self.rect=pygame.Rect(rect)
        self.text=text
        self.font=font
        self.button_clicked=button_clicked
        self.color=(70,70,70)
        self.hovering_color=(100,100,100) # lighter tone when hovering on a button

    def draw(self,surface):
        position=pygame.mouse.get_pos()
        if self.rect.collidepoint(position):
            color=self.hovering_color
        else:
            color=self.color
        pygame.draw.rect(surface,color,self.rect)
        text_surface=self.font.render(self.text,True,(255,255,255))
        text_rect=text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface,text_rect)

    def check_if_clicking(self,position):
        if self.rect.collidepoint(position):
            self.button_clicked()

class Shop:
    def __init__(self,screen,data_manager):
        self.screen=screen
        self.data_manager=data_manager
        self.sound_error = pygame.mixer.Sound("audios/error_sfx.wav")
        self.font=pygame.font.Font(None,30)
        self.max_level=10
        self.upgrade_cost=10
        # upgrades
        self.fire_rate_level=0
        self.damage_level = 0
        self.vitality_level = 0
        self.speed_level = 0
        self.create_buttons()
        self.load_upgrades()

    def get_roman(self, n):
        romans = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
        return romans[n-1] if 1 <= n <= 10 else str(n)

    def get_upgrade_text(self, name, level):
        if level >= self.max_level:
            return f"{name} Level Max"
        else:
            next_level=level+1
            return f"{name} {self.get_roman(next_level)} - ${self.upgrade_cost}"

    def buy_upgrade(self, upgrade_name):
        level_attr = f"{upgrade_name}_level"
        current_level = getattr(self, level_attr)
        if current_level >= self.max_level:
            return
        coins = self.data_manager.data.get("coins", 0) # load stored coins
        if coins >= self.upgrade_cost:
            coins -= self.upgrade_cost
            self.data_manager.data["coins"] = coins # update stored coins
            setattr(self, level_attr, current_level + 1)
            # update button text
            button_attr = f"{upgrade_name}_button"
            button = getattr(self, button_attr)
            button.text = self.get_upgrade_text(upgrade_name.replace("_", " ").title(), current_level + 1)
            # update json file
            self.data_manager.store_nested_value("upgrade_levels", upgrade_name, current_level + 1)
        else: # not enough coins to upgrade
            self.sound_error.play()
    
    def load_upgrades(self):
        for upgrade_name in self.data_manager.data["upgrade_levels"]:
            level = self.data_manager.data["upgrade_levels"][upgrade_name]
            setattr(self, f"{upgrade_name}_level", level)
            button = getattr(self, f"{upgrade_name}_button")
            button.text = self.get_upgrade_text(upgrade_name.replace("_", " ").title(), level)

    def update(self, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: # check if the player clicks an upgrade
                for button in self.buttons:
                    button.check_if_clicking(event.pos)

    def create_buttons(self):
        button_w = 220
        button_h = 40
        spacing = 10
        start_x = 50
        start_y = 100

        self.fire_rate_button = Button(
            (start_x, start_y, button_w, button_h),
            self.get_upgrade_text("Fire Rate", self.fire_rate_level),
            self.font,
            lambda: self.buy_upgrade("fire_rate")
        )

        self.damage_button = Button(
            (start_x, start_y + (button_h + spacing), button_w, button_h),
            self.get_upgrade_text("Damage", self.damage_level),
            self.font,
            lambda: self.buy_upgrade("damage")
        )

        self.vitality_button = Button(
            (start_x, start_y + 2 * (button_h + spacing), button_w, button_h),
            self.get_upgrade_text("Vitality", self.vitality_level),
            self.font,
            lambda: self.buy_upgrade("vitality")
        )

        self.speed_button = Button(
            (start_x, start_y + 3 * (button_h + spacing), button_w, button_h),
            self.get_upgrade_text("Speed", self.speed_level),
            self.font,
            lambda: self.buy_upgrade("speed")
        )

        self.buttons = [
            self.fire_rate_button,
            self.damage_button,
            self.vitality_button,
            self.speed_button
        ]

    def draw(self):
        self.screen.fill((30, 30, 30))
        money = self.data_manager.data.get("coins", 0)
        money_text = self.font.render(f"Money: ${money}", True, (255, 255, 255))
        self.screen.blit(money_text, (50, 50))
        for button in self.buttons:
            button.draw(self.screen)