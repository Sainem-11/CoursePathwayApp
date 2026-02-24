import pygame
import sys

from ui.home_screen import HomeScreen
from ui.sorting_screen import SortingScreen
from ui.schedule_screen import ScheduleScreen
from ui.timetable_screen import TimetableScreen
from ui.subject_explorer_screen import SubjectExplorerScreen

class App:
    def __init__(self):
        pygame.init()

        # NEW WINDOW SIZE
        self.width = 1600
        self.height = 1000

        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Course Pathway Assistant")

        self.clock = pygame.time.Clock()

        self.screens = {}
        self.current_screen = None

        self._create_screens()
        self.set_screen("home")

    def _create_screens(self):
        self.screens["home"] = HomeScreen(self)
        self.screens["sorting"] = SortingScreen(self)
        self.screens["schedule"] = ScheduleScreen(self)
        self.screens["timetable"] = TimetableScreen(self)
        self.screens["explorer"] = SubjectExplorerScreen(self)

    def set_screen(self, name):
        if name in self.screens:
            self.current_screen = self.screens[name]

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if self.current_screen:
                    self.current_screen.handle_event(event)

            if self.current_screen:
                self.current_screen.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(60)


if __name__ == "__main__":
    app = App()
    app.run()
