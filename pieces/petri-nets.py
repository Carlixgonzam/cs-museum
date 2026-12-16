import manimgx as m
from style import Piece, bow, flight, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

PLACES = {"wait1": (-6.3, -0.4), "use1": (-4.8, -0.4), "key": (-3.5, -0.4), "use2": (-2.2, -0.4), "wait2": (-0.7, -0.4)}
BARS = {"in1": (-4.8, 1.3), "out1": (-4.8, -2.1), "in2": (-2.2, 1.3), "out2": (-2.2, -2.1)}
ARCS = [("wait1", "in1", 0.0), ("in1", "use1", 0.0), ("use1", "out1", 0.0), ("out1", "wait1", 0.0), ("key", "in1", 0.0), ("out1", "key", 0.0),
        ("wait2", "in2", 0.0), ("in2", "use2", 0.0), ("use2", "out2", 0.0), ("out2", "wait2", 0.0), ("key", "in2", 0.0), ("out2", "key", 0.0)]
RADIUS = 0.42


def spot(name):
    return [*(PLACES.get(name) or BARS[name]), 0]


class Room(Piece):
    def construct(self):
        title = words("Dos procesos y una sola llave", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rings = {name: m.Circle(radius=RADIUS, color=AMBER if name == "key" else INK, stroke_width=4).move_to(spot(name)) for name in PLACES}
        bars = {name: m.Rectangle(width=0.95, height=0.16, color=INK, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(spot(name)) for name in BARS}
        arcs = m.VGroup(*[flight(bow(spot(a), spot(b), bend, RADIUS + 0.05 if a in PLACES else 0.18, RADIUS + 0.05 if b in PLACES else 0.18), MUTED, 3, 0.17) for a, b, bend in ARCS])
        names = m.VGroup(words("entra", size=26, color=MUTED).move_to([-4.8, 1.65, 0]), words("entra", size=26, color=MUTED).move_to([-2.2, 1.65, 0]), words("sale", size=26, color=MUTED).move_to([-4.8, -2.45, 0]), words("sale", size=26, color=MUTED).move_to([-2.2, -2.45, 0]),
                         words("espera", size=26, color=BLUE).move_to([-6.3, -1.1, 0]), words("espera", size=26, color=ORANGE).move_to([-0.7, -1.1, 0]), words("llave", size=26, color=AMBER).move_to([-3.5, 0.3, 0]),
                         words("usa", size=24, color=BLUE).move_to([-5.55, -0.4, 0]), words("usa", size=24, color=ORANGE).move_to([-1.45, -0.4, 0]))
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*rings.values(), *bars.values())], m.FadeIn(names))
        self.play(m.LaggedStart(*[m.FadeIn(arc) for arc in arcs], lag_ratio=0.08), run_time=1.2)
        tokens = {name: m.Dot(spot(name), radius=0.15, color=color).set_z_index(5) for name, color in (("wait1", BLUE), ("key", AMBER), ("wait2", ORANGE))}
        self.play(*[m.FadeIn(token) for token in tokens.values()])
        law = words("una transición dispara si hay ficha", size=30).move_to([3.8, 2.0, 0])
        more = words("en todos los lugares que le llegan", size=30).move_to([3.8, 1.55, 0])
        self.play(m.FadeIn(law), m.FadeIn(more))
        ready = [m.Rectangle(width=1.15, height=0.36, color=GREEN, stroke_width=4).move_to(spot(name)) for name in ("in1", "in2")]
        both = words("las dos entradas están listas: va cualquiera", size=28, color=GREEN).move_to([3.8, 0.75, 0])
        self.play(*[m.FadeIn(box) for box in ready], m.FadeIn(both))
        self.wait(1)
        marks = {"use1": 0, "key": 1, "use2": 0}

        def ledger():
            return m.VGroup(tex(f"{marks['use1']} + {marks['key']} + {marks['use2']} = 1", size=48, color=AMBER).move_to([3.8, -1.85, 0]))

        def enter(side):
            color = BLUE if side == 1 else ORANGE
            one, key = tokens[f"wait{side}"], tokens["key"]
            self.play(one.animate.move_to(spot(f"in{side}")), key.animate.move_to(spot(f"in{side}")), run_time=0.8)
            fresh = m.Dot(spot(f"in{side}"), radius=0.15, color=color).set_z_index(6)
            self.remove(one, key)
            self.add(fresh)
            self.play(fresh.animate.move_to(spot(f"use{side}")), run_time=0.6)
            tokens[f"use{side}"] = fresh
            marks["key"], marks[f"use{side}"] = 0, 1

        def leave(side):
            color = BLUE if side == 1 else ORANGE
            self.play(tokens[f"use{side}"].animate.move_to(spot(f"out{side}")), run_time=0.6)
            one, key = m.Dot(spot(f"out{side}"), radius=0.15, color=color).set_z_index(6), m.Dot(spot(f"out{side}"), radius=0.15, color=AMBER).set_z_index(5)
            self.remove(tokens[f"use{side}"])
            self.add(key, one)
            self.play(one.animate.move_to(spot(f"wait{side}")), key.animate.move_to(spot("key")), run_time=0.8)
            tokens[f"wait{side}"], tokens["key"] = one, key
            marks["key"], marks[f"use{side}"] = 1, 0

        self.play(*[m.FadeOut(box) for box in ready], run_time=0.3)
        enter(1)
        stop = m.Rectangle(width=1.15, height=0.36, color=RED, stroke_width=4).move_to(spot("in2"))
        blocked = words("sin llave, el otro no puede entrar", size=28, color=RED).move_to([3.8, 0.1, 0])
        self.play(m.FadeIn(stop), m.FadeIn(blocked))
        sums = words("usa el primero + llave + usa el segundo", size=28, color=MUTED).move_to([3.8, -1.2, 0])
        total = ledger()
        self.play(m.FadeIn(sums), m.FadeIn(total))
        self.wait(1)

        def refresh():
            nonlocal total
            fresh = ledger()
            self.remove(total)
            self.add(fresh)
            total = fresh

        self.play(m.FadeOut(stop), run_time=0.3)
        leave(1)
        refresh()
        self.wait(0.4)
        enter(2)
        refresh()
        self.wait(0.6)
        leave(2)
        refresh()
        never = words("esa suma no cambia con ningún disparo", size=28, color=AMBER).move_to([3.8, -2.55, 0])
        self.play(m.FadeIn(never))
        self.wait(1.2)
        end = words("Como la suma siempre es 1, nunca están los dos adentro", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
