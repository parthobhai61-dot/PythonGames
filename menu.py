"""
Menu System - Main Menu, Settings Menu, Game Select Menu
"""
import pygame

# ---------------- Colors ----------------
WHITE = (255, 255, 255)
BLACK = (10, 10, 10)
DARK_BG = (25, 25, 40)
ACCENT = (90, 200, 250)
ACCENT_HOVER = (130, 220, 255)
GRAY = (120, 120, 140)
GREEN = (80, 220, 130)
RED = (230, 90, 90)


class Button:
    """Reusable clickable button"""

    def __init__(self, x, y, w, h, text, font, base_color=ACCENT, hover_color=ACCENT_HOVER):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = font
        self.base_color = base_color
        self.hover_color = hover_color
        self.hovered = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
        return False

    def draw(self, screen):
        color = self.hover_color if self.hovered else self.base_color
        pygame.draw.rect(screen, color, self.rect, border_radius=12)
        pygame.draw.rect(screen, BLACK, self.rect, width=2, border_radius=12)
        text_surf = self.font.render(self.text, True, BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)


class MainMenu:
    def __init__(self, screen, width, height):
        self.screen = screen
        self.width = width
        self.height = height
        self.title_font = pygame.font.SysFont("arial", 64, bold=True)
        self.btn_font = pygame.font.SysFont("arial", 32, bold=True)

        cx = width // 2
        self.start_btn = Button(cx - 120, 260, 240, 60, "Start", self.btn_font, GREEN)
        self.settings_btn = Button(cx - 120, 340, 240, 60, "Settings", self.btn_font)
        self.quit_btn = Button(cx - 120, 420, 240, 60, "Quit", self.btn_font, RED)

    def update(self, events):
        for event in events:
            if self.start_btn.handle_event(event):
                return "start"
            if self.settings_btn.handle_event(event):
                return "settings"
            if self.quit_btn.handle_event(event):
                return "quit"
        return None

    def draw(self):
        self.screen.fill(DARK_BG)
        title = self.title_font.render("GAME HUB", True, WHITE)
        title_rect = title.get_rect(center=(self.width // 2, 140))
        self.screen.blit(title, title_rect)

        subtitle_font = pygame.font.SysFont("arial", 20)
        sub = subtitle_font.render("Bubble Shooter & Snake", True, GRAY)
        sub_rect = sub.get_rect(center=(self.width // 2, 190))
        self.screen.blit(sub, sub_rect)

        self.start_btn.draw(self.screen)
        self.settings_btn.draw(self.screen)
        self.quit_btn.draw(self.screen)


class SettingsMenu:
    def __init__(self, screen, width, height, settings):
        self.screen = screen
        self.width = width
        self.height = height
        self.settings = settings
        self.title_font = pygame.font.SysFont("arial", 48, bold=True)
        self.label_font = pygame.font.SysFont("arial", 26)
        self.btn_font = pygame.font.SysFont("arial", 28, bold=True)

        cx = width // 2
        self.sound_btn = Button(cx + 60, 180, 140, 50, "", self.btn_font)
        self.vol_down_btn = Button(cx + 20, 260, 50, 50, "-", self.btn_font)
        self.vol_up_btn = Button(cx + 140, 260, 50, 50, "+", self.btn_font)
        self.diff_btn = Button(cx + 60, 340, 160, 50, "", self.btn_font)
        self.back_btn = Button(cx - 100, 480, 200, 55, "Back", self.btn_font, GRAY)

    def update(self, events):
        for event in events:
            if self.sound_btn.handle_event(event):
                self.settings.toggle_sound()
            if self.vol_up_btn.handle_event(event):
                self.settings.volume_up()
            if self.vol_down_btn.handle_event(event):
                self.settings.volume_down()
            if self.diff_btn.handle_event(event):
                self.settings.cycle_difficulty()
            if self.back_btn.handle_event(event):
                return "back"
        return None

    def draw(self):
        self.screen.fill(DARK_BG)
        title = self.title_font.render("Settings", True, WHITE)
        self.screen.blit(title, title.get_rect(center=(self.width // 2, 90)))

        cx = self.width // 2

        sound_label = self.label_font.render("Sound:", True, WHITE)
        self.screen.blit(sound_label, (cx - 200, 195))
        self.sound_btn.text = "ON" if self.settings.sound_on else "OFF"
        self.sound_btn.base_color = GREEN if self.settings.sound_on else RED
        self.sound_btn.draw(self.screen)

        vol_label = self.label_font.render(f"Volume: {int(self.settings.music_volume * 100)}%", True, WHITE)
        self.screen.blit(vol_label, (cx - 200, 275))
        self.vol_down_btn.draw(self.screen)
        self.vol_up_btn.draw(self.screen)

        diff_label = self.label_font.render("Difficulty:", True, WHITE)
        self.screen.blit(diff_label, (cx - 200, 355))
        self.diff_btn.text = self.settings.difficulty
        self.diff_btn.draw(self.screen)

        self.back_btn.draw(self.screen)


class GameSelectMenu:
    def __init__(self, screen, width, height):
        self.screen = screen
        self.width = width
        self.height = height
        self.title_font = pygame.font.SysFont("arial", 44, bold=True)
        self.btn_font = pygame.font.SysFont("arial", 30, bold=True)

        cx = width // 2
        self.bubble_btn = Button(cx - 320, 220, 280, 220, "Bubble\nShooter", self.btn_font, (250, 170, 90))
        self.snake_btn = Button(cx + 40, 220, 280, 220, "Snake", self.btn_font, (120, 230, 150))
        self.back_btn = Button(cx - 100, 490, 200, 55, "Back", self.btn_font, GRAY)

    def update(self, events):
        for event in events:
            if self.bubble_btn.handle_event(event):
                return "bubble_shooter"
            if self.snake_btn.handle_event(event):
                return "snake"
            if self.back_btn.handle_event(event):
                return "back"
        return None

    def draw(self):
        self.screen.fill(DARK_BG)
        title = self.title_font.render("Choose a Game", True, WHITE)
        self.screen.blit(title, title.get_rect(center=(self.width // 2, 120)))

        # draw big cards manually since Button doesn't support multiline text
        for btn, label_lines in [
            (self.bubble_btn, ["Bubble", "Shooter"]),
            (self.snake_btn, ["Snake"]),
        ]:
            color = btn.hover_color if btn.hovered else btn.base_color
            pygame.draw.rect(self.screen, color, btn.rect, border_radius=16)
            pygame.draw.rect(self.screen, BLACK, btn.rect, width=3, border_radius=16)
            total_h = len(label_lines) * 40
            start_y = btn.rect.centery - total_h // 2 + 20
            for i, line in enumerate(label_lines):
                text_surf = self.btn_font.render(line, True, BLACK)
                text_rect = text_surf.get_rect(center=(btn.rect.centerx, start_y + i * 40))
                self.screen.blit(text_surf, text_rect)

        self.back_btn.draw(self.screen)
