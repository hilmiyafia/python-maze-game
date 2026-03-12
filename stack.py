from point import Point

class Stack:

    def __init__(self):
        self.stack = []

    def append(self, item):
        self.stack.append(item)

    def sort(self, key=None, reverse=False):
        self.stack.sort(key=key, reverse=reverse)

    def pop(self, index=-1):
        return self.stack.pop(index)

    def index(self, item):
        if isinstance(item, Point):
            for index in range(len(self.stack)):
                if self.stack[index][0] == item:
                    return index
            return None
        else:
            return self.stack.index(item)

    def __contains__(self, reference):
        if isinstance(reference, Point):
            for item in self.stack:
                if reference == item[0]:
                    return True
            return False
        else:
            return reference in self.stack

    def __getitem__(self, index):
        if isinstance(index, Point):
            return self.stack[self.index(index)]
        else:
            return self.stack[index]

    def __setitem__(self, index, value):
        if isinstance(index, Point):
            self.stack[self.index(index)] = value
        else:
            self.stack[index] = value