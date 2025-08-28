import random

class Dwarf:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.skills = {}

    def move(self, dx, dy, world):
        new_x = self.x + dx
        new_y = self.y + dy

        if 0 <= new_x < world.width and 0 <= new_y < world.height:
            # For now, let's assume dwarves can move through any tile
            # We will add collision detection later
            self.x = new_x
            self.y = new_y

    def update(self, world):
        # Simple random movement for now
        dx = random.choice([-1, 0, 1])
        dy = random.choice([-1, 0, 1])
        self.move(dx, dy, world)
