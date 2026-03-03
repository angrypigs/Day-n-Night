import pygame
from pygame.math import Vector2
import sys
from math import sqrt

from src.brick import Brick
from src.ball import Ball
from random import randint

class Game:

    def __init__(self) -> None:
        self.WIDTH = 880
        self.HEIGHT = 880
        self.X_CORNER = 40
        self.Y_CORNER = 40
        self.COLORS = ((212, 229, 221), (21, 69, 78))
        pygame.init()
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Day 'n Night")
        self.bricks = [[Brick(self.screen, 
                              (self.X_CORNER + 40 * x, 
                               self.Y_CORNER + 40 * y),
                              self.COLORS[0] if x < 10 else self.COLORS[1],
                              0 if x < 10 else 1)
                              for x in range(20)]
                              for y in range(20)]
        self.balls = [Ball(self.screen,
                           (self.X_CORNER + 200, self.Y_CORNER + 400),
                           self.COLORS[1], 1),
                        Ball(self.screen,
                           (self.X_CORNER + 600, self.Y_CORNER + 400),
                           self.COLORS[0], 0)]
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            self.screen.fill((0, 0, 0))
            for row in self.bricks:
                for brick in row:
                    brick.draw()
            for ball in self.balls:
                ball.draw()
                if (ball.coords.x < self.X_CORNER + 20 or 
                    ball.coords.x > self.HEIGHT - self.X_CORNER - 20):
                    ball.coords -= ball.speed
                    ball.speed.x *= -1
                if (ball.coords.y < self.Y_CORNER + 20 or 
                    ball.coords.y > self.HEIGHT - self.Y_CORNER - 20):
                    ball.coords -= ball.speed
                    ball.speed.y *= -1
                x = int((ball.coords.x - self.X_CORNER) // 40)
                y = int((ball.coords.y - self.Y_CORNER) // 40)
                for j in range(x - 1, x + 2):
                    for i in range(y - 1, y + 2):
                        if (0 <= i < 20 and 0 <= j < 20 and 
                            ball.side == self.bricks[i][j].side):
                            collision = self.circle_rect(ball.coords, self.bricks[i][j].topleft)
                            if collision[0]:
                                ball.coords -= ball.speed
                                if collision[1] == 0:
                                    ball.speed.y *= -1
                                elif collision[1] == 1:
                                    ball.speed.x *= -1
                                new_side = abs(ball.side - 1)
                                self.bricks[i][j].surf.fill(self.COLORS[new_side])
                                self.bricks[i][j].side = new_side

            pygame.display.flip()
            pygame.time.Clock().tick(90)
        
    def circle_rect(self, c_coords: Vector2, r_coords: tuple[int, int]):
        test_x = c_coords.x
        test_y = c_coords.y

        side = 0
        if c_coords.x < r_coords[0]:
            test_x = r_coords[0]
            side = 1
        elif c_coords.x > r_coords[0] + 40:
            test_x = r_coords[0] + 40
            side = 1

        if c_coords.y < r_coords[1]:
            test_y = r_coords[1]
            side = 0
        elif c_coords.y > r_coords[1] + 40:
            test_y = r_coords[1] + 40
            side = 0

        dist_x = c_coords.x - test_x
        dist_y = c_coords.y - test_y
        distance = sqrt((dist_x * dist_x) + (dist_y * dist_y))

        if distance < 18:
            return (True, side)

        return (False, None)

