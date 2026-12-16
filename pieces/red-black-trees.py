import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

KEYS = [20, 30, 40, 50, 60, 70, 80, 90]


class Node:
    def __init__(self, key):
        self.key, self.red, self.left, self.right = key, True, None, None


def spot(key, depth):
    return [-6.3 + 0.8 * KEYS.index(key), 1.75 - 1.05 * depth, 0]


def history():
    root, steps = None, []

    def snap(kind):
        shape = {}

        def walk(node, parent, depth):
            if node:
                shape[node.key] = (depth, node.red, parent)
                walk(node.left, node.key, depth + 1)
                walk(node.right, node.key, depth + 1)

        walk(root, None, 0)
        steps.append((kind, shape))

    for key in KEYS:
        path, node = [], root
        while node:
            path.append(node)
            node = node.left if key < node.key else node.right
        fresh = Node(key)
        if path:
            if key < path[-1].key:
                path[-1].left = fresh
            else:
                path[-1].right = fresh
        else:
            root = fresh
            fresh.red = False
        snap("new")
        for k in range(len(path) - 1, -1, -1):
            node = path[k]

            def hang(top):
                nonlocal root
                if k == 0:
                    root = top
                elif path[k - 1].left is node:
                    path[k - 1].left = top
                else:
                    path[k - 1].right = top

            if node.right and node.right.red and not (node.left and node.left.red):
                top = node.right
                node.right, top.left, top.red, node.red = top.left, node, node.red, True
                hang(top)
                snap("turn")
            elif node.left and node.right and node.left.red and node.right.red:
                node.left.red = node.right.red = False
                node.red = node is not root
                snap("lift")
    return steps


class Room(Piece):
    def construct(self):
        title = words("Ocho llaves en orden, sin que salga una lista", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rules = {
            "new": words("la llave nueva entra en rojo", size=28).move_to([3.8, 2.1, 0]),
            "turn": words("rojo solo a la derecha: se rota", size=28).move_to([3.8, 1.5, 0]),
            "lift": words("dos hijos rojos: el rojo sube", size=28).move_to([3.8, 0.9, 0]),
        }
        self.play(m.FadeIn(title), *[m.FadeIn(rule) for rule in rules.values()])
        self.wait(0.4)
        balls, lines = {}, {}
        frame = m.Rectangle(width=5.6, height=0.52, color=AMBER, stroke_width=3).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(frame), run_time=0.3)

        def paint(red):
            return RED if red else INK

        def line(key, shape):
            depth, red, parent = shape[key]
            return m.Line(spot(parent, depth - 1), spot(key, depth), color=RED if red else MUTED, stroke_width=7 if red else 3)

        for number, (kind, shape) in enumerate(history()):
            pace = 0.7 if number < 8 else 0.5
            moves = [frame.animate.move_to(rules[kind].get_center())]
            for key, (depth, red, parent) in shape.items():
                if key not in balls:
                    balls[key] = m.VGroup(m.Circle(radius=0.36, color=paint(red), fill_color="#000000", fill_opacity=1, stroke_width=5), tex(str(key), size=34)).move_to(spot(key, depth)).set_z_index(3)
                    moves.append(m.FadeIn(balls[key]))
                else:
                    moves += [balls[key].animate.move_to(spot(key, depth)), balls[key][0].animate.set_stroke(paint(red))]
                if parent is None:
                    if key in lines:
                        moves.append(m.FadeOut(lines.pop(key)))
                elif key in lines:
                    moves.append(m.Transform(lines[key], line(key, shape)))
                else:
                    lines[key] = line(key, shape)
                    moves.append(m.FadeIn(lines[key]))
            self.play(*moves, run_time=pace)
            self.wait(0.2 if kind == "new" else 0.35)
        self.play(m.FadeOut(frame), run_time=0.3)
        same = m.VGroup(
            words("rotar no cambia el orden", size=28, color=AMBER).move_to([3.8, 0.05, 0]),
            words("de izquierda a derecha", size=28, color=AMBER).move_to([3.8, -0.4, 0]),
        )
        self.play(m.FadeIn(same))
        self.wait(0.6)
        laws = m.VGroup(
            words("nunca hay dos rojos seguidos, y cada", size=28).move_to([3.8, -1.2, 0]),
            words("camino baja por los mismos negros:", size=28).move_to([3.8, -1.65, 0]),
            tex(r"\text{altura} \le 2\log_2(n+1)", size=40, color=GREEN).move_to([3.8, -2.3, 0]),
        )
        self.play(m.FadeIn(laws))
        compare = words("8 llaves en orden: altura 3, y no 7", size=28, color=GREEN).move_to([-3.5, -2.3, 0])
        self.play(m.FadeIn(compare))
        self.wait(1.6)
        end = words("Un color por nodo basta para que el árbol no se caiga de lado", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
