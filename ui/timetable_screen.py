import pygame
from .screen_base import ScreenBase
from .widgets import Button
from data.course_data import subjects


def get_subject_by_name(name):
    for s in subjects:
        if s["name"] == name:
            return s
    return None


class TimetableScreen(ScreenBase):
    def __init__(self, app):
        super().__init__(app)

        self.font = pygame.font.SysFont("arial", 28)
        self.small_font = pygame.font.SysFont("arial", 22)

        # Layout for 1600x1000
        self.sidebar_width = 260
        self.top_margin = 140
        self.left_margin = 80   # grid moved left since sidebar is now on the right

        self.days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
        self.periods = [
            ("Period 1", "09:00–10:00"),
            ("Period 2", "10:00–11:00"),
            ("Break",   "11:00–11:30"),
            ("Period 3", "11:30–12:30"),
            ("Period 4", "12:30–13:30"),
            ("Lunch",   "13:30–14:00"),
            ("Period 5", "14:00–15:00")
        ]
        self.fillable_periods = [0, 1, 3, 4, 6]

        self.cell_w = 180
        self.cell_h = 110
        self.grid = [[None for _ in self.days] for _ in self.periods]

        # This will be filled from ScheduleScreen: list of subject names
        self.subjects = []
        self.selected_subject = None
        self.message = ""

        self.button_back = Button(
            rect=(20, 20, 120, 50),
            text="Back",
            font=self.font,
            bg_color=(220, 220, 220),
            hover_color=(200, 200, 200),
            text_color=(0, 0, 0),
            callback=lambda: self.app.set_screen("home")
        )

        self.button_clear = Button(
            rect=(160, 20, 150, 50),
            text="Clear",
            font=self.small_font,
            bg_color=(255, 220, 220),
            hover_color=(240, 200, 200),
            text_color=(80, 0, 0),
            callback=self.clear_timetable
        )

        self.button_auto = Button(
            rect=(330, 20, 220, 50),
            text="Auto Generate",
            font=self.small_font,
            bg_color=(220, 255, 220),
            hover_color=(200, 240, 200),
            text_color=(0, 80, 0),
            callback=self.auto_generate
        )

    # ---------------- Logic ----------------
    def clear_timetable(self):
        self.grid = [[None for _ in self.days] for _ in self.periods]
        self.message = ""

    def count_subject_slots(self, subject_name):
        return sum(
            1 for r in range(len(self.periods))
            for c in range(len(self.days))
            if self.grid[r][c] == subject_name
        )

    def calculate_total_workload(self):
        # Map workload strings to numeric hours
        workload_map = {"low": 3, "medium": 5, "high": 7}

        used = {
            self.grid[r][c]
            for r in range(len(self.periods))
            for c in range(len(self.days))
            if self.grid[r][c] and self.grid[r][c] not in ["Study", "Free"]
        }

        total = 0
        for name in used:
            subj = get_subject_by_name(name)
            if subj:
                w_str = subj.get("workload", "medium")
                total += workload_map.get(w_str, 5)
        return total

    def fill_study_and_free(self):
        empty = [
            (r, c)
            for r in self.fillable_periods
            for c in range(len(self.days))
            if self.grid[r][c] is None
        ]
        n = len(empty)
        if n == 0:
            return
        study = n // 2
        for i, (r, c) in enumerate(empty):
            self.grid[r][c] = "Study" if i < study else "Free"

    def auto_generate(self):
        self.clear_timetable()

        # Work with a copy of selected subject names
        selected_names = self.subjects[:]

        # Sort by workload (low → high)
        def workload_value(name):
            subj = get_subject_by_name(name)
            if not subj:
                return 2
            w = subj.get("workload", "medium")
            return {"low": 1, "medium": 2, "high": 3}.get(w, 2)

        selected_names.sort(key=workload_value)

        max_per = 5
        fill_positions = [
            (r, c)
            for r in self.fillable_periods
            for c in range(len(self.days))
        ]
        idx = 0
        for name in selected_names:
            placed = 0
            while placed < max_per and idx < len(fill_positions):
                r, c = fill_positions[idx]
                if self.grid[r][c] is None:
                    self.grid[r][c] = name
                    placed += 1
                idx += 1

        self.fill_study_and_free()

    # ---------------- Events ----------------
    def handle_event(self, event):
        self.button_back.handle_event(event)
        self.button_clear.handle_event(event)
        self.button_auto.handle_event(event)

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            # Sidebar on the RIGHT
            sidebar_x = self.app.width - self.sidebar_width
            if mx > sidebar_x:
                y = self.top_margin
                for name in self.subjects:
                    rect = pygame.Rect(sidebar_x + 20, y, self.sidebar_width - 40, 45)
                    if rect.collidepoint(mx, my):
                        self.selected_subject = name
                        self.message = f"Selected: {name}"
                    y += 55
                return

            # Grid clicks
            grid_x = self.left_margin
            grid_y = self.top_margin
            for r in range(len(self.periods)):
                for c in range(len(self.days)):
                    rect = pygame.Rect(
                        grid_x + c * self.cell_w,
                        grid_y + r * self.cell_h,
                        self.cell_w,
                        self.cell_h
                    )
                    if rect.collidepoint(mx, my):
                        pname, _ = self.periods[r]
                        if pname in ["Break", "Lunch"]:
                            return
                        if r not in self.fillable_periods:
                            return

                        if self.grid[r][c] and self.selected_subject is None:
                            self.grid[r][c] = None
                            return

                        if self.selected_subject is None:
                            self.message = "Select a subject first"
                            return

                        if self.count_subject_slots(self.selected_subject) >= 5:
                            self.message = f"{self.selected_subject} already has 5 periods"
                            return

                        self.grid[r][c] = self.selected_subject
                        return

    # ---------------- Drawing ----------------
    def draw(self, surface):
        surface.fill((245, 245, 250))

        # Title moved UP
        title = self.font.render("Timetable Builder", True, (0, 0, 80))
        surface.blit(title, (self.app.width // 2 - 150, 40))

        # Sidebar on the RIGHT
        sidebar_x = self.app.width - self.sidebar_width + 20
        y = self.top_margin
        for name in self.subjects:
            color = (180, 220, 255) if name == self.selected_subject else (220, 220, 220)
            pygame.draw.rect(surface, color, (sidebar_x, y, self.sidebar_width - 40, 45))
            txt = self.small_font.render(name, True, (0, 0, 0))
            surface.blit(txt, (sidebar_x + 10, y + 10))
            y += 55

        # Grid
        grid_x = self.left_margin
        grid_y = self.top_margin

        # Day headers
        for i, day in enumerate(self.days):
            txt = self.font.render(day, True, (0, 0, 0))
            surface.blit(txt, (grid_x + i * self.cell_w + 50, grid_y - 60))

        # Rows
        for r, (pname, ptime) in enumerate(self.periods):
            label = self.small_font.render(f"{pname} ({ptime})", True, (0, 0, 0))
            surface.blit(label, (grid_x - 260, grid_y + r * self.cell_h + 40))

            for c in range(len(self.days)):
                rect = pygame.Rect(
                    grid_x + c * self.cell_w,
                    grid_y + r * self.cell_h,
                    self.cell_w,
                    self.cell_h
                )

                val = self.grid[r][c]

                if pname in ["Break", "Lunch"]:
                    bg = (210, 210, 210)
                elif val == "Study":
                    bg = (255, 250, 200)
                elif val == "Free":
                    bg = (235, 235, 235)
                else:
                    bg = (255, 255, 255)

                pygame.draw.rect(surface, bg, rect)
                pygame.draw.rect(surface, (0, 0, 0), rect, 2)

                if val:
                    text = self.small_font.render(str(val), True, (0, 0, 0))
                    text_rect = text.get_rect(center=rect.center)
                    surface.blit(text, text_rect)

        workload = self.calculate_total_workload()
        summary = self.font.render(f"Weekly Workload: {workload} hrs", True, (0, 0, 80))
        surface.blit(summary, (grid_x, 880))

        if self.message:
            msg = self.small_font.render(self.message, True, (200, 0, 0))
            surface.blit(msg, (20, 880))

        self.button_back.draw(surface)
        self.button_clear.draw(surface)
        self.button_auto.draw(surface)
