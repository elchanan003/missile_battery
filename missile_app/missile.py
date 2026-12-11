import random


class Missile:
    def __init__(self, name, hit_chance):
        self.name = name
        self.hit_chance = hit_chance
        self.failed = False

    def can_launch(self):
        return not self.failed

    def launch(self):
        """Returns True on hit, False on miss. A missed missile is marked as failed."""
        hit = random.randint(1, 100) <= self.hit_chance
        if not hit:
            self.failed = True
        return hit

    def __str__(self):
        status = "FAILED" if self.failed else "ready"
        return f"{self.name} ({self.hit_chance}%) - {status}"
