class Vector:
    def init(self, x, y):
        self.x = x
        self.y = y

    def sub(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def mul(self, other):
        return self.x * other.x + self.y * other.y

    def repr(self):
        return f"Vector({self.x}, {self.y})"
    
v1 = Vector(4, 3)
v2 = Vector(1, 1)
print("Subtraction:", v1 - v2)
print("Dot Product:", v1 * v2)
