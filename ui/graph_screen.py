import pygame
from .screen_base import ScreenBase
from .widgets import Button

class GraphScreen(ScreenBase):
    def __init__(self, app):
        super().__init__(app)

        self.font = pygame.font.SysFont("arial", 24)
        self.small_font = pygame.font.SysFont("arial", 20)

        # Node positions
        self.nodes = {
            "Maths": [200, 200],
            "Programming": [400, 150],
            "Algorithms": [600, 200],
            "AI": [400, 350],
            "Data Science": [600, 350]
        }

        # Edges (prerequisites)
        self.edges = [
            ("Maths", "Algorithms"),
            ("Programming", "Algorithms"),
            ("Algorithms", "AI"),
            ("Algorithms", "Data Science")
        ]

        # Dragging state
        self.dragging = None
        self.drag_offset = (0, 0)

        # Highlight state
        self.selected = None
        self.prereqs = set()
        self.dependents = set()

        # Search bar
        self.search_text = ""
        self.search_active = False
        self.search_rect = pygame.Rect(200, 20, 300, 35)

        self.button_back = Button(
            rect=(20, 20, 120, 40),
            text="Back",
            font=self.font,
            bg_color=(220, 220, 220),
            hover_color=(200, 200, 200),
            text_color=(0, 0, 0),
            callback=lambda: self.app.set_screen("home")
        )

    # -----------------------------
    # Graph logic
    # -----------------------------
    def find_prereqs(self, node):
        result = set()
        changed = True

        while changed:
            changed = False
            for start, end in self.edges:
                if end == node and start not in result:
                    result.add(start)
                    node = start
                    changed = True

        return result

    def find_dependents(self, node):
        result = set()
        changed = True

        while changed:
            changed = False
            for start, end in self.edges:
                if start == node and end not in result:
                    result.add(end)
                    node = end
                    changed = True

        return result

    # -----------------------------
    # Event handling
    # -----------------------------
    def handle_event(self, event):
        self.button_back.handle_event(event)

        # Search bar click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.search_rect.collidepoint(event.pos):
                self.search_active = True
            else:
                self.search_active = False

        # Typing in search bar
        if event.type == pygame.KEYDOWN and self.search_active:
            if event.key == pygame.K_BACKSPACE:
                self.search_text = self.search_text[:-1]
            elif event.key == pygame.K_RETURN:
                self.apply_search()
            else:
                if len(self.search_text) < 20:
                    self.search_text += event.unicode

        # Node clicking / dragging
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            for name, pos in self.nodes.items():
                x, y = pos
                if (mx - x)**2 + (my - y)**2 <= 40**2:
                    self.select_node(name)
                    self.dragging = name
                    self.drag_offset = (x - mx, y - my)
                    return

        if event.type == pygame.MOUSEBUTTONUP:
            self.dragging = None

        if event.type == pygame.MOUSEMOTION and self.dragging:
            mx, my = event.pos
            ox, oy = self.drag_offset
            self.nodes[self.dragging][0] = mx + ox
            self.nodes[self.dragging][1] = my + oy

    # -----------------------------
    # Search logic
    # -----------------------------
    def apply_search(self):
        text = self.search_text.strip().lower()
        for name in self.nodes:
            if name.lower().startswith(text):
                self.select_node(name)
                return

    def select_node(self, name):
        self.selected = name
        self.prereqs = self.find_prereqs(name)
        self.dependents = self.find_dependents(name)

    # -----------------------------
    # Drawing
    # -----------------------------
    def draw(self, surface):
        surface.fill((245, 245, 250))

        # Draw search bar
        pygame.draw.rect(surface, (255, 255, 255), self.search_rect, border_radius=5)
        pygame.draw.rect(surface, (0, 0, 0), self.search_rect, 2, border_radius=5)

        text_surf = self.small_font.render(self.search_text or "Search course...", True, (100, 100, 100))
        surface.blit(text_surf, (self.search_rect.x + 10, self.search_rect.y + 7))

        # Draw edges
        for start, end in self.edges:
            x1, y1 = self.nodes[start]
            x2, y2 = self.nodes[end]

            if self.selected:
                if start in self.prereqs and end == self.selected:
                    color = (0, 200, 0)
                elif start == self.selected and end in self.dependents:
                    color = (255, 150, 0)
                else:
                    color = (120, 120, 120)
            else:
                color = (120, 120, 120)

            pygame.draw.line(surface, color, (x1, y1), (x2, y2), 4)

        # Draw nodes
        for name, (x, y) in self.nodes.items():

            if name == self.selected:
                color = (50, 100, 255)
            elif name in self.prereqs:
                color = (0, 200, 0)
            elif name in self.dependents:
                color = (255, 150, 0)
            else:
                color = (100, 150, 255)

            pygame.draw.circle(surface, color, (x, y), 40)

            text = self.font.render(name, True, (255, 255, 255))
            rect = text.get_rect(center=(x, y))
            surface.blit(text, rect)

        self.button_back.draw(surface)
