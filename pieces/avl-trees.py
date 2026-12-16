import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

KEYS = [20, 30, 40, 60, 50, 70]
RANKS = {key: k for k, key in enumerate(sorted(KEYS))}


def spot(key, depth):
    return [-6.1 + 1.02 * RANKS[key], 1.75 - 1.1 * depth, 0]


def tall(tree):
    return 1 + max(tall(tree[1]), tall(tree[2])) if tree else 0


def lean(tree):
    return tall(tree[2]) - tall(tree[1])


def insert(tree, key):
    if not tree:
        return (key, None, None)
    top, left, right = tree
    return (top, insert(left, key), right) if key < top else (top, left, insert(right, key))


def turn_left(tree):
    top, left, (up, middle, right) = tree
    return (up, (top, left, middle), right)


def turn_right(tree):
    top, (up, left, middle), right = tree
    return (up, left, (top, middle, right))


def lowest(tree):
    if not tree:
        return None
    found = lowest(tree[1]) or lowest(tree[2])
    return found or (tree[0] if abs(lean(tree)) > 1 else None)


def change(tree, key, turn):
    if tree[0] == key:
        return turn(tree)
    top, left, right = tree
    return (top, change(left, key, turn), right) if key < top else (top, left, change(right, key, turn))


def find(tree, key):
    return tree if tree[0] == key else find(tree[1] if key < tree[0] else tree[2], key)


def history():
    tree, steps = None, []
    for key in KEYS:
        tree = insert(tree, key)
        steps.append(("new", tree))
        bad = lowest(tree)
        if bad:
            part = find(tree, bad)
            assert lean(part) == 2
            if lean(part[2]) < 0:
                tree = change(tree, part[2][0], turn_right)
                steps.append(("double", tree))
                tree = change(tree, bad, turn_left)
                steps.append(("double", tree))
            else:
                tree = change(tree, bad, turn_left)
                steps.append(("single", tree))
    assert lowest(tree) is None
    return steps


def shape(tree, parent=None, depth=0):
    if not tree:
        return {}
    return {tree[0]: (depth, parent, lean(tree)), **shape(tree[1], tree[0], depth + 1), **shape(tree[2], tree[0], depth + 1)}


def fewest(levels):
    a, b = 1, 2
    for _ in range(levels - 1):
        a, b = b, 1 + a + b
    return a


class Room(Piece):
    def construct(self):
        title = words("Un árbol que vigila sus alturas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        number = m.VGroup(
            words("junto a cada nodo: la altura del lado", size=28).move_to([3.8, 2.1, 0]),
            words("derecho menos la del izquierdo", size=28).move_to([3.8, 1.65, 0]),
            words("se acepta $-1$, $0$ o $1$", size=28, color=GREEN).move_to([3.8, 1.2, 0]),
        )
        self.play(m.FadeIn(title), m.FadeIn(number))
        self.wait(0.5)
        notes = {
            "single": m.VGroup(words("pesan del mismo lado: una rotación", size=28, color=AMBER).move_to([3.8, 0.4, 0])),
            "double": m.VGroup(words("hacen un codo: primero se endereza,", size=28, color=AMBER).move_to([3.8, -0.15, 0]), words("y después se rota", size=28, color=AMBER).move_to([3.8, -0.6, 0])),
        }
        balls, lines, tags, told = {}, {}, {}, set()
        for kind, tree in history():
            now = shape(tree)
            moves = []
            if kind in notes and kind not in told:
                told.add(kind)
                moves.append(m.FadeIn(notes[kind]))
            for key, (depth, parent, tilt) in now.items():
                if key not in balls:
                    balls[key] = m.VGroup(m.Circle(radius=0.37, color=INK, fill_color="#000000", fill_opacity=1, stroke_width=4), tex(str(key), size=34)).move_to(spot(key, depth)).set_z_index(3)
                    moves.append(m.FadeIn(balls[key]))
                else:
                    moves.append(balls[key].animate.move_to(spot(key, depth)))
                if parent is None:
                    if key in lines:
                        moves.append(m.FadeOut(lines.pop(key)))
                else:
                    line = m.Line(spot(parent, depth - 1), spot(key, depth), color=MUTED, stroke_width=3)
                    if key in lines:
                        moves.append(m.Transform(lines[key], line))
                    else:
                        lines[key] = line
                        moves.append(m.FadeIn(line))
            self.play(*[m.FadeOut(tag) for tag in tags.values()], *moves, run_time=0.8 if kind != "new" else 0.55)
            tags = {}
            flags = []
            for key, (depth, parent, tilt) in now.items():
                x, y, _ = spot(key, depth)
                color = RED if abs(tilt) > 1 else GREEN
                tags[key] = tex(f"{tilt:+d}" if tilt else "0", size=28, color=color).move_to([x + (-0.5 if parent and key < parent else 0.52), y + 0.36, 0]).set_z_index(5)
                flags.append(balls[key][0].animate.set_stroke(RED if abs(tilt) > 1 else INK))
            self.play(*[m.FadeIn(tag) for tag in tags.values()], *flags, run_time=0.35)
            self.wait(0.6 if any(abs(tilt) > 1 for _, _, tilt in now.values()) else 0.3)
        self.wait(0.3)
        least = m.VGroup(
            words("el más flaco de $h$ niveles tiene", size=28, color=MUTED).move_to([3.8, -1.35, 0]),
            tex(r"N_h = 1 + N_{h-1} + N_{h-2}", size=40).move_to([3.8, -1.85, 0]),
            words("un millón de llaves: a lo sumo 28 niveles", size=28, color=GREEN).move_to([3.8, -2.45, 0]),
        )
        assert fewest(28) <= 10 ** 6 < fewest(29)
        for part in least:
            self.play(m.FadeIn(part), run_time=0.5)
            self.wait(0.4)
        self.wait(1.3)
        end = words("Si ningún nodo se inclina más de 1, el árbol queda bajo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
