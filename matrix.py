
class Matrix:
    
    def __init__(self, width, height, value=None):
        self.array = [[value] * height for _ in range(width)]
        self.width = width
        self.height = height
    
    def __setitem__(self, point, value):
        self.array[point.x][point.y] = value

    def __getitem__(self, point):
        return self.array[point.x][point.y]