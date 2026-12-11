
import pygame
import pygame_gui


class GameButtons:
    def __init__(self, manager):
        self.manager = manager

        self.icon_font = pygame.font.Font("fonts/Font Awesome 7 Free-Solid-900.otf", 28)

        self.icons = {
            "play": "\uf04b",
            "settings": "\uf013",
            "credits": "\uf15c",
            "achievements": "\uf091"
        }

        self.button_width = 400
        self.button_height = 70
        self.gap = 30

        self.play_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(0, 0, self.button_width, self.button_height),
            text="PLAY",
            manager=self.manager
        )

        self.settings_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(0, 0, self.button_width, self.button_height),
            text="SETTINGS",
            manager=self.manager
        )

        self.credits_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(0, 0, self.button_width, self.button_height),
            text="CREDITS",
            manager=self.manager
        )

        self.achievements_button = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect(0, 0, self.button_width, self.button_height),
            text="ACHIEVEMENTS",
            manager=self.manager
        )

        self.reposition(pygame.display.get_surface().get_size())

    def draw_icons(self, screen):
        buttons = [
            (self.play_button, self.icons["play"]),
            (self.settings_button, self.icons["settings"]),
            (self.credits_button, self.icons["credits"]),
            (self.achievements_button, self.icons["achievements"])
        ]

        for button, icon in buttons:
            icon_surface = self.icon_font.render(
                icon, True, (232, 229, 222)
            )

            icon_rect = icon_surface.get_rect(
                midright=(button.rect.centerx - 100, button.rect.centery)
            )

            screen.blit(icon_surface, icon_rect)

    def reposition(self, screen_size):
        screen_width, screen_height = screen_size

        button_x = (screen_width - self.button_width) // 2

        total_height = (
            self.button_height * 4 + self.gap * 3
        )

        start_y = (screen_height - total_height) // 2

        buttons = [
            self.play_button,
            self.settings_button,
            self.credits_button,
            self.achievements_button
        ]

        for i, button in enumerate(buttons):
            button.set_relative_position((
                button_x,
                start_y + i * (self.button_height + self.gap)
            ))