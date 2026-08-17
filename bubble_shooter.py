"""
Bubble Shooter Game - Shoot bubbles, match 3+ same colors to pop them
"""
import pygame
import math
import random

BLACK = (10, 10, 10)
WHITE = (255, 255, 255)
BG = (25, 20, 40)
RED = (230, 90, 90)
GRAY = (150, 150, 150)

BUBBLE_COLORS = [
    (230, 90, 90),    # red
    (90, 180, 230),   # blue
    (90, 220, 130),   # green
    (250, 210, 90),   # yellow
    (200, 100, 230),  # purple
]

BUBBLE_RADIUS = 18
ROWS_VISIBLE = 10
COLS = 21  # tuned to fill an 800px-wide screen (was 14, left ~300px unused on the right)


class Bubble:
    def __init__(self, row, col, color, offset_x, offset_y):
        self.row = row
        self.col = col
        self.color = color
        self.x, self.y = self.grid_to_pixel(row, col, offset_x, offset_y)

    @staticmethod
    def grid_to_pixel(row, col, offset_x, offset_y):
        x = offset_x + col * (BUBBLE_RADIUS * 2) + (BUBBLE_RADIUS if row % 2 else 0)
        y = offset_y + row * int(BUBBLE_RADIUS * 1.75)
        return x, y


