import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, WIDE, HIGH, STEP = -6.2, 5.2, 1.9, 0.36
GOAL = math.log(2)


def total(n):
    return sum((-1) ** (k + 1) / k for k in range(1, n + 1))


def at(value, row):
    return [LEFT + WIDE * value, HIGH - STEP * row, 0]


class Room(Piece):
    def construct(self):
        title = words("Un paso adelante y uno más corto hacia atrás", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        ruler = m.VGroup(m.Line(at(0, 13), at(1, 13), color=MUTED, stroke_width=2))
        for value, name in ((0, "0"), (0.5, r"\tfrac{1}{2}"), (1, "1")):
            x = at(value, 13)
            ruler.add(m.Line([x[0], x[1] - 0.08, 0], [x[0], x[1] + 0.08, 0], color=MUTED, stroke_width=2), tex(name, size=30, color=MUTED).move_to([x[0], x[1] - 0.38, 0]))
        rule = tex("1", r"- \frac{1}{2}", r"+ \frac{1}{3}", r"- \frac{1}{4}", r"+ \frac{1}{5}", r"- \cdots", size=46).move_to([3.8, 1.9, 0])
        for k in range(5):
            rule[k].set_color(RED if k % 2 else BLUE)
        self.play(m.FadeIn(title), m.FadeIn(ruler), m.FadeIn(rule))
        count = m.ValueTracker(1)
        number = m.always_redraw(lambda: m.DecimalNumber(total(round(count.get_value())), num_decimal_places=4, font_size=56, color=INK).move_to([3.8, 0.35, 0]))
        tally = m.always_redraw(lambda: words("suma de 1 término" if round(count.get_value()) == 1 else f"suma de {round(count.get_value())} términos", size=30, color=MUTED)
                                .move_to([3.8, 0.95, 0]))
        before = 0
        for n in range(1, 13):
            now = total(n)
            color = BLUE if n % 2 else RED
            hop = m.Arrow(at(before, n), at(now, n), buff=0, color=color, stroke_width=6, tip_length=min(0.2, WIDE / n * 0.5), max_tip_length_to_length_ratio=0.5).set_z_index(3)
            drop = m.Line(at(now, n), at(now, n + 1), color=DIM, stroke_width=2)
            pace = 0.8 if n < 4 else 0.45
            extra = [m.FadeIn(number), m.FadeIn(tally)] if n == 1 else []
            self.play(m.GrowArrow(hop), count.animate.set_value(n), *extra, run_time=pace)
            if n < 12:
                self.play(m.FadeIn(drop), run_time=0.12)
            before = now
        goal = m.DashedLine(at(GOAL, 0), at(GOAL, 13), color=GREEN, stroke_width=3).set_z_index(5)
        name = tex(r"\ln 2", size=36, color=GREEN).move_to([at(GOAL, 13)[0], at(0, 13)[1] - 0.38, 0])
        sum_up = tex(r"\sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{n} = \ln 2 \approx 0.6931", size=42, color=GREEN).move_to([3.8, -0.7, 0])
        self.play(m.Create(goal), m.FadeIn(name), m.FadeIn(sum_up))
        why = words("cada paso es más corto, y tienden a cero", size=28, color=MUTED).move_to([3.8, -1.55, 0])
        self.play(m.FadeIn(why))
        self.wait(0.8)
        error = tex(r"\lvert s - s_n \rvert \le \frac{1}{n + 1}", size=46, color=AMBER).move_to([3.8, -2.35, 0])
        near = tex(rf"n = 12: \quad {abs(GOAL - total(12)):.4f} \le {1 / 13:.4f}", size=36, color=MUTED).move_to([3.8, -3.15, 0])
        self.play(m.FadeIn(error))
        self.play(m.FadeIn(near))
        self.wait(1)
        end = words("El error nunca es mayor que el siguiente paso", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
