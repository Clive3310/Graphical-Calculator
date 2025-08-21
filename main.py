import pygame as pg


pg.init()


def frange(start: float | int, end: float | int, step: float | int, exp: int) -> map:
    start, end, step = int(start * exp), int(end * exp), int(step * exp)
    return map(lambda x: round(x * (1 / exp), len(str(exp))), range(start, end, step))


def make_table(func, values: map, round_error: int = 7):
    return map(lambda x: (x, round(func(x), round_error)), values)


class Input_win:

    def __init__(self, width, height) -> None:
        self.width, self.height = width, height
        self.s = pg.surface.Surface((width, height))
        self.s.fill((100, 100, 100))


class Canvas:

    def __init__(self, width, height, resolution, pos) -> None:  # resolution is num of pixels for 1 X AND Y values
        self.width, self.height, self.pos = width, height, pos
        self.resolution = resolution
        self.s = pg.surface.Surface((width, height))
        self.s.fill((200, 200, 200))
        self.center = width // 2 - 1, height // 2
        pg.draw.line(self.s, (0, 0, 0), (self.center[0], 0), (self.center[0], self.height))
        pg.draw.line(self.s, (0, 0, 0), (0, self.center[1]), (self.width, self.center[1]))

        self.width_n = self.width // resolution
        self.height_n = self.height // resolution

        # Draw lines indicating X and Y values
        for x in range(1, self.width_n):
            pg.draw.line(self.s, (0, 0, 0), (self.center[0] + x * resolution, self.center[1] - 2), (self.center[0] + x * resolution, self.center[1] + 2))
            pg.draw.line(self.s, (0, 0, 0), (self.center[0] - x * resolution, self.center[1] - 2), (self.center[0] - x * resolution, self.center[1] + 2))
        for y in range(1, self.height_n):
            pg.draw.line(self.s, (0, 0, 0), (self.center[0] - 2, self.center[1] + y * resolution), (self.center[0] + 2, self.center[1] + y * resolution))
            pg.draw.line(self.s, (0, 0, 0), (self.center[0] - 2, self.center[1] - y * resolution), (self.center[0] + 2, self.center[1] - y * resolution))

    def re_coord(self, coords):
        coords = self.center[0] + self.resolution * coords[0], self.center[1] - self.resolution * coords[1]
        return coords

    def draw_func(self, func):
        table = make_table(func, frange(-self.width_n // 2, self.width_n // 2 + 1, 0.1, 10))
        re_table = []
        for pos in table:
            re_table.append(self.re_coord(pos))
        pg.draw.aalines(self.s, (0, 0, 0), False, re_table)
    
    def draw_point(self, pos):
        pg.draw.rect(self.s, (0, 0, 0), (pos[0], pos[1], 1, 1))


class Main_window:

    def __init__(self, width, height, input_win: Input_win, canvas: Canvas) -> None:
        self.width, self.height = width, height
        self.s = pg.surface.Surface((width, height))
        self.in_w = input_win
        self.canvas = canvas
        self.s.blit(self.in_w.s, (0, 0))
        self.s.blit(canvas.s, (input_win.s.get_width(), 0))
    
    def mainloop(self):
        screen = pg.display.set_mode((self.width, self.height))
        pg.display.set_caption('Graphical Calculator')
        pg.display.set_icon(pg.image.load('./res/logo.png'))

        while True:
            for e in pg.event.get():
                if e.type == pg.QUIT:
                    return
                elif e.type == pg.MOUSEBUTTONDOWN:
                    self.canvas.draw_func(lambda x: x)
            
            self.update()
            screen.blit(self.s, (0, 0))
            pg.display.flip()
    
    def update(self):
        self.s.blit(self.in_w.s, (0, 0))
        self.s.blit(self.canvas.s, (self.in_w.s.get_width(), 0))


def main():
    input_win = Input_win(200, 400)
    canvas = Canvas(400, 400, 20, (200, 0))
    main_window = Main_window(600, 400, input_win, canvas)
    main_window.mainloop()


if __name__ == '__main__':
    main()
