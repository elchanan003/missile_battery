from missile_app.missile import Missile
from missile_app.missile_types import MISSILE_TYPES
from missile_app.exceptions import UnknownMissileTypeError, InvalidIndexError, NotEnoughMissilesError


class Battery:
    def __init__(self):
        self.missiles = []

    def add(self, name, amount):
        if name not in MISSILE_TYPES:
            raise UnknownMissileTypeError(f"Unknown missile type: {name}")
        if amount <= 0:
            raise ValueError("Amount must be positive")
        for _ in range(amount):
            self.missiles.append(Missile(name, MISSILE_TYPES[name]))

    def remove(self, index):
        if index < 0 or index >= len(self.missiles):
            raise InvalidIndexError(f"No missile at index {index}")
        return self.missiles.pop(index)

    def launch(self, name, amount):
        """Launch `amount` ready missiles of type `name`. Returns list of (name, hit)."""
        if name not in MISSILE_TYPES:
            raise UnknownMissileTypeError(f"Unknown missile type: {name}")
        ready = [m for m in self.missiles if m.name == name and m.can_launch()]
        if len(ready) < amount:
            raise NotEnoughMissilesError(
                f"Only {len(ready)} ready '{name}' missiles, requested {amount}"
            )
        return self._launch_missiles(ready[:amount])

    def launch_all(self):
        """Total war: launch every missile that can still be launched."""
        ready = [m for m in self.missiles if m.can_launch()]
        return self._launch_missiles(ready)

    def _launch_missiles(self, missiles):
        results = []
        for missile in missiles:
            hit = missile.launch()
            if hit:
                self.missiles.remove(missile)   # hit -> removed
            # miss -> stays in the list, marked as failed
            results.append((missile.name, hit))
        return results
