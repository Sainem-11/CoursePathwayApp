import pygame
from .screen_base import ScreenBase
from .widgets import Button
from data.course_data import subjects

# Convert list of dicts → lookup by name
NAME_TO_SUBJECT = {s["name"]: s for s in subjects}


class RecommendationScreen(ScreenBase):
    def __init__(self, app):
        super().__init__(app)

        self.font = pygame.font.SysFont("arial", 32)
        self.small_font = pygame.font.SysFont("arial", 22)
        self.tiny_font = pygame.font.SysFont("arial", 18)

        # list of (name, score)
        self.recommended = []

        # Back button
        self.button_back = Button(
            rect=(20, 20, 120, 50),
            text="Back",
            font=self.small_font,
            bg_color=(220, 220, 220),
            hover_color=(200, 200, 200),
            text_color=(0, 0, 0),
            callback=lambda: self.app.set_screen("home")
        )

    # Called by SubjectExplorerScreen
    def update_recommendations(self, scores):
        # scores = {"Maths": 3, "Biology": 2, ...}

        sorted_subjects = sorted(
            scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

        # Keep top 3 with score > 0
        self.recommended = [(name, score) for name, score in sorted_subjects[:3] if score > 0]

    def update(self, dt):
        pass

    def handle_event(self, event):
        self.button_back.handle_event(event)

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            y = 180
            for name, score in self.recommended:
                add_btn = pygame.Rect(780, y + 30, 150, 40)

                if add_btn.collidepoint(mx, my):
                    # Add subject to A-Level list
                    schedule = self.app.screens["schedule"]
                    schedule.selected[name] = True
                    self.app.set_screen("schedule")
                    return

                y += 120

    def draw(self, surface):
        surface.fill((245, 245, 250))

        title = self.font.render("Recommended Subjects", True, (0, 0, 80))
        surface.blit(title, (self.app.width // 2 - 200, 60))

        y = 180
        for name, score in self.recommended:
            info = NAME_TO_SUBJECT[name]

            # Card background
            pygame.draw.rect(surface, (220, 220, 255), (300, y, 550, 100))

            # Text
            name_txt = self.small_font.render(f"{name}  (Score: {score})", True, (0, 0, 0))
            diff_txt = self.tiny_font.render(f"Difficulty: {info['difficulty']}", True, (0, 0, 0))
            work_txt = self.tiny_font.render(f"Workload: {info['workload']}", True, (0, 0, 0))

            surface.blit(name_txt, (320, y + 10))
            surface.blit(diff_txt, (320, y + 55))
            surface.blit(work_txt, (500, y + 55))

            # Add-to-A-Levels button
            add_btn = pygame.Rect(780, y + 30, 150, 40)
            pygame.draw.rect(surface, (220, 255, 220), add_btn)
            pygame.draw.rect(surface, (0, 80, 0), add_btn, 2)
            surface.blit(self.small_font.render("Add", True, (0, 80, 0)), (820, y + 40))

            y += 120

        self.button_back.draw(surface)
