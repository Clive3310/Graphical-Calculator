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
        except Exception as e:
            table.append(None)
    return table


class Button:

    def __init__(self, width, height, color, text, func=lambda x: print(x)) -> None:
        self.width = width
        self.height = height
        self.color = color
        self.text = text
        self.func = func
        self.box = None
        self.font = pg.font.SysFont('Calibri', 20)

        self.s = pg.surface.Surface((self.width, self.height))
        self.s.fill(self.color)
        self.ren_text = self.font.render(self.text, True, (0, 0, 0))
        self.s.blit(self.ren_text, (self.width // 2 - self.ren_text.get_width() // 2, self.height // 2 - self.ren_text.get_height() // 2 + 1))
    
    def draw(self, surf: pg.Surface, dest, pos):
        if self.box is None:
            self.box = pg.rect.Rect(dest[0] + pos[0], dest[1] + pos[1], self.width, self.height)
        surf.blit(self.s, dest)
    
    def check_pressed(self, mouse_pos):
        if self.box is None:
            print('Error: Button hasnt been drawn')
            return
        return self.box.collidepoint((mouse_pos[0], mouse_pos[1]))

    def activate(self):
        self.func()


class Text_panel:
    
    def __init__(self, text, limit_l=19) -> None:
        self.font = pg.font.SysFont('Calibri', 30)
        self.color = (0, 0, 0)
        self.text = text
        self.ren_text = self.font.render(text, True, self.color)
        self.text_height = self.ren_text.get_height()
        self.stock_width = self.font.render('1', True, self.color).get_width()

        self.limit_length = limit_l
        self.good_symb = '0123456789-+/*().^²√x'
    
    def update_to_new(self, text: str):
        self.text = text
        self.ren_text = self.font.render(text, True, self.color)
    
    def add(self, symb: str):
        if self.text and self.text[0] not in self.good_symb:
            self.text = ''
        if symb in self.good_symb and len(self.text) < self.limit_length:
            self.text = self.text + symb
        self.ren_text = self.font.render(self.text, True, self.color) 
    
    def b_space(self):
        if self.text:
            if self.text[0] not in self.good_symb:
                self.text = ''
            else:
                self.text = self.text[:-1]
            self.ren_text = self.font.render(self.text, True, self.color)
    
    def draw(self, surf: pg.Surface, end, height):
        pos = end - self.ren_text.get_width() - 5, height
        surf.blit(self.ren_text, pos)

        if not self.text:
            pg.draw.rect(surf, (50, 50, 50), (end - self.stock_width - 5, height, self.stock_width, self.text_height))


class Input_win:

    def __init__(self, width, height, c) -> None:
        self.width, self.height = width, height
        self.c = c
        self.s = pg.surface.Surface((width, height))
        self.s.fill((100, 100, 100))

        self.butt = Button(40, 20, (120, 120, 255), 'plot', self.plot)
        self.butt.draw(self.s, (180, 70), (0, 0))

        self.ip = Text_panel('', 26)
        self.ip.draw(self.s, self.width, 35)
    
    def handle_press(self, mouse_pos):
        if self.butt.check_pressed(mouse_pos):
            self.butt.activate()
        
    def update(self):
        self.s.fill((100, 100, 100))
        self.butt.draw(self.s, (180, 70), (0, 0))
        self.ip.draw(self.s, self.width, 35)
    
    def plot(self):
        self.c.clear()
        self.c.draw_func(lambda x: eval(sqrt_for_eval(self.ip.text.replace('^', '**'))))


class Canvas:

    def __init__(self, width, height, resolution, pos) -> None:  # resolution is num of pixels for 1 X AND Y values
        self.width, self.height, self.pos = width, height, pos
        self.resolution = resolution
        self.s = pg.surface.Surface((width, height))
        self.s.fill((200, 200, 200))
        self.center = width // 2 - 1, height // 2
        self.width_n = self.width // self.resolution
        self.height_n = self.height // self.resolution

        self.clear()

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
    
    def clear(self):
        self.s.fill((200, 200, 200))
        pg.draw.line(self.s, (0, 0, 0), (self.center[0], 0), (self.center[0], self.height))
        pg.draw.line(self.s, (0, 0, 0), (0, self.center[1]), (self.width, self.center[1]))

        # Draw lines indicating X and Y values
        for x in range(1, self.width_n):
            pg.draw.line(self.s, (0, 0, 0), (self.center[0] + x * self.resolution, self.center[1] - 2), (self.center[0] + x * self.resolution, self.center[1] + 2))
            pg.draw.line(self.s, (0, 0, 0), (self.center[0] - x * self.resolution, self.center[1] - 2), (self.center[0] - x * self.resolution, self.center[1] + 2))
        for y in range(1, self.height_n):
            pg.draw.line(self.s, (0, 0, 0), (self.center[0] - 2, self.center[1] + y * self.resolution), (self.center[0] + 2, self.center[1] + y * self.resolution))
            pg.draw.line(self.s, (0, 0, 0), (self.center[0] - 2, self.center[1] - y * self.resolution), (self.center[0] + 2, self.center[1] - y * self.resolution))


class Main_window:

    def __init__(self, width, height, input_win: Input_win, canvas: Canvas) -> None:
        self.width, self.height = width, height
        self.s = pg.surface.Surface((width, height))
        self.in_w = input_win
        self.canvas = canvas
        self.s.blit(self.in_w.s, (0, 0))
        self.s.blit(canvas.s, (0, input_win.s.get_height()))
    
    def mainloop(self):
        screen = pg.display.set_mode((self.width, self.height))
        pg.display.set_caption('Graphical Calculator')
        pg.display.set_icon(pg.image.load('./res/logo.png'))

        while True:
            for e in pg.event.get():
                if e.type == pg.QUIT:
                    return
                elif e.type == pg.KEYDOWN:
                    if e.key == pg.K_BACKSPACE:
                        self.in_w.ip.b_space()
                    else:
                        self.in_w.ip.add(e.unicode)
                elif e.type == pg.MOUSEBUTTONDOWN:
                    self.in_w.handle_press(e.pos)
            
            self.update()
            screen.blit(self.s, (0, 0))
            pg.display.flip()
    
    def update(self):
        self.in_w.update()
        self.s.blit(self.in_w.s, (0, 0))
        self.s.blit(self.canvas.s, (0, self.in_w.s.get_height()))


def main():
    canvas = Canvas(400, 400, 5, (0, 100))
    input_win = Input_win(400, 100, canvas)
    main_window = Main_window(400, 500, input_win, canvas)
    main_window.mainloop()


if __name__ == '__main__':
    main()
