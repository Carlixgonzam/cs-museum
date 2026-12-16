import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LETTERS = {"x": AMBER, "y": BLUE, "z": GREEN}


def put(term, swap):
    if isinstance(term, tuple):
        return (term[0], *[put(part, swap) for part in term[1:]])
    return swap.get(term, term)


def label(term):
    if isinstance(term, tuple):
        return term[0] + "(" + ", ".join(label(part) for part in term[1:]) + ")"
    return f"${term}$" if term in LETTERS else term


def layout(term, x, y, spread):
    spots = {(): (term[0] if isinstance(term, tuple) else term, x, y)}
    if isinstance(term, tuple):
        parts = term[1:]
        for k, part in enumerate(parts):
            away = (k - (len(parts) - 1) / 2) * spread
            for path, value in layout(part, x + away, y - 1.15, spread * 0.5).items():
                spots[(k, *path)] = value
    return spots


def tree(term, x):
    spots = layout(term, x, 1.1, 1.6)
    group, places = m.VGroup(), {}
    for path, (name, a, b) in spots.items():
        if path:
            _, p, q = spots[path[:-1]]
            group.add(m.Line([p, q - 0.26, 0], [a, b + 0.26, 0], color=MUTED, stroke_width=3))
        variable = name in LETTERS
        group.add(tex(name, size=44, color=LETTERS[name]).move_to([a, b, 0]) if variable else words(name, size=32).move_to([a, b, 0]))
        places[path] = (a, b)
    return group, places


class Room(Piece):
    def construct(self):
        title = words("Volver iguales dos expresiones", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        ask = words("¿a quién conoce Juan?", size=28, color=MUTED).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(ask))

        def ring(spot, color):
            return m.RoundedRectangle(width=1.15, height=0.56, corner_radius=0.25, color=color, stroke_width=5).move_to([*spot, 0])

        def match(one, two, steps, y, bad=None):
            row = m.VGroup(words(label(one), size=28), words("con", size=28, color=MUTED), words(label(two), size=28)).arrange(m.RIGHT, buff=0.2).move_to([3.8, y, 0])
            first, left = tree(one, -5.3)
            second, right = tree(two, -1.8)
            self.play(m.FadeIn(row), m.FadeIn(first), m.FadeIn(second), run_time=0.7)
            self.wait(0.3)
            found = []
            for path, name, value in steps:
                rings = m.VGroup(ring(left[path], AMBER), ring(right[path], AMBER))
                self.play(m.FadeIn(rings), run_time=0.4)
                self.wait(0.3)
                one, two = put(one, {name: value}), put(two, {name: value})
                found.append(f"{name}/" + rf"\text{{{label(value)}}}")
                fresh, left = tree(one, -5.3)
                other, right = tree(two, -1.8)
                self.play(m.FadeOut(first), m.FadeOut(second), m.FadeIn(fresh), m.FadeIn(other), run_time=0.6)
                first, second = fresh, other
                self.remove(rings)
            if bad:
                rings = m.VGroup(ring(left[bad], RED), ring(right[bad], RED))
                answer = words("falla: Juan no es María", size=28, color=RED).move_to([3.8, y - 0.48, 0])
                self.play(m.FadeIn(rings), m.FadeIn(answer), run_time=0.6)
                self.wait(0.8)
                self.play(m.FadeOut(m.VGroup(first, second, rings)), run_time=0.5)
                return
            answer = tex(r"\theta = \{" + ", \; ".join(found) + r"\}", size=34, color=GREEN).move_to([3.8, y - 0.5, 0])
            same = tex("=", size=56, color=GREEN).move_to([-3.55, 1.1, 0])
            self.play(m.FadeIn(answer), m.FadeIn(same), run_time=0.6)
            self.wait(0.6)
            self.play(m.FadeOut(m.VGroup(first, second, same)), run_time=0.5)

        query = ("Conoce", "Juan", "x")
        match(query, ("Conoce", "Juan", "Juana"), [((1,), "x", "Juana")], 1.5)
        match(query, ("Conoce", "y", ("Madre", "y")), [((0,), "y", "Juan"), ((1,), "x", ("Madre", "Juan"))], 0.35)
        match(query, ("Conoce", "x", "María"), [((0,), "x", "Juan")], -0.8, (1,))
        fix = words("era otra $x$: se le cambia el nombre", size=28, color=MUTED).move_to([3.8, -1.75, 0])
        self.play(m.FadeIn(fix), run_time=0.6)
        match(query, ("Conoce", "z", "María"), [((0,), "z", "Juan"), ((1,), "x", "María")], -2.3)
        first, _ = tree(("Conoce", "Juan", "María"), -3.5)
        done = words("Juan conoce a María", size=32, color=GREEN).move_to([-3.5, -1.0, 0])
        self.play(m.FadeIn(first), m.FadeIn(done))
        self.wait(1.3)
        end = words("Se reemplaza solo lo necesario para que coincidan", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
