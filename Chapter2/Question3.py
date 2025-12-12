class Point:
    __slots__ = ('x','y')  
    def __init__(self, x, y):
        self.x = x
        self.y = y

first_point = Point(1, 2)  

second_point = Point(1, 2, 3)  
