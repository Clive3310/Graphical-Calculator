import pygame as pg
from math import sqrt, sin, cos


pg.init()


def sqrt_for_eval(str: str):
    if '√' not in str:
        return str
    
    while '√' in str:
        pos = str.find('√')
        
        if str[pos + 1] == '(':
            i = 1
            n = pos + 1
            end_pos = 0
            for ch in str[pos + 2:]:
                if ch == '(':
                    i += 1
                elif ch == ')':
                    i -= 1
                
                if not i:
                    end_pos = n
                    break
                    
                n += 1

            str = str.replace('√', ' ')
            str = str[:end_pos + 2] + ' ** 0.5' + str[end_pos + 2:]
        else:
            str = str[:pos] + str[pos + 1] + ' ** 0.5' + str[pos + 2:]

    return str


def frange(start: float | int, end: float | int, step: float | int, exp: int) -> map:
    start, end, step = int(start * exp), int(end * exp), int(step * exp)
    return map(lambda x: round(x * (1 / exp), len(str(exp))), range(start, end, step))


def make_table_safe(func, values: map | list, round_error: int = 7):
    table = []
    for x in values:
        y = 0
        try:
            y = round(func(x), round_error)
            table.append((x, y))
        except ZeroDivisionError:  # Stupidest 'solution' ever
            table.append((x, 100))
        except Exception as e:
            table.append(None)        
    return table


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
        table = make_table_safe(func, frange(-self.width_n // 2, self.width_n // 2 + 1, 0.1, 10))
        re_table = []
        temp = []
        for pos in table:
            if pos is None:
                if temp:
                    re_table.append(temp)
                    temp = []
                continue
            temp.append(self.re_coord(pos))
        if temp:
            re_table.append(temp)

        for t in re_table:
            pg.draw.aalines(self.s, (0, 0, 0), False, t)
    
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
                    self.canvas.draw_func(lambda x: eval(sqrt_for_eval('√x')))
            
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
