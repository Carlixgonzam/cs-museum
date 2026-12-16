import manimgx as m
from style import Piece, tex, words, blend, MUTED, BLUE, TEAL, GREEN, AMBER, ORANGE, RED, INK

LEFT, WIDE, TALL, COUNT = -6.2, 0.98, 1.75, 8
UPPER, LOWER = 0.2, -2.75
STEP = 2 / COUNT


def at(x, y, ground):
    return [LEFT + WIDE * x, ground + TALL * y, 0]


def box(low, high, height, ground, color):
    return m.Polygon(at(low, 0, ground), at(high, 0, ground), at(high, height, ground), at(low, height, ground), color=color, fill_color=color, fill_opacity=0.55, stroke_width=2)


def curve(rule, low, high, ground):
    return m.VMobject(color=INK, stroke_width=5).set_points_as_corners([at(low + (high - low) * k / 100, rule(low + (high - low) * k / 100), ground) for k in range(101)]).set_z_index(4)


class Room(Piece):
    def construct(self):
        title = words("Cambiar de variable sin cambiar el área", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        frames = m.VGroup()
        for ground, name, last in ((UPPER, "x", 2), (LOWER, "u", 5)):
            frames.add(m.Line(at(-0.1, 0, ground), at(5.25, 0, ground), color=MUTED, stroke_width=2), m.Line(at(0, 0, ground), at(0, 1.12, ground), color=MUTED, stroke_width=2), tex(name, size=36, color=MUTED).move_to([at(5.25, 0, ground)[0] + 0.22, ground, 0]))
            for value in range(1, last + 1):
                frames.add(tex(str(value), size=24, color=MUTED).move_to([at(value, 0, ground)[0], ground - 0.24, 0]))
        first = tex(r"\int_0^2 \frac{2x}{1 + x^2}\, dx", size=46).move_to([3.8, 1.85, 0])
        top = curve(lambda x: 2 * x / (1 + x * x), 0, 2, UPPER)
        self.play(m.FadeIn(title), m.FadeIn(frames), m.FadeIn(first), m.Create(top), run_time=1.3)
        shades = [blend([BLUE, TEAL, GREEN, AMBER, ORANGE], k / (COUNT - 1)) for k in range(COUNT)]
        middles = [(k + 0.5) * STEP for k in range(COUNT)]
        above = [box(k * STEP, (k + 1) * STEP, 2 * x / (1 + x * x), UPPER, shades[k]) for k, x in enumerate(middles)]
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in above], lag_ratio=0.1), run_time=1)
        change = tex("u = 1 + x^2, \\quad du = 2x \\, dx", size=42, color=AMBER).move_to([3.8, 0.75, 0])
        self.play(m.FadeIn(change))
        self.wait(0.6)
        below = [box(1 + (k * STEP) ** 2, 1 + ((k + 1) * STEP) ** 2, 1 / (1 + x * x), LOWER, shades[k]) for k, x in enumerate(middles)]
        wide = words("el ancho por $2x$, la altura entre $2x$", size=28, color=MUTED).move_to([3.8, 0.1, 0])
        self.play(m.FadeIn(wide), run_time=0.5)

        def table(k):
            x = middles[k]
            width, height = STEP, 2 * x / (1 + x * x)
            wider, lower = 2 * x * STEP, 1 / (1 + x * x)
            return m.VGroup(tex(f"{width:.3f} \\times {height:.3f} = {width * height:.4f}", size=38, color=shades[k]).move_to([3.8, -0.65, 0]), tex(f"{wider:.3f} \\times {lower:.3f} = {wider * lower:.4f}", size=38, color=shades[k]).move_to([3.8, -1.2, 0]))

        shown = None
        for k in range(COUNT - 1, -1, -1):
            copy = above[k].copy().set_z_index(3)
            fresh = table(k)
            if shown:
                self.remove(shown)
            self.add(fresh)
            self.play(m.Transform(copy, below[k]), run_time=1.3 if k > 4 else 0.6)
            if k > 4:
                self.wait(0.3)
            shown = fresh
        bottom = curve(lambda u: 1 / u, 1, 5, LOWER)
        self.play(m.Create(bottom), run_time=0.8)
        answer = tex(r"\int_1^5 \frac{du}{u} = \ln 5 \approx 1.609", size=46, color=GREEN).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(answer))
        limits = words("los límites también cambian: de 0 y 2 a 1 y 5", size=28, color=MUTED).move_to([3.8, -3.05, 0])
        self.play(m.FadeIn(limits))
        self.wait(1)
        end = words("Cada barra cambia de forma y conserva su área", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
