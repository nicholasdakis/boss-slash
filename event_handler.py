
import pygame


def handle_events(game, events):
    running = True

    for event in events:

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.VIDEORESIZE:
            # make sure the player stays at the bottom of the screen after the user resizes the window
            before_width, before_height = game.screen.get_size()
            game.screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            after_width, after_height = event.w, event.h

            if game.state == "play" and game.player:
                game.reposition_player_x(before_width, before_height, after_width, after_height)

        elif event.type == pygame.KEYDOWN:
            # escape goes to main menu, except in play it goes to pause menu, and pause menu goes to main menu or back to play
            if event.key == pygame.K_ESCAPE:
                if game.state == "play":
                    game.state = "pausemenu"
                    pygame.mixer.music.set_volume(0.5)
                elif game.state == "settings" or game.state == "achievements" or game.state == "credits":
                    game.state = "mainmenu"
                elif game.state == "mainmenu":
                    running = False
                else:
                    game.state = "mainmenu"
                    pygame.mixer.music.stop()
                    pygame.mixer.music.load("audios/menu_theme.wav")
                    pygame.mixer.music.play(-1)

            if event.key == pygame.K_SPACE:
                if game.state == "pausemenu":
                    game.state = "play"
                elif game.state == "mainmenu":
                    game.state = "play"
                    pygame.mixer.music.stop()
                    pygame.mixer.music.load("audios/play_theme.wav")
                    pygame.mixer.music.play(-1)
                    game.reset_game()
                    pygame.mixer.music.set_volume(1.0)

        elif event.type == pygame.MOUSEMOTION and game.state == "mainmenu":
            if not game.buttons_ready():
                continue

            pos = event.pos
            hovered_now = None

            if game.play_button_rect.collidepoint(pos):
                hovered_now = "play"
            elif game.settings_button_rect.collidepoint(pos):
                hovered_now = "settings"
            elif game.credits_button_rect.collidepoint(pos):
                hovered_now = "credits"
            elif game.achievements_button_rect.collidepoint(pos):
                hovered_now = "achievements"

            if hovered_now != getattr(game, "hovered_button", None):
                game.hovered_button = hovered_now
                if hovered_now is not None:
                    game.sound_hover.play()

        elif event.type == pygame.MOUSEBUTTONDOWN and game.state == "mainmenu":
            if not game.buttons_ready():
                continue

            pos = event.pos
            clicked_now = None

            if game.play_button_rect.collidepoint(pos):
                clicked_now = "play"
            elif game.settings_button_rect.collidepoint(pos):
                clicked_now = "settings"
            elif game.credits_button_rect.collidepoint(pos):
                clicked_now = "credits"
            elif game.achievements_button_rect.collidepoint(pos):
                clicked_now = "achievements"

            if clicked_now:
                game.sound_click.play()
                game.state = clicked_now

            if clicked_now == "play":
                pygame.mixer.music.stop()
                pygame.mixer.music.load("audios/play_theme.wav")
                pygame.mixer.music.play(-1)
                game.reset_game()

    return running
