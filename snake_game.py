"""
Snake Game - Classic snake with growing tail, food, score, game over screen
"""
import pygame
import random

BLACK = (10, 10, 10)
WHITE = (255, 255, 255)
GREEN = (80, 220, 130)
DARK_GREEN = (40, 150, 80)
RED = (230, 90, 90)
BG = (20, 30, 20)
GRID_COLOR = (35, 45, 35)

CELL_SIZE = 20


class SnakeGame:
    def __init__(self, screen, width, height, settings):
        self.screen = screen
        self.width = width
        self.height = height
        self.settings = settings

        self.play_area_top = 60  # leave space for score UI
        self.cols = width // CELL_SIZE
        self.rows = (height - self.play_area_top) // CELL_SIZE

        self.font = pygame.font.SysFont("arial", 24, bold=True)
        self.big_font = pygame.font.SysFont("arial", 48, bold=True)
        self.small_font = pygame.font.SysFont("arial", 20)

        self.speed_by_difficulty = {"Easy": 8, "Normal": 12, "Hard": 18}

        self.reset()

    def reset(self):
        cx, cy = self.cols // 2, self.rows // 2
        self.snake = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.food = self.spawn_food()
        self.score = 0
        self.game_over = False
        self.move_timer = 0
        self.frame_count = 0

    def spawn_food(self):
        while True:
            pos = (random.randint(0, self.cols - 1), random.randint(0, self.rows - 1))
            if pos not in self.snake:
                return pos

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_r:
                        self.reset()
                    elif event.key == pygame.K_ESCAPE:
                        return "quit_to_menu"
                    continue

                if event.key in (pygame.K_UP, pygame.K_w) and self.direction != (0, 1):
                    self.next_direction = (0, -1)
                elif event.key in (pygame.K_DOWN, pygame.K_s) and self.direction != (0, -1):
                    self.next_direction = (0, 1)
                elif event.key in (pygame.K_LEFT, pygame.K_a) and self.direction != (1, 0):
                    self.next_direction = (-1, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d) and self.direction != (-1, 0):
                    self.next_direction = (1, 0)
                elif event.key == pygame.K_ESCAPE:
                    return "quit_to_menu"

        if self.game_over:
            return None

        # frame-based speed control
        speed = self.speed_by_difficulty.get(self.settings.difficulty, 12)
        self.frame_count += 1
        if self.frame_count < 60 // speed:
            return None
        self.frame_count = 0

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # wall collision
        if not (0 <= new_head[0] < self.cols) or not (0 <= new_head[1] < self.rows):
            self.game_over = True
            return None

        # self collision
        if new_head in self.snake:
            self.game_over = True
            return None

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 10
            self.food = self.spawn_food()
        else:
            self.snake.pop()

        return None

    def draw(self):
        self.screen.fill(BG)

        # top UI bar
        pygame.draw.rect(self.screen, (15, 20, 15), (0, 0, self.width, self.play_area_top))
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (20, 18))
        hint_text = self.small_font.render("ESC: Menu", True, (150, 150, 150))
        self.screen.blit(hint_text, (self.width - 150, 20))

        # grid (subtle)
        for x in range(0, self.width, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (x, self.play_area_top), (x, self.height))
        for y in range(self.play_area_top, self.height, CELL_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (0, y), (self.width, y))

        # food
        fx, fy = self.food
        food_rect = pygame.Rect(fx * CELL_SIZE, self.play_area_top + fy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.ellipse(self.screen, RED, food_rect)

        # snake
        for i, (sx, sy) in enumerate(self.snake):
            rect = pygame.Rect(sx * CELL_SIZE, self.play_area_top + sy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            color = DARK_GREEN if i == 0 else GREEN
            pygame.draw.rect(self.screen, color, rect, border_radius=4)

        if self.game_over:
            overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            self.screen.blit(overlay, (0, 0))

            over_text = self.big_font.render("GAME OVER", True, RED)
            self.screen.blit(over_text, over_text.get_rect(center=(self.width // 2, self.height // 2 - 40)))

            score_text2 = self.font.render(f"Final Score: {self.score}", True, WHITE)
            self.screen.blit(score_text2, score_text2.get_rect(center=(self.width // 2, self.height // 2 + 10)))

            hint = self.small_font.render("Press R to Restart | ESC for Menu", True, (200, 200, 200))
            self.screen.blit(hint, hint.get_rect(center=(self.width // 2, self.height // 2 + 50)))
