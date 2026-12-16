import math
import random
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
SIDE, CENTER = 1.2, (-3.7, 0.15)


def winner(board):
    return next((board[a] for a, b, c in LINES if board[a] != " " and board[a] == board[b] == board[c]), None)


def ended(board):
    return winner(board) or " " not in board


def put(board, place, player):
    return board[:place] + player + board[place + 1:]


class Node:
    def __init__(self, board, player, parent=None):
        self.board, self.player, self.parent = board, player, parent
        self.children, self.visits, self.wins = {}, 0, 0.0
        self.untried = [] if ended(board) else [k for k in range(9) if board[k] == " "]


def rollout(root):
    node = root
    while not node.untried and node.children:
        node = max(node.children.values(), key=lambda child: child.wins / child.visits + math.sqrt(2) * math.sqrt(math.log(node.visits) / child.visits))
    if node.untried:
        place = node.untried.pop(random.randrange(len(node.untried)))
        node.children[place] = Node(put(node.board, place, node.player), "O" if node.player == "X" else "X", node)
        node = node.children[place]
    board, player = node.board, node.player
    while not ended(board):
        board = put(board, random.choice([k for k in range(9) if board[k] == " "]), player)
        player = "O" if player == "X" else "X"
    won = winner(board)
    while node:
        node.visits += 1
        node.wins += 0.5 if won is None else won != node.player
        node = node.parent


def spot(place):
    return [CENTER[0] + SIDE * (place % 3 - 1), CENTER[1] - SIDE * (place // 3 - 1), 0]


def mark(player, place, color, width=8):
    x, y, _ = spot(place)
    if player == "O":
        return m.Circle(radius=0.36, color=color, stroke_width=width).move_to([x, y, 0])
    return m.VGroup(*[m.Line([x - 0.32, y - 0.32 * turn, 0], [x + 0.32, y + 0.32 * turn, 0], color=color, stroke_width=width) for turn in (-1, 1)])


class Room(Piece):
    def construct(self):
        title = words("Jugar al azar para saber dónde jugar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        reach = 1.5 * SIDE
        grid = m.VGroup(*[m.Line([CENTER[0] + dx * SIDE, CENTER[1] - reach, 0], [CENTER[0] + dx * SIDE, CENTER[1] + reach, 0], color=MUTED, stroke_width=4) for dx in (-0.5, 0.5)],
                        *[m.Line([CENTER[0] - reach, CENTER[1] + dy * SIDE, 0], [CENTER[0] + reach, CENTER[1] + dy * SIDE, 0], color=MUTED, stroke_width=4) for dy in (-0.5, 0.5)]).set_z_index(3)
        ask = words("X empezó en la esquina, ¿dónde responde O?", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(grid), m.FadeIn(mark("X", 0, BLUE)), m.FadeIn(ask))
        self.wait(0.5)
        idea = words("se juegan partidas al azar hasta el final", size=28, color=AMBER).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(idea), run_time=0.5)
        dice = random.Random(4)
        for _ in range(3):
            board, player, shapes = "X" + " " * 8, "O", []
            while not ended(board):
                place = dice.choice([k for k in range(9) if board[k] == " "])
                board = put(board, place, player)
                shapes.append(mark(player, place, ORANGE if player == "O" else BLUE, 5))
                self.play(m.FadeIn(shapes[-1]), run_time=0.13)
                player = "O" if player == "X" else "X"
            won = winner(board)
            result = words({"X": "gana X", "O": "gana O", None: "empate"}[won], size=32, color={"X": BLUE, "O": ORANGE, None: MUTED}[won]).move_to([CENTER[0], -2.2, 0])
            self.play(m.FadeIn(result), run_time=0.25)
            self.wait(0.35)
            self.play(*[m.FadeOut(shape) for shape in (*shapes, result)], run_time=0.25)
        rule = words("la siguiente va a la casilla con mayor", size=28).move_to([3.8, 0.85, 0])
        formula = tex(r"\frac{U(n)}{N(n)}", "+", r"C \sqrt{\frac{\ln N(\text{padre})}{N(n)}}", size=44).move_to([3.8, -0.1, 0])
        formula[0].set_color(GREEN)
        formula[2].set_color(RED)
        self.play(m.FadeIn(rule), m.FadeIn(formula))
        hints = m.VGroup(words("qué tan bien le va", size=28, color=GREEN).move_to([3.8, -1.0, 0]), words("qué tan poco se ha probado", size=28, color=RED).move_to([3.8, -1.45, 0]))
        self.play(m.FadeIn(hints))
        self.wait(0.6)
        random.seed(0)
        root, shown, done = Node("X" + " " * 8, "O"), m.VGroup(), 0
        for goal in (80, 400, 1000, 2000, 3500, 5000):
            while done < goal:
                rollout(root)
                done += 1
            fresh = m.VGroup()
            most = max(child.visits for child in root.children.values())
            for place, child in root.children.items():
                x, y, _ = spot(place)
                best = child.visits == most
                fresh.add(m.Square(side_length=SIDE, color=GREEN if best else ORANGE, fill_color=GREEN if best else ORANGE, fill_opacity=0.12 + 0.5 * child.visits / most, stroke_width=0).move_to([x, y, 0]))
                fresh.add(tex(f"{child.visits:,}".replace(",", r"\,"), size=38).move_to([x, y + 0.14, 0]), tex(rf"{100 * child.wins / child.visits:.0f}\%", size=26, color=MUTED if not best else INK).move_to([x, y - 0.3, 0]))
            fresh.add(words(f"partidas: ${goal:,}$".replace(",", r"\,"), size=32, color=AMBER).move_to([CENTER[0], -2.2, 0]))
            self.remove(shown)
            self.add(fresh)
            shown = fresh
            self.wait(1.2)
        share = root.children[4].visits / root.visits
        found = m.VGroup(words(f"{100 * share:.0f}\\% de las partidas fueron al centro,", size=28, color=GREEN).move_to([3.8, -2.15, 0]), words("la única respuesta que no pierde", size=28, color=GREEN).move_to([3.8, -2.6, 0]))
        self.play(m.FadeIn(found))
        self.wait(1.5)
        end = words("Las partidas al azar terminan señalando la buena jugada", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
