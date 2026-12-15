import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, PURPLE, AMBER, ORANGE, RED, GREEN

SHIRTS = [BLUE, TEAL, PURPLE]
PANTS = [AMBER, ORANGE]


def outfit(shirt, pants):
    top = m.Square(0.42, stroke_width=0, fill_color=shirt, fill_opacity=0.95)
    low = m.Rectangle(width=0.42, height=0.5, stroke_width=0, fill_color=pants, fill_opacity=0.95).next_to(top, m.DOWN, buff=0.05)
    return m.VGroup(top, low)


def box(x):
    return m.VMobject(color=INK, stroke_width=3).set_points_as_corners([[x - 0.7, -0.6, 0], [x - 0.7, -1.8, 0], [x + 0.7, -1.8, 0], [x + 0.7, -0.6, 0]])


class Room(Piece):
    def construct(self):
        title = words("Regla del producto: 3 camisas y 2 pantalones", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        shirts = m.VGroup(*[m.Square(0.5, stroke_width=0, fill_color=c, fill_opacity=0.95) for c in SHIRTS]).arrange(m.DOWN, buff=0.8).move_to([-4.6, -0.6, 0])
        pants = m.VGroup(*[m.Rectangle(width=0.5, height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.95) for c in PANTS]).arrange(m.RIGHT, buff=0.9).move_to([-1.6, 2.0, 0])
        self.play(m.FadeIn(shirts), m.FadeIn(pants))
        outfits = m.VGroup()
        for i, shirt in enumerate(SHIRTS):
            for j, pant in enumerate(PANTS):
                outfits.add(outfit(shirt, pant).move_to([pants[j].get_x(), shirts[i].get_y(), 0]))
        self.play(m.LaggedStart(*[m.FadeIn(o, scale=0.6) for o in outfits], lag_ratio=0.2), run_time=2)
        count = tex(r"3 \times 2 = 6", size=54).move_to([3.4, 0, 0])
        self.play(m.Write(count))
        self.wait(1.8)
        self.play(m.FadeOut(shirts), m.FadeOut(pants), m.FadeOut(outfits), m.FadeOut(count))

        second = words("Palomar: 5 objetos en 4 cajas", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, second))
        xs = [-3.6, -1.2, 1.2, 3.6]
        boxes = m.VGroup(*[box(x) for x in xs])
        self.play(m.Create(boxes))
        slots = [(-3.6, -1.45), (-1.2, -1.45), (1.2, -1.45), (3.6, -1.45), (-0.9, -1.45)]
        balls = m.VGroup()
        for i, (x, y) in enumerate(slots):
            ball = m.Dot([0, 2.2, 0], radius=0.22, color=AMBER if i == 4 else BLUE)
            balls.add(ball)
            self.play(m.FadeIn(ball), run_time=0.3)
            if i == 4:
                self.play(balls[1].animate.move_to([-1.5, -1.45, 0]), ball.animate.move_to([x, y, 0]), run_time=0.9)
            else:
                self.play(ball.animate.move_to([x, y, 0]), run_time=0.7)
        self.wait(0.6)
        self.play(boxes[1].animate.set_color(AMBER), balls[1].animate.set_color(AMBER))
        rule = words("Si hay más objetos que cajas, alguna caja recibe al menos dos", size=34, color=AMBER).move_to(m.UP * 1.2)
        self.play(m.FadeIn(rule))
        self.wait(3)
