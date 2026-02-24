import pygame
from .screen_base import ScreenBase
from .widgets import Button
from data.course_data import courses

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
            "Maths": ["Mathematics", "Economics", "Physics"],
            "Writing": ["English Literature", "History", "Psychology"],
            "Creativity": ["Art & Design", "Media Studies"],
            "Social Sciences": ["Psychology", "Sociology", "Politics"],
            "Technology": ["Computer Science", "Physics"],
            "Business": ["Business", "Economics"],
            "Humanities": ["History", "Politics", "Geography"]
        }

        self.recommended = []
        self.selected_subject = None
        self.similar_subjects = []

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

        scores = {s: 0 for s in courses}

        for interest in active:
            for subject in self.interest_map[interest]:
                scores[subject] += 1

        sorted_subjects = sorted(
            scores.items(),
            key=lambda x: (-x[1], -courses[x[0]]["difficulty"])
        )

        self.recommended = [s for s, score in sorted_subjects[:3] if score > 0]

    def find_similar(self, subject):
        base = courses[subject]
        sims = []

        for name, info in courses.items():
            if name == subject:
                continue

            shared_skills = len(set(base["skills"]) & set(info["skills"]))
            diff_close = abs(base["difficulty"] - info["difficulty"]) <= 2
            work_close = abs(base["workload"] - info["workload"]) <= 2

            score = shared_skills + diff_close + work_close
            if score >= 2:
                sims.append(name)

        self.similar_subjects = sims[:5]

    # ---------------- Event Handling ----------------
    def handle_event(self, event):
        self.button_back.handle_event(event)
        self.button_apply.handle_event(event)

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

            # Recommended subject cards
            if 300 < mx < 900:
                y = 180
                for subject in self.recommended:
                    rect = pygame.Rect(300, y, 550, 100)
                    if rect.collidepoint(mx, my):
                        self.selected_subject = subject
                        self.find_similar(subject)
                    y += 120

            # Profile buttons
            if self.selected_subject:
                add_btn = pygame.Rect(950, 880, 220, 55)
                time_btn = pygame.Rect(950, 945, 220, 55)

                if add_btn.collidepoint(mx, my):
                    self.app.set_screen("schedule")

                if time_btn.collidepoint(mx, my):
                    self.app.screens["timetable"].selected_subject = self.selected_subject
                    self.app.set_screen("timetable")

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

        # Recommended subjects
        rec_title = self.font.render("Recommended Subjects", True, (0, 0, 80))
        surface.blit(rec_title, (300, 120))

        y = 180
        for subject in self.recommended:
            pygame.draw.rect(surface, (220, 220, 255), (300, y, 550, 100))
            name = self.small_font.render(subject, True, (0, 0, 0))
            diff = self.tiny_font.render(f"Difficulty: {courses[subject]['difficulty']}", True, (0, 0, 0))
            work = self.tiny_font.render(f"Workload: {courses[subject]['workload']}", True, (0, 0, 0))

            surface.blit(name, (320, y + 10))
            surface.blit(diff, (320, y + 55))
            surface.blit(work, (500, y + 55))

            y += 120

        # Subject profile panel
        if self.selected_subject:
            pygame.draw.rect(surface, (255, 255, 255), (900, 120, 650, 880))
            pygame.draw.rect(surface, (0, 0, 0), (900, 120, 650, 880), 2)

            s = self.selected_subject
            info = courses[s]

            y2 = 140

            # Title
            title = self.font.render(s, True, (0, 0, 0))
            surface.blit(title, (920, y2))
            y2 += 60

            # Description
            desc = self.tiny_font.render(info["description"], True, (0, 0, 0))
            surface.blit(desc, (920, y2))
            y2 += 40

            # Difficulty / Workload / Assessment
            for label in [
                f"Difficulty: {info['difficulty']}",
                f"Workload: {info['workload']}",
                f"Assessment: {info['assessment']}"
            ]:
                surface.blit(self.tiny_font.render(label, True, (0, 0, 0)), (920, y2))
                y2 += 30

            # Skills
            surface.blit(self.small_font.render("Skills:", True, (0, 0, 0)), (920, y2))
            y2 += 40
            for skill in info["skills"]:
                surface.blit(self.tiny_font.render(f"- {skill}", True, (0, 0, 0)), (940, y2))
                y2 += 30

            # Careers
            y2 += 20
            surface.blit(self.small_font.render("Careers:", True, (0, 0, 0)), (920, y2))
            y2 += 40
            for c in info["careers"]:
                surface.blit(self.tiny_font.render(f"- {c}", True, (0, 0, 0)), (940, y2))
                y2 += 30

            # Similar subjects
            y2 += 20
            surface.blit(self.small_font.render("Similar Subjects:", True, (0, 0, 0)), (920, y2))
            y2 += 40
            for sim in self.similar_subjects:
                surface.blit(self.tiny_font.render(f"- {sim}", True, (0, 0, 0)), (940, y2))
                y2 += 30

            # Buttons (bottom)
            pygame.draw.rect(surface, (220, 255, 220), (950, 880, 220, 55))
            pygame.draw.rect(surface, (200, 240, 200), (950, 880, 220, 55), 2)
            surface.blit(self.small_font.render("Add to A Levels", True, (0, 80, 0)), (970, 895))

            pygame.draw.rect(surface, (220, 220, 255), (950, 945, 220, 55))
            pygame.draw.rect(surface, (200, 200, 240), (950, 945, 220, 55), 2)
            surface.blit(self.small_font.render("Add to Timetable", True, (0, 0, 80)), (960, 960))

        # Buttons
        self.button_back.draw(surface)
        self.button_apply.draw(surface)
