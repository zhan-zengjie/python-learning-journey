class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


class Shape:
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, r):
        self.r=r

    def area(self):
        return 3.14 * self.r * self.r


class Square(Shape):
    def __init__(self, side):
        self.side=side

    def area(self):
        return self.side * self.side


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w=w
        self.h=h

    def area(self):
        return self.w *self.h


def create_shape(name, *args):
    if name == "circle":
        return Circle(*args)
    elif name == "square":
        return Square(*args)
    elif name == "rectangle":
        return Rectangle(*args)
    else:
        return None


if __name__ == "__main__":
    s1 = Settings()
    s2 = Settings()
    print(s1 is s2)
    s1.language = "Python"
    print(s2.language)

    print(create_shape("circle", 1).area())
    print(create_shape("square", 2).area())
    print(create_shape("rectangle", 2, 3).area())
    print(create_shape("triangle"))
