"""
Quadratic Equations - Video 02: the graph of a quadratic.

Each Scene class is one section of the video, in this order:

    ParabolaParts   Subtopic 1.1  What is a parabola? (roots, y-intercept, axis, vertex)
    EffectOfA       Subtopic 2.1 (i)   a decides which way the parabola opens
    EffectOfB       Subtopic 2.1 (ii)  b, with a, decides whether the vertex is left or right
    EffectOfC       Subtopic 2.1 (iii) c decides where the graph meets the y-axis
    VertexHeight    Subtopic 2.1 (iv)  -D/4a decides whether the vertex is above or below the x-axis
    DCases          Subtopic 2.1 (v)   D decides how many times the graph meets the x-axis

Render one scene:
    manim -pql videos/quadratic-equations-02/quadratic_equations_02.py ParabolaParts
"""

import numpy as np
from manim import *

# ----------------------------------------------------------------------------
# Settings: change these to restyle the whole video
# ----------------------------------------------------------------------------
CURVE = BLUE_C          # the parabola
HIGHLIGHT = YELLOW      # points and results we want the eye on
MUTED = GREY_B          # axes of symmetry, side notes

TITLE_SIZE = 40
BODY_SIZE = 34
LABEL_SIZE = 28

PAUSE = 1.0             # short pause between steps
READ = 2.5              # time to read a line of text

# Labels for the sign of a quantity: SIGN_TEXT["a"][1] is "a > 0", SIGN_TEXT["aD"][0] is "aD = 0"
SIGN_TEXT = {name: {1: f"{name} > 0", 0: f"{name} = 0", -1: f"{name} < 0"} for name in ("a", "D", "aD")}


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def title(text):
    head = Tex(text, font_size=TITLE_SIZE).to_edge(UP, buff=0.4)
    if head.width > config.frame_width - 1:
        head.scale_to_fit_width(config.frame_width - 1)
    return head


def bullets(*lines, size=BODY_SIZE, buff=0.3):
    return VGroup(*[Tex(line, font_size=size) for line in lines]).arrange(
        DOWN, aligned_edge=LEFT, buff=buff
    )


def visible_x_range(f, x_range, y_range, samples=2000):
    """The part of x_range where f stays inside y_range, so curves don't run off the axes."""
    xs = np.linspace(x_range[0], x_range[1], samples)
    inside = [x for x in xs if y_range[0] <= f(x) <= y_range[1]]
    return [inside[0], inside[-1]]


def make_axes(x_range, y_range, width, height, **kwargs):
    ax = Axes(
        x_range=[x_range[0], x_range[1], 1],
        y_range=[y_range[0], y_range[1], 1],
        x_length=width,
        y_length=height,
        axis_config={"include_ticks": False, "stroke_width": 2, "tip_width": 0.18, "tip_height": 0.18},
        **kwargs,
    )
    labels = ax.get_axis_labels(
        MathTex("x", font_size=LABEL_SIZE), MathTex("y", font_size=LABEL_SIZE)
    )
    return ax, labels


def plot_clipped(ax, f, x_range, y_range, color=CURVE):
    return ax.plot(f, x_range=visible_x_range(f, x_range, y_range), color=color, stroke_width=4)


class Panel(VGroup):
    """A small labelled sketch: axes, the curve, and a caption above it."""

    def __init__(self, f, caption, x_range=(-3, 3), y_range=(-3, 3), width=5.2, height=3.6):
        self.ax, self.axis_labels = make_axes(x_range, y_range, width, height)
        self.graph = plot_clipped(self.ax, f, x_range, y_range)
        self.caption = Tex(caption, font_size=LABEL_SIZE + 2).next_to(self.ax, UP, buff=0.55)
        super().__init__(self.ax, self.axis_labels, self.graph, self.caption)

    def vertex_dot(self, h, k):
        return Dot(self.ax.c2p(h, k), color=HIGHLIGHT)

    def axis_line(self, h, y_range):
        return DashedLine(self.ax.c2p(h, y_range[0]), self.ax.c2p(h, y_range[1]), color=MUTED)


def show_panel(scene, panel):
    scene.play(Create(panel.ax), FadeIn(panel.axis_labels))
    scene.play(Create(panel.graph), Write(panel.caption))


