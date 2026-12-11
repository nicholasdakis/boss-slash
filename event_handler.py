
import pygame
import pygame_gui


def handle_events(game, events):
    running = True

    for event in events:
        game.ui_manager.process_events(event)

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.VIDEORESIZE:
            # make sure the player stays at the bottom of the screen after the user resizes the window
            before_width, before_height = game.screen.get_size()
            game.screen = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            game.ui_manager.set_window_resolution((event.w, event.h))
            game.buttons.reposition((event.w, event.h))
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

        elif event.type == pygame_gui.UI_BUTTON_PRESSED:
            if game.state == "mainmenu":
                game.sound_click.play()

                if event.ui_element == game.buttons.play_button:
                    game.state = "play"
                    pygame.mixer.music.stop()
                    pygame.mixer.music.load("audios/play_theme.wav")
                    pygame.mixer.music.play(-1)
                    game.reset_game()

                elif event.ui_element == game.buttons.settings_button:
                    game.state = "settings"

                elif event.ui_element == game.buttons.credits_button:
                    game.state = "credits"

                elif event.ui_element == game.buttons.achievements_button:
                    game.state = "achievements"

    return running