class BubbleShooterGame:
    def __init__(self, screen, width, height, settings):
        self.screen = screen
        self.width = width
        self.height = height
        self.settings = settings

        self.offset_x = BUBBLE_RADIUS + 10
        self.offset_y = 60
        self.font = pygame.font.SysFont("arial", 24, bold=True)
        self.big_font = pygame.font.SysFont("arial", 44, bold=True)
        self.small_font = pygame.font.SysFont("arial", 20)

        self.shooter_x = width // 2
        self.shooter_y = height - 60

        self.reset()

    # ---------------- Setup ----------------
    def reset(self):
        self.grid = {}  # (row, col) -> Bubble
        self.score = 0
        self.game_over = False
        self.win = False

        num_start_rows = {"Easy": 4, "Normal": 6, "Hard": 8}.get(self.settings.difficulty, 6)
        for row in range(num_start_rows):
            cols_in_row = COLS - 1 if row % 2 else COLS
            for col in range(cols_in_row):
                color = random.choice(BUBBLE_COLORS)
                b = Bubble(row, col, color, self.offset_x, self.offset_y)
                self.grid[(row, col)] = b

        self.current_color = random.choice(BUBBLE_COLORS)
        self.next_color = random.choice(BUBBLE_COLORS)

        self.flying_bubble = None  # dict: x, y, dx, dy, color
        self.angle = -90  # pointing up

    def get_used_colors(self):
        colors = set(b.color for b in self.grid.values())
        return list(colors) if colors else BUBBLE_COLORS

    # ---------------- Update ----------------
    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "quit_to_menu"
                if self.game_over and event.key == pygame.K_r:
                    self.reset()

            if event.type == pygame.MOUSEMOTION and not self.flying_bubble and not self.game_over:
                mx, my = event.pos
                dx = mx - self.shooter_x
                dy = my - self.shooter_y
                angle = math.degrees(math.atan2(dy, dx))
                # clamp so you can't shoot downward
                angle = max(-170, min(-10, angle))
                self.angle = angle

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.game_over:
                    continue
                if not self.flying_bubble:
                    rad = math.radians(self.angle)
                    speed = 12
                    self.flying_bubble = {
                        "x": float(self.shooter_x),
                        "y": float(self.shooter_y),
                        "dx": math.cos(rad) * speed,
                        "dy": math.sin(rad) * speed,
                        "color": self.current_color,
                    }

        if self.game_over:
            return None

        self.move_flying_bubble()
        return None

    def move_flying_bubble(self):
        if not self.flying_bubble:
            return

        fb = self.flying_bubble
        fb["x"] += fb["dx"]
        fb["y"] += fb["dy"]

        # bounce off walls
        if fb["x"] <= BUBBLE_RADIUS or fb["x"] >= self.width - BUBBLE_RADIUS:
            fb["dx"] *= -1
            fb["x"] = max(BUBBLE_RADIUS, min(self.width - BUBBLE_RADIUS, fb["x"]))

        # hit top
        if fb["y"] <= self.offset_y:
            self.snap_bubble(fb)
            return

        # hit existing bubble
        for b in self.grid.values():
            dist = math.hypot(fb["x"] - b.x, fb["y"] - b.y)
            if dist < BUBBLE_RADIUS * 2 - 4:
                self.snap_bubble(fb)
                return

        # fell past shooter area (shouldn't normally happen since it bounces, safety check)
        if fb["y"] > self.height:
            self.flying_bubble = None
            self.current_color = self.next_color
            self.next_color = random.choice(self.get_used_colors())

    def snap_bubble(self, fb):
        # find nearest empty grid cell
        best_cell = None
        best_dist = float("inf")
        for row in range(ROWS_VISIBLE + 2):
            cols_in_row = COLS - 1 if row % 2 else COLS
            for col in range(cols_in_row):
                if (row, col) in self.grid:
                    continue
                px, py = Bubble.grid_to_pixel(row, col, self.offset_x, self.offset_y)
                d = math.hypot(fb["x"] - px, fb["y"] - py)
                if d < best_dist:
                    best_dist = d
                    best_cell = (row, col)

        if best_cell:
            row, col = best_cell
            new_bubble = Bubble(row, col, fb["color"], self.offset_x, self.offset_y)
            self.grid[(row, col)] = new_bubble
            self.check_matches(new_bubble)

        self.flying_bubble = None
        self.current_color = self.next_color
        self.next_color = random.choice(self.get_used_colors())

        # check win condition
        if not self.grid:
            self.win = True
            self.game_over = True

        # check lose condition: bubbles reached shooter line
        for b in self.grid.values():
            if b.y >= self.shooter_y - BUBBLE_RADIUS * 2:
                self.win = False
                self.game_over = True
                break

    def get_neighbors(self, row, col):
        # offset coordinates for hex-like grid (odd rows shifted)
        if row % 2 == 0:
            deltas = [(-1, -1), (-1, 0), (0, -1), (0, 1), (1, -1), (1, 0)]
        else:
            deltas = [(-1, 0), (-1, 1), (0, -1), (0, 1), (1, 0), (1, 1)]
        neighbors = []
        for dr, dc in deltas:
            neighbors.append((row + dr, col + dc))
        return neighbors

    def check_matches(self, start_bubble):
        color = start_bubble.color
        visited = set()
        stack = [(start_bubble.row, start_bubble.col)]
        cluster = []

        while stack:
            cell = stack.pop()
            if cell in visited:
                continue
            visited.add(cell)
            if cell not in self.grid:
                continue
            if self.grid[cell].color != color:
                continue
            cluster.append(cell)
            for n in self.get_neighbors(*cell):
                if n not in visited:
                    stack.append(n)

        if len(cluster) >= 3:
            for cell in cluster:
                del self.grid[cell]
            self.score += len(cluster) * 10
            self.drop_floating_bubbles()

    def drop_floating_bubbles(self):
        # find bubbles connected to top row (row 0) -> keep, rest fall
        connected = set()
        stack = [(0, c) for c in range(COLS) if (0, c) in self.grid]
        for cell in stack:
            connected.add(cell)

        while stack:
            cell = stack.pop()
            for n in self.get_neighbors(*cell):
                if n in self.grid and n not in connected:
                    connected.add(n)
                    stack.append(n)

        floating = [cell for cell in self.grid if cell not in connected]
        for cell in floating:
            del self.grid[cell]
        if floating:
            self.score += len(floating) * 15

    # ---------------- Draw ----------------
    def draw(self):
        self.screen.fill(BG)

        # top UI
        pygame.draw.rect(self.screen, (18, 15, 30), (0, 0, self.width, 50))
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (20, 13))
        hint_text = self.small_font.render("ESC: Menu", True, (150, 150, 150))
        self.screen.blit(hint_text, (self.width - 150, 15))

        # grid bubbles
        for b in self.grid.values():
            pygame.draw.circle(self.screen, b.color, (int(b.x), int(b.y)), BUBBLE_RADIUS)
            pygame.draw.circle(self.screen, BLACK, (int(b.x), int(b.y)), BUBBLE_RADIUS, width=2)

        if not self.game_over:
            # aim line
            rad = math.radians(self.angle)
            end_x = self.shooter_x + math.cos(rad) * 200
            end_y = self.shooter_y + math.sin(rad) * 200
            pygame.draw.line(self.screen, GRAY, (self.shooter_x, self.shooter_y), (end_x, end_y), 2)

            # shooter bubble (current)
            pygame.draw.circle(self.screen, self.current_color, (self.shooter_x, self.shooter_y), BUBBLE_RADIUS)
            pygame.draw.circle(self.screen, BLACK, (self.shooter_x, self.shooter_y), BUBBLE_RADIUS, width=2)

            # next bubble preview
            next_x, next_y = self.shooter_x - 60, self.shooter_y
            pygame.draw.circle(self.screen, self.next_color, (next_x, next_y), BUBBLE_RADIUS - 4)
            pygame.draw.circle(self.screen, BLACK, (next_x, next_y), BUBBLE_RADIUS - 4, width=2)
            next_label = self.small_font.render("Next", True, WHITE)
            self.screen.blit(next_label, (next_x - 20, next_y + 24))

        # flying bubble
        if self.flying_bubble:
            fb = self.flying_bubble
            pygame.draw.circle(self.screen, fb["color"], (int(fb["x"]), int(fb["y"])), BUBBLE_RADIUS)
            pygame.draw.circle(self.screen, BLACK, (int(fb["x"]), int(fb["y"])), BUBBLE_RADIUS, width=2)

        if self.game_over:
            overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            self.screen.blit(overlay, (0, 0))

            msg = "YOU WIN!" if self.win else "GAME OVER"
            color = (90, 220, 130) if self.win else RED
            over_text = self.big_font.render(msg, True, color)
            self.screen.blit(over_text, over_text.get_rect(center=(self.width // 2, self.height // 2 - 40)))

            score_text2 = self.font.render(f"Final Score: {self.score}", True, WHITE)
            self.screen.blit(score_text2, score_text2.get_rect(center=(self.width // 2, self.height // 2 + 10)))

            hint = self.small_font.render("Press R to Restart | ESC for Menu", True, (200, 200, 200))
            self.screen.blit(hint, hint.get_rect(center=(self.width // 2, self.height // 2 + 50)))