# ----------------------------------------------------------------------------
# Subtopic 1.1: What is a parabola?
# ----------------------------------------------------------------------------
class ParabolaParts(Scene):
    def construct(self):
        head = title("What is a parabola?")
        self.play(Write(head))

        definition = Tex(
            r"The graph of $y = ax^2 + bx + c$, where $a, b, c \in \mathbb{R}$ and $a \neq 0$,\\"
            r"is a curve called a \textbf{parabola}.",
            font_size=BODY_SIZE,
        )
        self.play(Write(definition))
        self.wait(READ)
        self.play(FadeOut(definition))

        # y = x^2 + 5x + 6, drawn to scale
        f = lambda x: x**2 + 5 * x + 6
        x_range, y_range = (-5.5, 1.5), (-1, 7)
        ax, axis_labels = make_axes(
            x_range, y_range, 7, 5.6,
            y_axis_config={"include_ticks": True, "numbers_to_include": [2, 4], "font_size": 24},
        )
        VGroup(ax, axis_labels).to_edge(LEFT, buff=0.4).to_edge(DOWN, buff=0.3)
        graph = plot_clipped(ax, f, x_range, y_range)

        # Right-hand panel: one line per part of the parabola
        eq = MathTex(r"y = x^2 + 5x + 6", font_size=40, color=CURVE)
        roots_1 = Tex(r"Roots: $x^2 + 5x + 6 = (x + 2)(x + 3)$", font_size=30)
        roots_2 = Tex(r"$\alpha = -3, \quad \beta = -2$", font_size=30, color=HIGHLIGHT)
        y_int = Tex(r"$y$-intercept: $(0,\, c) = (0,\, 6)$", font_size=30)
        axis = Tex(r"Axis: $x = -\dfrac{b}{2a} = \dfrac{\alpha + \beta}{2} = -\dfrac{5}{2}$", font_size=30)
        disc = Tex(r"$D = b^2 - 4ac = 25 - 24 = 1$", font_size=30)
        vertex = Tex(
            r"Vertex $V$: $\left(-\dfrac{b}{2a},\, -\dfrac{D}{4a}\right) = \left(-\dfrac{5}{2},\, -\dfrac{1}{4}\right)$",
            font_size=30,
        )
        panel = VGroup(eq, roots_1, roots_2, y_int, axis, disc, vertex).arrange(
            DOWN, aligned_edge=LEFT, buff=0.35
        )
        max_width = config.frame_width / 2 - 1.0
        if panel.width > max_width:
            panel.scale_to_fit_width(max_width)
        panel.next_to(ax, RIGHT, buff=0.5).align_to(ax, UP)

        self.play(Create(ax), FadeIn(axis_labels))
        self.play(Write(eq))
        self.play(Create(graph), run_time=2)
        self.wait(PAUSE)

        # Roots: where the graph cuts the x-axis (y = 0)
        alpha, beta = Dot(ax.c2p(-3, 0), color=HIGHLIGHT), Dot(ax.c2p(-2, 0), color=HIGHLIGHT)
        alpha_label = MathTex(r"\alpha", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(alpha, DL, buff=0.1)
        beta_label = MathTex(r"\beta", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(beta, DR, buff=0.1)
        self.play(Write(roots_1))
        self.wait(PAUSE)
        self.play(Write(roots_2), FadeIn(alpha, scale=2), FadeIn(beta, scale=2),
                  Write(alpha_label), Write(beta_label))
        self.wait(READ)

        # y-intercept: x = 0 gives y = c
        c_dot = Dot(ax.c2p(0, 6), color=HIGHLIGHT)
        c_label = MathTex(r"(0,\, 6)", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(c_dot, LEFT, buff=0.15)
        self.play(Write(y_int), FadeIn(c_dot, scale=2), Write(c_label))
        self.wait(READ)

        # Axis of symmetry
        axis_line = DashedLine(ax.c2p(-2.5, -0.6), ax.c2p(-2.5, 7), color=MUTED)
        axis_label = MathTex(r"x = -\tfrac{5}{2}", font_size=LABEL_SIZE, color=MUTED).next_to(
            ax.c2p(-2.5, 6.6), RIGHT, buff=0.15
        )
        self.play(Write(axis), Create(axis_line), Write(axis_label))
        self.wait(READ)

        # Vertex: the turning point, on the axis of symmetry
        v_dot = Dot(ax.c2p(-2.5, -0.25), color=HIGHLIGHT)
        v_label = MathTex("V", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(v_dot, DOWN, buff=0.15)
        self.play(Write(disc))
        self.wait(PAUSE)
        self.play(Write(vertex), FadeIn(v_dot, scale=2), Write(v_label))
        self.play(Indicate(v_dot, color=HIGHLIGHT, scale_factor=2))
        self.wait(READ)


# ----------------------------------------------------------------------------
# Subtopic 2.1 (i): a decides which way the parabola opens
# ----------------------------------------------------------------------------
class EffectOfA(Scene):
    def construct(self):
        head = title(r"(i) $a$ decides which way the parabola opens")
        self.play(Write(head))

        up = Panel(lambda x: x**2 - 1, r"$a > 0$: opens upward")
        down = Panel(lambda x: -(x**2) + 1, r"$a < 0$: opens downward")
        VGroup(up, down).arrange(RIGHT, buff=1.0).move_to(DOWN * 0.4)

        show_panel(self, up)
        self.wait(PAUSE)
        show_panel(self, down)
        self.wait(READ)


# ----------------------------------------------------------------------------
# Subtopic 2.1 (ii): b, together with a, decides whether the vertex is left or right
# ----------------------------------------------------------------------------
class EffectOfB(Scene):
    def construct(self):
        head = title(r"(ii) $b$, together with $a$, decides where the vertex lies")
        rule = Tex(r"The vertex is at $x = -\dfrac{b}{2a}$", font_size=BODY_SIZE).next_to(head, DOWN, buff=0.3)
        note = Tex(r"(drawn for $a > 0$)", font_size=24, color=MUTED).to_corner(DR, buff=0.3)
        self.play(Write(head))
        self.play(Write(rule), FadeIn(note))

        x_range, y_range = (-5, 5), (-1, 7)
        right = Panel(lambda x: x**2 - 4 * x + 5, r"$-\dfrac{b}{2a} > 0$: vertex right of the $y$-axis",
                      x_range, y_range, width=5.2, height=3.4)
        left = Panel(lambda x: x**2 + 4 * x + 5, r"$-\dfrac{b}{2a} < 0$: vertex left of the $y$-axis",
                     x_range, y_range, width=5.2, height=3.4)
        VGroup(right, left).arrange(RIGHT, buff=1.0).next_to(rule, DOWN, buff=0.4)

        for panel, h in [(right, 2), (left, -2)]:
            show_panel(self, panel)
            self.play(Create(panel.axis_line(h, y_range)), FadeIn(panel.vertex_dot(h, 1), scale=2))
            self.wait(PAUSE)
        self.wait(READ)

        # Same picture, as a rule about the signs of a and b
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (head, note)])
        rules = bullets(
            r"$a,\, b$ opposite signs $\Rightarrow -\dfrac{b}{2a} > 0$: vertex on the right",
            r"$a,\, b$ same sign $\Rightarrow -\dfrac{b}{2a} < 0$: vertex on the left",
            r"$b = 0 \Rightarrow$ vertex on the $y$-axis",
            size=30,
        ).to_edge(LEFT, buff=0.5).shift(DOWN * 0.3)

        # Slide b from 4 to -4 (a = 1): the vertex crosses the y-axis at b = 0
        b = ValueTracker(4)
        demo_y = (-1, 8)
        ax, axis_labels = make_axes((-5, 5), demo_y, 5.2, 4.6)
        VGroup(ax, axis_labels).to_edge(RIGHT, buff=0.4).shift(DOWN * 0.3)
        f = lambda x: x**2 + b.get_value() * x + 5
        graph = always_redraw(lambda: plot_clipped(ax, f, (-5, 5), demo_y))
        vertex = always_redraw(lambda: Dot(ax.c2p(-b.get_value() / 2, f(-b.get_value() / 2)), color=HIGHLIGHT))
        readout = VGroup(MathTex("a = 1,\\ b =", font_size=32), DecimalNumber(4, num_decimal_places=1, font_size=32))
        readout.arrange(RIGHT, buff=0.15).next_to(ax, UP, buff=0.55)
        readout[1].add_updater(lambda m: m.set_value(b.get_value()))

        self.play(Write(rules[0]), Write(rules[1]), run_time=2)
        self.play(Create(ax), FadeIn(axis_labels), Create(graph), FadeIn(vertex), Write(readout))
        self.wait(PAUSE)
        self.play(b.animate.set_value(0), run_time=3)
        self.play(Write(rules[2]))
        self.wait(PAUSE)
        self.play(b.animate.set_value(-4), run_time=3)
        self.wait(READ)


# ----------------------------------------------------------------------------
# Subtopic 2.1 (iii): c decides where the graph meets the y-axis
# ----------------------------------------------------------------------------
class EffectOfC(Scene):
    def construct(self):
        head = title(r"(iii) $c$ decides where the graph meets the $y$-axis")
        rule = Tex(r"Put $x = 0$: $y = c$, so the graph meets the $y$-axis at $(0,\, c)$",
                   font_size=BODY_SIZE).next_to(head, DOWN, buff=0.3)
        note = Tex(r"(drawn for $a > 0$)", font_size=24, color=MUTED).to_corner(DR, buff=0.3)
        self.play(Write(head))
        self.play(Write(rule), FadeIn(note))

        x_range, y_range = (-2, 5), (-5, 6)
        above = Panel(lambda x: x**2 - 4 * x + 3, r"$c > 0$: above the origin", x_range, y_range, height=3.8)
        below = Panel(lambda x: x**2 - 2 * x - 3, r"$c < 0$: below the origin", x_range, y_range, height=3.8)
        VGroup(above, below).arrange(RIGHT, buff=1.0).next_to(rule, DOWN, buff=0.4)

        for panel, c in [(above, 3), (below, -3)]:
            show_panel(self, panel)
            dot = Dot(panel.ax.c2p(0, c), color=HIGHLIGHT)
            label = MathTex(r"(0,\, c)", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(dot, LEFT, buff=0.15)
            self.play(FadeIn(dot, scale=2), Write(label))
            self.wait(PAUSE)

        last = Tex(r"$c = 0$: the graph passes through the origin", font_size=BODY_SIZE)
        last.to_edge(DOWN, buff=0.35)
        self.play(Write(last))
        self.wait(READ)


# ----------------------------------------------------------------------------
# Subtopic 2.1 (iv): -D/4a decides whether the vertex is above or below the x-axis
# ----------------------------------------------------------------------------
class VertexHeight(Scene):
    def construct(self):
        head = title(r"(iv) $D$ decides whether the vertex is above or below the $x$-axis")
        rule = Tex(r"The $y$-coordinate of the vertex is $-\dfrac{D}{4a}$", font_size=BODY_SIZE)
        rule.next_to(head, DOWN, buff=0.3)
        note = Tex(r"(drawn for $a > 0$)", font_size=24, color=MUTED).to_corner(DR, buff=0.3)
        self.play(Write(head))
        self.play(Write(rule), FadeIn(note))

        x_range, y_range = (-2, 4), (-5, 6)
        above = Panel(lambda x: x**2 - 2 * x + 3, r"$-\dfrac{D}{4a} > 0$: vertex above the $x$-axis",
                      x_range, y_range, height=3.8)
        below = Panel(lambda x: x**2 - 2 * x - 3, r"$-\dfrac{D}{4a} < 0$: vertex below the $x$-axis",
                      x_range, y_range, height=3.8)
        VGroup(above, below).arrange(RIGHT, buff=1.0).next_to(rule, DOWN, buff=0.4)

        for panel, k in [(above, 2), (below, -4)]:
            show_panel(self, panel)
            dot = panel.vertex_dot(1, k)
            height = DashedLine(panel.ax.c2p(1, 0), panel.ax.c2p(1, k), color=MUTED)
            self.play(Create(height), FadeIn(dot, scale=2))
            self.wait(PAUSE)
        self.wait(READ)


# ----------------------------------------------------------------------------
# Subtopic 2.1 (v): D decides how many times the graph meets the x-axis
# ----------------------------------------------------------------------------
class DCases(Scene):
    def construct(self):
        head = title(r"(v) $D$ decides how many times the graph meets the $x$-axis")
        self.play(Write(head))

        x_range, y_range = (-2.5, 2.5), (-2.5, 2.5)
        shifts = [-1, 0, 1]   # a > 0: x^2 - 1 (D > 0), x^2 (D = 0), x^2 + 1 (D < 0)
        cells = []
        for a in (1, -1):
            row = []
            for k in shifts:
                f = lambda x, a=a, k=k: a * (x**2 + k)
                ax, labels = make_axes(x_range, y_range, 3.2, 1.9)
                row.append(VGroup(ax, labels, plot_clipped(ax, f, x_range, y_range)))
            cells.append(row)

        # Each graph gets its own label: "a > 0, D > 0", "a > 0, D = 0", ...
        # ... and the product term each label turns into at the end: aD > 0, aD = 0 or aD < 0
        case_labels, product_labels = [], []
        for row, a_sign in zip(cells, [1, -1]):
            for cell, d_sign in zip(row, [1, 0, -1]):
                label = MathTex(SIGN_TEXT["a"][a_sign] + r",\ " + SIGN_TEXT["D"][d_sign], font_size=32)
                label.next_to(cell[0], UP, buff=0.4)
                cell.add(label)
                case_labels.append(label)
                product_labels.append(MathTex(SIGN_TEXT["aD"][a_sign * d_sign], font_size=32, color=HIGHLIGHT))

        grid = VGroup(*[VGroup(*row).arrange(RIGHT, buff=0.8) for row in cells]).arrange(DOWN, buff=0.3)
        grid.next_to(head, DOWN, buff=0.3)

        # Points where each graph meets the x-axis (placed after the grid is in position)
        root_dots = []
        for row in cells:
            for col, k in enumerate(shifts):
                ax = row[col][0]
                dots = VGroup()
                if k == -1:
                    dots.add(Dot(ax.c2p(-1, 0), color=HIGHLIGHT), Dot(ax.c2p(1, 0), color=HIGHLIGHT))
                if k == 0:
                    dots.add(Dot(ax.c2p(0, 0), color=HIGHLIGHT))
                root_dots.append(dots)

        captions = VGroup(*[
            Tex(t, font_size=24).next_to(cells[1][i][0], DOWN, buff=0.2)
            for i, t in enumerate([
                r"cuts the $x$-axis at two points\\(two real roots)",
                r"touches the $x$-axis\\(equal roots)",
                r"does not meet the $x$-axis\\(no real roots)",
            ])
        ])

        # One graph at a time: its label, its axes, then the curve and where it meets the x-axis
        for r in range(2):
            for c in range(3):
                ax, labels, graph, label = cells[r][c]
                self.play(Write(label), run_time=0.8)
                self.play(Create(ax), FadeIn(labels), run_time=0.6)
                self.play(Create(graph), FadeIn(root_dots[3 * r + c], scale=2), run_time=1)
                self.wait(PAUSE)
        self.play(Write(captions))
        self.wait(READ)

        # Conclusion: every pair of signs becomes one product term
        for product, label in zip(product_labels, case_labels):
            product.move_to(label)
        self.play(FadeOut(captions))
        self.play(*[ReplacementTransform(label, product)
                    for label, product in zip(case_labels, product_labels)], run_time=2)
        self.wait(PAUSE)

        # Make room under the grid for the conclusion
        on_screen = Group(*[m for m in self.mobjects if m is not head])
        self.play(on_screen.animate.scale(0.8).next_to(head, DOWN, buff=0.25))

        conclusion = VGroup(*[
            Tex(t, font_size=28) for t in [
                r"$aD > 0$: vertex below the $x$-axis",
                r"$aD = 0$: vertex on the $x$-axis",
                r"$aD < 0$: vertex above the $x$-axis",
            ]
        ]).arrange(RIGHT, buff=0.6)
        if conclusion.width > config.frame_width - 1:
            conclusion.scale_to_fit_width(config.frame_width - 1)
        reason = Tex(r"(the vertex height is $-\dfrac{D}{4a}$, so its sign is opposite to that of $aD$)",
                     font_size=24, color=MUTED)
        VGroup(conclusion, reason).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.35)
        self.play(Write(conclusion))
        self.play(FadeIn(reason))
        self.wait(READ)
