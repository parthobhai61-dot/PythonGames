"""
Game Hub - Main Entry Point
বড় প্রজেক্ট: Menu -> Settings/Start -> Start -> Game Selection -> Bubble Shooter / Snake
"""
import pygame
import sys
from settings import Settings
from menu import MainMenu, GameSelectMenu, SettingsMenu
from bubble_shooter import BubbleShooterGame
from snake_game import SnakeGame

# ---------------- Global Init ----------------
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Hub")
clock = pygame.time.Clock()
FPS = 60

settings = Settings()

# ---------------- State Machine ----------------
# States: "main_menu", "settings", "game_select", "bubble_shooter", "snake"
state = "main_menu"

main_menu = MainMenu(screen, WIDTH, HEIGHT)
settings_menu = SettingsMenu(screen, WIDTH, HEIGHT, settings)
game_select_menu = GameSelectMenu(screen, WIDTH, HEIGHT)

bubble_game = None
snake_game = None


def reset_bubble_game():
    global bubble_game
    bubble_game = BubbleShooterGame(screen, WIDTH, HEIGHT, settings)


def reset_snake_game():
    global snake_game
    snake_game = SnakeGame(screen, WIDTH, HEIGHT, settings)


running = True
while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    # ---------------- MAIN MENU ----------------
    if state == "main_menu":
        action = main_menu.update(events)
        main_menu.draw()
        if action == "start":
            state = "game_select"
        elif action == "settings":
            state = "settings"
        elif action == "quit":
            running = False

    # ---------------- SETTINGS ----------------
    elif state == "settings":
        action = settings_menu.update(events)
        settings_menu.draw()
        if action == "back":
            state = "main_menu"

    # ---------------- GAME SELECT ----------------
    elif state == "game_select":
        action = game_select_menu.update(events)
        game_select_menu.draw()
        if action == "bubble_shooter":
            reset_bubble_game()
            state = "bubble_shooter"
        elif action == "snake":
            reset_snake_game()
            state = "snake"
        elif action == "back":
            state = "main_menu"

    # ---------------- BUBBLE SHOOTER ----------------
    elif state == "bubble_shooter":
        result = bubble_game.update(events)
        bubble_game.draw()
        if result == "quit_to_menu":
            state = "game_select"

    # ---------------- SNAKE ----------------
    elif state == "snake":
        result = snake_game.update(events)
        snake_game.draw()
        if result == "quit_to_menu":
            state = "game_select"

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
