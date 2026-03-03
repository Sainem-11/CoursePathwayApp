import pygame
import sys

class App:
    def __init__(self):
        pygame.init()
        self.width = 1600
        self.height = 1000
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Course Pathway Assistant")

        self.clock = pygame.time.Clock()
        self.screens = {}
        self.current_screen = None

        self._create_screens()

    def _create_screens(self):
        # Import screens here to avoid circular imports
        from ui.home_screen import HomeScreen
        from ui.subject_explorer_screen import SubjectExplorerScreen
        from ui.sorting_screen import SortingScreen
        from ui.schedule_screen import ScheduleScreen
        from ui.timetable_screen import TimetableScreen
        from ui.recommendation_screen import RecommendationScreen

        # Register all screens
        self.screens = {
            "home": HomeScreen(self),
            "explorer": SubjectExplorerScreen(self),
            "sorting": SortingScreen(self),
            "schedule": ScheduleScreen(self),
            "timetable": TimetableScreen(self),
            "recommendations": RecommendationScreen(self)
        }

        # Start on home screen
        self.current_screen = self.screens["home"]

    def set_screen(self, name_or_screen):
        if isinstance(name_or_screen, str):
            if name_or_screen in self.screens:
                self.current_screen = self.screens[name_or_screen]
        else:
            self.current_screen = name_or_screen

    def run(self):
        while True:
            dt = self.clock.tick(60) / 1000  # seconds since last frame

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                self.current_screen.handle_event(event)

            # IMPORTANT: pass dt here
            self.current_screen.update(dt)
            self.current_screen.draw(self.screen)

            pygame.display.flip()


if __name__ == "__main__":
    app = App()
    app.run()
