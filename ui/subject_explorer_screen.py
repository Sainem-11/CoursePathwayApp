import pygame
from .screen_base import ScreenBase
from .widgets import Button
from data.course_data import subjects

NAME_TO_SUBJECT = {s["name"]: s for s in subjects}


class SubjectExplorerScreen(ScreenBase):
    def __init__(self, app):
        super().__init__(app)

        self.font = pygame.font.SysFont("arial", 32)
        self.small_font = pygame.font.SysFont("arial", 22)
        self.tiny_font = pygame.font.SysFont("arial", 18)

        # Sidebar interests
        self.interests = {
            "Science": False,
            "Maths": False,
            "Writing": False,
            "Creativity": False,
            "Social Sciences": False,
            "Technology": False,
            "Business": False,
            "Humanities": False
        }

        # Mapping interests → subjects
        self.interest_map = {
            "Science": ["Biology", "Chemistry", "Physics"],
            "Maths": ["Maths", "Physics"],
            "Writing": ["English Literature", "History", "Psychology"],
            "Creativity": ["Art"],
            "Social Sciences": ["Psychology"],
            "Technology": ["Computer Science", "Physics"],
            "Business": ["Business"],
            "Humanities": ["History", "Geography"]
        }

        # Scores for ordering
        self.scores = {s["name"]: 0 for s in subjects}

        # Scrolling
        self.scroll_offset = 0
        self.max_scroll = 0

        # Buttons
        self.button_back = Button(
            rect=(20, 20, 120, 50),
            text="Back",
            font=self.small_font,
            bg_color=(220, 220, 220),
            hover_color=(200, 200, 200),
            text_color=(0, 0, 0),
            callback=lambda: self.app.set_screen("home")
        )

        self.button_apply = Button(
            rect=(160, 20, 200, 50),
            text="Apply Interests",
            font=self.small_font,
            bg_color=(220, 255, 220),
            hover_color=(200, 240, 200),
            text_color=(0, 80, 0),
            callback=self.update_recommendations
        )

    # ---------------- Recommendation Logic ----------------
    def update_recommendations(self):
        active = [i for i, v in self.interests.items() if v]

        # Reset scores
        self.scores = {s["name"]: 0 for s in subjects}

        # Add points for each matching interest
        for interest in active:
            for subject in self.interest_map[interest]:
                if subject in self.scores:
                    self.scores[subject] += 1

    # ---------------- Event Handling ----------------
    def handle_event(self, event):
        self.button_back.handle_event(event)
        self.button_apply.handle_event(event)

        # Scroll wheel
        if event.type == pygame.MOUSEWHEEL:
            self.scroll_offset += event.y * 40
            self.scroll_offset = max(min(self.scroll_offset, 0), -self.max_scroll)

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            # Sidebar interest selection
            if mx < 260:
                y = 140
                for interest in self.interests:
                    box = pygame.Rect(40, y, 30, 30)
                    if box.collidepoint(mx, my):
                        self.interests[interest] = not self.interests[interest]
                    y += 50
                return

            # Subject cards
            y = 180 + self.scroll_offset
            ordered = sorted(subjects, key=lambda s: -self.scores[s["name"]])

            for s in ordered:
                card_rect = pygame.Rect(300, y, 900, 140)
                add_btn = pygame.Rect(1100, y + 40, 120, 50)

                # Add to A-levels button
                if add_btn.collidepoint(mx, my):
                    schedule = self.app.screens["schedule"]
                    name = s["name"]
                    schedule.selected[name] = not schedule.selected.get(name, False)
                    return

                y += 160

    # ---------------- Drawing ----------------
    def draw(self, surface):
        surface.fill((245, 245, 250))

        # Title
        title = self.font.render("Subject Explorer", True, (0, 0, 80))
        surface.blit(title, (self.app.width//2 - 180, 40))

        # Sidebar
        y = 140
        for interest, val in self.interests.items():
            pygame.draw.rect(surface, (0, 0, 0), (40, y, 30, 30), 2)
            if val:
                pygame.draw.rect(surface, (50, 150, 255), (40, y, 30, 30))

            label = self.small_font.render(interest, True, (0, 0, 0))
            surface.blit(label, (90, y + 5))
            y += 50

        # Subjects title
        rec_title = self.font.render("All Subjects (Ordered)", True, (0, 0, 80))
        surface.blit(rec_title, (300, 120))

        # Ordered subjects
        y = 180 + self.scroll_offset
        ordered = sorted(subjects, key=lambda s: -self.scores[s["name"]])

        total_height = len(ordered) * 160
        self.max_scroll = max(0, total_height - 700)

        for s in ordered:
            pygame.draw.rect(surface, (220, 220, 255), (300, y, 900, 140))

            name = self.small_font.render(f"{s['name']}  (Score: {self.scores[s['name']]})", True, (0, 0, 0))
            surface.blit(name, (320, y + 10))

            # Show interests, careers, skills
            interests_txt = self.tiny_font.render("Interests: " + ", ".join(s.get("interests", [])), True, (0, 0, 0))
            careers_txt = self.tiny_font.render("Careers: " + ", ".join(s.get("careers", [])), True, (0, 0, 0))
            skills_txt = self.tiny_font.render("Skills: " + ", ".join(s.get("skills", [])), True, (0, 0, 0))

            surface.blit(interests_txt, (320, y + 50))
            surface.blit(careers_txt, (320, y + 75))
            surface.blit(skills_txt, (320, y + 100))

            # Add-to-A-Levels button
            schedule = self.app.screens["schedule"]
            selected = schedule.selected.get(s["name"], False)

            btn_color = (180, 255, 180) if selected else (220, 255, 220)
            pygame.draw.rect(surface, btn_color, (1100, y + 40, 120, 50))
            pygame.draw.rect(surface, (0, 80, 0), (1100, y + 40, 120, 50), 2)

            btn_text = "Added" if selected else "Add"
            surface.blit(self.small_font.render(btn_text, True, (0, 80, 0)), (1130, y + 55))

            y += 160

        # Buttons
        self.button_back.draw(surface)
        self.button_apply.draw(surface)
