import pygame
from .screen_base import ScreenBase
from .widgets import Button

class HomeScreen(ScreenBase):
    def __init__(self, app):
        super().__init__(app)

        self.font = pygame.font.SysFont("arial", 48)
        self.button_font = pygame.font.SysFont("arial", 28)

        # Buttons (large dashboard tiles)
        self.buttons = [
            Button(
                rect=(200, 250, 350, 120),
                text="Subject Explorer",
                font=self.button_font,
                bg_color=(220, 240, 255),
                hover_color=(200, 220, 240),
                text_color=(0, 60, 120),
                callback=lambda: self.app.set_screen("explorer")
            ),
            Button(
                rect=(850, 250, 350, 120),
                text="Sorting Visualiser",
                font=self.button_font,
                bg_color=(255, 240, 220),
                hover_color=(240, 220, 200),
                text_color=(120, 60, 0),
                callback=lambda: self.app.set_screen("sorting")
            ),
            Button(
                rect=(200, 450, 350, 120),
                text="Choose A Levels",
                font=self.button_font,
                bg_color=(220, 255, 220),
                hover_color=(200, 240, 200),
                text_color=(0, 80, 0),
                callback=lambda: self.app.set_screen("schedule")
            ),
            Button(
                rect=(850, 450, 350, 120),
                text="Timetable Builder",
                font=self.button_font,
                bg_color=(255, 220, 220),
                hover_color=(240, 200, 200),
                text_color=(120, 0, 0),
                callback=lambda: self.app.set_screen("timetable")
            ),
            
        ]

    def go_to_recommendations(self):
        from .recommendation_screen import RecommendationScreen
        self.app.set_screen(RecommendationScreen(self.app))

    def handle_event(self, event):
        for b in self.buttons:
            b.handle_event(event)

    def draw(self, surface):
        surface.fill((245, 245, 250))

        # Title
        title = self.font.render("Course Pathway Assistant", True, (0, 0, 80))
        surface.blit(title, (self.app.width // 2 - 330, 120))

        # Buttons
        for b in self.buttons:
            b.draw(surface)
