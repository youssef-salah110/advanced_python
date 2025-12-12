class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

class Circle(Shape):
    def init(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

class ShapeRectangle(Shape):
    def init(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


def print_shape_area(shape: Shape):
    print("Area =", shape.area())

shapes = [Circle(3), ShapeRectangle(4, 6)]
for s in shapes:
    print_shape_area(s)