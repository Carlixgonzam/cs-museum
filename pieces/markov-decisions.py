import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

FADE = 0.9
FAST = [("cold", "hot", 2), ("hot", "burnt", -10)]
MIXED = [("cold", "cold", 2), ("cold", "hot", 2), ("hot", "hot", 1), ("hot", "cold", 1), ("cold", "cold", 2), ("cold", "hot", 2)]


def average(cold, hot):
    values = {"cold": 0.0, "hot": 0.0}
    for _ in range(2000):
        near = (values["cold"] + values["hot"]) / 2
        moves = {("cold", "slow"): 1 + FADE * values["cold"], ("cold", "fast"): 2 + FADE * near, ("hot", "slow"): 1 + FADE * near, ("hot", "fast"): -10}
        values = {"cold": moves[("cold", cold)], "hot": moves[("hot", hot)]}
    return values["cold"]


class Room(Piece):
    def construct(self):
        title = words("Un carro que quiere ir rápido sin fundirse", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        net = Machine({"cold": (-5.3, 0.55), "hot": (-1.75, 0.55), "burnt": (-1.75, -2.05)}, radius=0.45)
        rings = m.VGroup(*[m.Circle(radius=0.45, color=RED if name == "burnt" else INK, stroke_width=4).move_to(net.at(name)) for name in net.spots])
        names = m.VGroup(words("frío", size=28).move_to([-6.2, 0.55, 0]), words("caliente", size=28).move_to([-0.55, 0.55, 0]), words("fundido", size=28, color=RED).move_to([-2.9, -2.05, 0]))
        half = r"\tfrac{1}{2}, \,"
        roads = {
            ("cold", "cold", "slow"): net.loop("cold", "1, \\, +1", angle=270, color=BLUE, size=30, gap=0.25),
            ("cold", "cold", "fast"): net.loop("cold", half + "+2", angle=90, color=RED, size=30, gap=0.3),
            ("cold", "hot", "fast"): net.edge("cold", "hot", half + "+2", bend=0.28, color=RED, size=30, gap=0.38),
            ("hot", "cold", "slow"): net.edge("hot", "cold", half + "+1", bend=0.28, color=BLUE, size=30, gap=0.38),
            ("hot", "hot", "slow"): net.loop("hot", half + "+1", angle=90, color=BLUE, size=30, gap=0.3),
            ("hot", "burnt", "fast"): net.edge("hot", "burnt", "", color=RED),
        }
        last = tex("1, \\, -10", size=30, color=RED).move_to([-1.05, -0.75, 0])
        self.play(m.FadeIn(title), m.FadeIn(rings), m.FadeIn(names))
        key = m.VGroup(words("lento", size=28, color=BLUE).move_to([2.9, 2.1, 0]), words("rápido", size=28, color=RED).move_to([4.7, 2.1, 0]))
        tell = words("en cada flecha: probabilidad y recompensa", size=28, color=MUTED).move_to([3.8, 1.6, 0])
        self.play(m.FadeIn(key), m.FadeIn(tell), m.LaggedStart(*[m.FadeIn(road) for road in roads.values()], m.FadeIn(last), lag_ratio=0.2), run_time=1.8)
        now = words("solo importa dónde está, no cómo llegó", size=28).move_to([3.8, 1.1, 0])
        self.play(m.FadeIn(now))
        self.wait(1)

        def run(steps, pace, text, color, y, width):
            self.play(m.FadeIn(words(text, size=28, color=color).move_to([3.8, y, 0])), run_time=0.6)
            car = m.Dot(net.at("cold"), radius=0.2, color=AMBER).set_z_index(6)
            total, shown = 0.0, words("suma: $0$", size=30, color=AMBER).move_to([3.8, y - 0.5, 0])
            self.play(m.FadeIn(car), m.FadeIn(shown), run_time=0.4)
            for k, (start, finish, gain) in enumerate(steps):
                style = "fast" if gain in (2, -10) else "slow"
                points = roads[(start, finish, style)][0][0].get_all_points()
                track = m.VMobject().set_points_as_corners([net.at(start), *points[::4], net.at(finish)])
                self.play(m.MoveAlongPath(car, track), run_time=pace)
                total += FADE ** k * gain
                fresh = words(f"suma: ${total:.2f}$", size=30, color=AMBER).move_to([3.8, y - 0.5, 0])
                self.remove(shown)
                self.add(fresh)
                shown = fresh
                self.wait(0.25)
            self.wait(0.6)
            self.play(m.FadeOut(car), run_time=0.3)

        decay = words("lo que llega un paso después vale $0.9$", size=28, color=MUTED).move_to([3.8, 0.6, 0])
        self.play(m.FadeIn(decay), run_time=0.6)
        run(FAST, 0.9, "rápido siempre", RED, 0.0, 3)
        run(MIXED, 0.7, "en frío rápido, en caliente lento", GREEN, -1.0, 3)
        table = m.VGroup(words("en promedio, saliendo de frío:", size=28, color=MUTED).move_to([3.8, -2.05, 0]))
        for k, (text, cold, hot, color) in enumerate((("rápido", "fast", "fast", RED), ("lento", "slow", "slow", BLUE), ("mezcla", "fast", "slow", GREEN))):
            x = 2.0 + 1.8 * k
            table.add(words(text, size=28, color=color).move_to([x, -2.5, 0]), tex(f"{average(cold, hot):.1f}", size=36, color=color).move_to([x, -2.95, 0]))
        self.play(m.FadeIn(table))
        self.wait(1.6)
        end = words("Una política dice qué hacer en cada estado", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
