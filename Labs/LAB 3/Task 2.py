from abc import ABC, abstractmethod

class DrawAPI(ABC):
    @abstractmethod
    def draw_circle(self, x: int, y: int, radius: int):
        pass

class RedCircle(DrawAPI):
    def draw_circle(self, x: int, y: int, radius: int):
        print(f"Drawing Circle [color: Red, x: {x}, y: {y}, radius: {radius}]")

class GreenCircle(DrawAPI):
    def draw_circle(self, x: int, y: int, radius: int):
        print(f"Drawing Circle [color: Green, x: {x}, y: {y}, radius: {radius}]")

class Shape(ABC):
    def __init__(self, draw_api: DrawAPI):
        self.draw_api = draw_api

    @abstractmethod
    def draw(self):
        pass

class Circle(Shape):
    def __init__(self, x: int, y: int, radius: int, draw_api: DrawAPI):
        super().__init__(draw_api)
        self.x = x
        self.y = y
        self.radius = radius

    def draw(self):
        self.draw_api.draw_circle(self.x, self.y, self.radius)

class BridgePatternDemo:
    @staticmethod
    def main():
        red_circle = Circle(100, 100, 10, RedCircle())
        green_circle = Circle(200, 200, 20, GreenCircle())
        red_circle.draw()
        green_circle.draw()

if __name__ == "__main__":
    BridgePatternDemo.main()
