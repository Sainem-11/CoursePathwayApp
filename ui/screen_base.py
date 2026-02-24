import pygame

class ScreenBase:
    def __init__(self, app):
        self.app = app

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, surface):
        surface.fill((230, 230, 230))
        font = pygame.font.SysFont("arial", 30)
        text = font.render("Empty Screen", True, (50, 50, 50))
        rect = text.get_rect(center=(self.app.width // 2, self.app.height // 2))
        surface.blit(text, rect)
