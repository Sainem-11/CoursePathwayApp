import pygame
from .screen_base import ScreenBase
from .widgets import Button
from data.course_data import subjects

class ScheduleScreen(ScreenBase):
    def __init__(self, app):
        super().__init__(app)

        self.font = pygame.font.SysFont("arial", 26)
        self.small_font = pygame.font.SysFont("arial", 20)

        # Track selected subjects using subject names
        self.subject_names = [s["name"] for s in subjects]
        self.selected = {name: False for name in self.subject_names}

        self.message = ""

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

        self.button_confirm = Button(
            rect=(650, 20, 260, 40),
            text="Confirm A Levels",
            font=self.small_font,
            bg_color=(200, 255, 200),
            hover_color=(180, 240, 180),
            text_color=(0, 80, 0),
            callback=self.confirm_subjects
        )

    def confirm_subjects(self):
        chosen = [name for name, v in self.selected.items() if v]

        if len(chosen) < 3:
            self.message = "You must choose at least 3 A Levels"
            return
        if len(chosen) > 4:
            self.message = "You can only choose up to 4 A Levels"
            return

        # Pass chosen subjects to timetable builder
        self.app.screens["timetable"].subjects = chosen
        self.app.set_screen("timetable")

    def handle_event(self, event):
        self.button_back.handle_event(event)
        self.button_confirm.handle_event(event)

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            y = 120
            for subject in subjects:
                name = subject["name"]
                box = pygame.Rect(40, y + 20, 30, 30)

                if box.collidepoint(mx, my):
                    currently_selected = [s for s, v in self.selected.items() if v]

                    # Block selecting more than 4
                    if not self.selected[name] and len(currently_selected) >= 4:
                        self.message = "You can only choose 4 A Levels"
                        return

                    self.selected[name] = not self.selected[name]

                y += 50

    def draw(self, surface):
        surface.fill((245, 245, 250))

        title = self.font.render("Choose Your A Levels (3 or 4)", True, (0, 0, 80))
        surface.blit(title, (self.app.width // 2 - 200, 60))

        y = 120
        for subject in subjects:
            name = subject["name"]

            # Checkbox
            pygame.draw.rect(surface, (0, 0, 0), (40, y, 30, 30), 2)
            if self.selected[name]:
                pygame.draw.rect(surface, (50, 150, 255), (40, y, 30, 30))

            # Label
            label = self.small_font.render(name, True, (0, 0, 0))
            surface.blit(label, (90, y + 5))

            y += 50

        # Error message
        if self.message:
            msg = self.small_font.render(self.message, True, (200, 0, 0))
            surface.blit(msg, (40, 520))

        self.button_back.draw(surface)
        self.button_confirm.draw(surface)
