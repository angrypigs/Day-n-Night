from pygame import Surface
from pygame.math import Vector2
from pygame.draw import circle
from random import randint


class Ball:

    def __init__(self, 
                 screen: Surface,
                 coords: tuple[int, int],
                 color: tuple[int, int, int],
                 side: int) -> None:
        self.screen = screen
        self.coords = Vector2(coords)
        self.speed = Vector2(8, 0)
        if side == 1:
            self.speed.x *= -1
        self.speed.rotate_ip(randint(-45, 45))
        self.COLOR = color
        self.side = side

    def draw(self) -> None:
        circle(self.screen, self.COLOR, self.coords, 15)
        self.coords += self.speed