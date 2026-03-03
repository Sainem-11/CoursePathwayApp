import pygame
from .screen_base import ScreenBase
from .widgets import Button
from data.course_data import subjects


# Convert difficulty/workload strings → numeric values for sorting
def difficulty_value(d):
    return {"low": 1, "medium": 2, "high": 3}.get(d, 2)


def workload_value(w):
    return {"low": 1, "medium": 2, "high": 3}.get(w, 2)


class SortingScreen(ScreenBase):
    def __init__(self, app):
        super().__init__(app)

        self.font = pygame.font.SysFont("arial", 26)
        self.small_font = pygame.font.SysFont("arial", 18)

        self.sort_key = "difficulty"

        # Buttons
        self.button_back = Button(
            rect=(20, 20, 120, 40),
            text="Back",
            font=self.font,
            bg_color=(220, 220, 220),
            hover_color=(200, 200, 200),
            text_color=(0, 0, 0),
            callback=lambda: self.app.set_screen("home")
        )

        self.button_diff = Button(
            rect=(200, 20, 180, 40),
            text="Difficulty",
            font=self.small_font,
            bg_color=(220, 255, 220),
            hover_color=(200, 240, 200),
            text_color=(0, 80, 0),
            callback=lambda: self.set_sort("difficulty")
        )

        self.button_work = Button(
            rect=(400, 20, 180, 40),
            text="Workload",
            font=self.small_font,
            bg_color=(220, 220, 255),
            hover_color=(200, 200, 240),
            text_color=(0, 0, 80),
            callback=lambda: self.set_sort("workload")
        )

        self.button_combined = Button(
            rect=(600, 20, 220, 40),
            text="Combined Score",
            font=self.small_font,
            bg_color=(255, 230, 200),
            hover_color=(240, 210, 180),
            text_color=(80, 40, 0),
            callback=lambda: self.set_sort("combined")
        )

    # ---------------- Sorting Logic ----------------
    def set_sort(self, key):
        self.sort_key = key

    # ---------------- Event Handling ----------------
    def handle_event(self, event):
        self.button_back.handle_event(event)
        self.button_diff.handle_event(event)
        self.button_work.handle_event(event)
        self.button_combined.handle_event(event)

    # ---------------- Drawing ----------------
    def draw(self, surface):
        surface.fill((245, 245, 250))

        # Title
        title = self.font.render("Sorting Visualiser", True, (0, 0, 80))
        surface.blit(title, (self.app.width // 2 - 150, 80))

        # --- BUILD SORT DATA ---
        data = []
        for s in subjects:
            name = s["name"]

            if self.sort_key == "difficulty":
                value = difficulty_value(s["difficulty"])

            elif self.sort_key == "workload":
                value = workload_value(s["workload"])

            else:  # combined
                value = difficulty_value(s["difficulty"]) + workload_value(s["workload"])

            data.append((name, value))

        # Sort ascending
        data.sort(key=lambda x: x[1])

        # --- CHART LAYOUT ---
        chart_x = 100
        chart_y = 150
        chart_width = 700
        chart_height = 350

        bar_count = len(data)
        bar_width = max(20, chart_width // (bar_count * 2))
        spacing = bar_width

        max_value = max(v for _, v in data)

        # --- DRAW BARS ---
        for i, (name, value) in enumerate(data):
            x = chart_x + i * (bar_width + spacing)
            bar_h = int((value / max_value) * chart_height)
            y = chart_y + (chart_height - bar_h)

            pygame.draw.rect(surface, (100, 150, 255), (x, y, bar_width, bar_h))

            # Vertical label
            label_surface = pygame.transform.rotate(
                self.small_font.render(name, True, (0, 0, 0)),
                90
            )
            surface.blit(label_surface, (x + bar_width // 2 - 10, chart_y + chart_height + 10))

            # Value above bar
            val_text = self.small_font.render(str(value), True, (0, 0, 0))
            surface.blit(val_text, (x + bar_width // 4, y - 20))

        # --- DRAW BUTTONS ---
        self.button_back.draw(surface)
        self.button_diff.draw(surface)
        self.button_work.draw(surface)
        self.button_combined.draw(surface)
