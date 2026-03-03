from pygame import Rect, Surface



class Brick(Rect):

    def __init__(self,
                 screen: Surface,
                 coords: tuple[int, int],
                 color: tuple[int, int, int],
                 side: int) -> None:
        super().__init__(coords, (40, 40))
        self.screen = screen
        self.side = side
        self.surf = Surface((40, 40))
        self.surf.fill(color)

    def draw(self) -> None:
        self.screen.blit(self.surf, self.topleft)
