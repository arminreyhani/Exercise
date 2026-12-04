
import math
from abc import ABC, abstractmethod


class GeometricShape(ABC):

    def __init__(self, symbol="*"):
        self.symbol = symbol

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    @abstractmethod
    def draw(self):
        pass

    def display(self):
        print("\n========== SHAPE INFORMATION ==========")
        print(f"Shape: {self.name}")
        print(f"Area: {self.area():.2f}")
        print(f"Perimeter: {self.perimeter():.2f}")

        print("\n========== SHAPE DRAWING ==========")
        self.draw()
        print("========================================")



class Rectangle(GeometricShape):

    name = "Rectangle"

    def __init__(self, width, height, symbol="*"):
        super().__init__(symbol)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def draw(self):
        for _ in range(self.height):
            print(self.symbol * self.width)



class Square(GeometricShape):

    name = "Square"

    def __init__(self, side, symbol="*"):
        super().__init__(symbol)
        self.side = side

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side

    def draw(self):
        for _ in range(self.side):
            print(self.symbol * self.side)



class Circle(GeometricShape):

    name = "Circle"

    def __init__(self, radius, symbol="*"):
        super().__init__(symbol)
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

    def draw(self):
        radius = self.radius

        for y in range(-radius, radius + 1):
            line = ""

            for x in range(-2 * radius, 2 * radius + 1):
                if (x / 2) ** 2 + y ** 2 <= radius ** 2:
                    line += self.symbol
                else:
                    line += " "

            print(line.rstrip())



class Triangle(GeometricShape):

    name = "Triangle"

    def __init__(self, side_a, side_b, side_c, symbol="*"):
        super().__init__(symbol)

        if (side_a <= 0 or side_b <= 0 or side_c <= 0):
            raise ValueError("Triangle sides must be positive!")

        if (side_a + side_b <= side_c or
                side_a + side_c <= side_b or
                side_b + side_c <= side_a):
            raise ValueError("Invalid triangle sides!")

        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c

    def area(self):
        s = self.perimeter() / 2

        return math.sqrt(
            s * (s - self.side_a) *
            (s - self.side_b) *
            (s - self.side_c)
        )

    def perimeter(self):
        return self.side_a + self.side_b + self.side_c

    def draw_line(self, grid, x1, y1, x2, y2):
        dx = abs(x2 - x1)
        dy = -abs(y2 - y1)

        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1

        error = dx + dy

        while True:
            grid[y1][x1] = self.symbol

            if x1 == x2 and y1 == y2:
                break

            double_error = 2 * error

            if double_error >= dy:
                error += dy
                x1 += sx

            if double_error <= dx:
                error += dx
                y1 += sy

    def draw(self):
        base, side_left, side_right = sorted(
            [self.side_a, self.side_b, self.side_c],
            reverse=True
        )

        vertex_x = (
            side_left ** 2 + base ** 2 - side_right ** 2
        ) / (2 * base)

        vertex_height = math.sqrt(
            max(0, side_left ** 2 - vertex_x ** 2)
        )

        scale = min(2.0, 30.0 / base)

        base_width = max(2, round(base * scale * 2))
        triangle_height = max(1, round(vertex_height * scale))

        peak_x = round(vertex_x * scale * 2)

        grid = [
            [" " for _ in range(base_width + 1)]
            for _ in range(triangle_height + 1)
        ]

        point_a = (0, triangle_height)
        point_b = (base_width, triangle_height)
        point_c = (
            max(0, min(base_width, peak_x)),
            0
        )

        self.draw_line(grid, *point_a, *point_b)
        self.draw_line(grid, *point_a, *point_c)
        self.draw_line(grid, *point_c, *point_b)

        for row in grid:
            print("".join(row).rstrip())
