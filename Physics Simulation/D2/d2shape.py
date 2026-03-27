from abc import ABC

class Shape(ABC):
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.dx = 0
        self.dy = 0
        self.rotation = 0

    def move(self, g):
        self.dy -= g

        self.x += self.dx
        self.y += self.dy

    def detect_collision():
        pass

    def resolve_collision():
        pass