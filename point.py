
class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    @property
    def left(self):
        return Point(self.x - 1, self.y)

    @property
    def right(self):
        return Point(self.x + 1, self.y)

    @property
    def above(self):
        return Point(self.x, self.y + 1)

    @property
    def below(self):
        return Point(self.x, self.y - 1)

    def __eq__(self, other):
        if isinstance(other, self.__class__):
            return self.x == other.x and self.y == other.y
        else:
            return False

    def __str__(self):
        return f"({self.x}, {self.y})"