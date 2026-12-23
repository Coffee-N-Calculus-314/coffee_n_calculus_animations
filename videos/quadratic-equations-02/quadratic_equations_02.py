"""
Quadratic Equations - Video 02: the graph of a quadratic.

Each Scene class is one section of the video, in this order:

    Intro           Opening title "Quadratic Equation", held while the introduction is spoken
    ParabolaParts   Topic 1       How to plot a parabola? (roots, y-intercept, axis, vertex)
    EffectOfA       Topic 2 (i)   a decides which way the parabola opens
    EffectOfB       Topic 2 (ii)  b, with a, decides whether the vertex is left or right
    EffectOfC       Topic 2 (iii) c decides where the graph meets the y-axis
    VertexHeight    Topic 2 (iv)  -D/4a decides whether the vertex is above or below the x-axis
    DCases          Topic 2 (v)   D decides how many times the graph meets the x-axis;
                                  the sign of aD decides the side of the vertex
    Question211     Question (2.1.1) signs of a, b, c, D from a graph
    Question212     Question (2.1.2) pick the graph for a > 0, b < 0, c < 0 (by elimination)
    Question213     Question (2.1.3) match abc and abc/D with graphs (matrix match), then the outro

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
MUTED = GREY_B          # axes of symmetry, side notes, options that are ruled out

TITLE_SIZE = 40
SUBTITLE_SIZE = 32
BODY_SIZE = 34
LABEL_SIZE = 28

PAUSE = 1.0             # short pause between steps
READ = 2.5              # time to read a line of text
TRY_IT = 5.0            # time the question stays up before the solution starts

TOPIC_2 = r"$a$, $b$, $c$, $D$ of a Parabola"

# Labels for the sign of a quantity: SIGN_TEXT["a"][1] is "a > 0", SIGN_TEXT["aD"][0] is "aD = 0"
SIGN_TEXT = {
    name: {1: f"{name} > 0", 0: f"{name} = 0", -1: f"{name} < 0"}
    for name in ("a", "b", "c", "D", "aD", "abc", r"\dfrac{abc}{D}")
}


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def fit_width(mob, width=None):
    width = width or config.frame_width - 1
    if mob.width > width:
        mob.scale_to_fit_width(width)
    return mob


def headings(main, sub=None):
    """The clip's heading, with an optional sub-heading under it."""
    group = VGroup(Tex(main, font_size=TITLE_SIZE))
    if sub:
        group.add(Tex(sub, font_size=SUBTITLE_SIZE, color=MUTED))
    group.arrange(DOWN, buff=0.15).to_edge(UP, buff=0.35)
    return fit_width(group)


def bring_in_headings(scene, heads, carried=1):
    """Write the heading, leaving out the lines already on screen from the previous clip.
    carried = how many heading lines are carried over (0: write all, 1: main heading, 2: both)."""
    scene.add(*heads[:carried])
    if len(heads) > carried:
        scene.play(Write(VGroup(*heads[carried:])))
    scene.remove(*heads)
    scene.add(heads)    # one group again, so later code can leave the heading out by name


def bullets(*lines, size=BODY_SIZE, buff=0.3):
    return VGroup(*[Tex(line, font_size=size) for line in lines]).arrange(
        DOWN, aligned_edge=LEFT, buff=buff
    )


def visible_x_range(f, x_range, y_range, samples=2000):
    """The part of x_range where f stays inside y_range, so curves don't run off the axes."""
    xs = np.linspace(x_range[0], x_range[1], samples)
    inside = [x for x in xs if y_range[0] <= f(x) <= y_range[1]]
    return [inside[0], inside[-1]]


def make_axes(x_range, y_range, width, height, hide=None, **kwargs):
    """Axes without ticks. hide="x" or hide="y" leaves out an axis that the sketch doesn't need."""
    ax = Axes(
        x_range=[x_range[0], x_range[1], 1],
        y_range=[y_range[0], y_range[1], 1],
        x_length=width,
        y_length=height,
        axis_config={"include_ticks": False, "stroke_width": 2, "tip_width": 0.18, "tip_height": 0.18},
        **kwargs,
    )
    labels = VGroup()
    if hide != "x":
        labels.add(ax.get_x_axis_label(MathTex("x", font_size=LABEL_SIZE)))
    else:
        ax.x_axis.set_opacity(0)   # kept (invisible) so coordinates still work
    if hide != "y":
        labels.add(ax.get_y_axis_label(MathTex("y", font_size=LABEL_SIZE)))
    else:
        ax.y_axis.set_opacity(0)
    return ax, labels


def plot_clipped(ax, f, x_range, y_range, color=CURVE):
    return ax.plot(f, x_range=visible_x_range(f, x_range, y_range), color=color, stroke_width=4)


class Panel(VGroup):
    """A small labelled sketch: axes, the curve, and a caption above it."""

    def __init__(self, f, caption, x_range=(-3, 3), y_range=(-3, 3), width=5.2, height=3.6, hide=None):
        self.ax, self.axis_labels = make_axes(x_range, y_range, width, height, hide=hide)
        self.graph = plot_clipped(self.ax, f, x_range, y_range)
        self.caption = Tex(caption, font_size=LABEL_SIZE + 2).next_to(self.ax, UP, buff=0.5)
        super().__init__(self.ax, self.axis_labels, self.graph, self.caption)

    def vertex_dot(self, h, k):
        return Dot(self.ax.c2p(h, k), color=HIGHLIGHT)

    def axis_line(self, h, y_range):
        return DashedLine(self.ax.c2p(h, y_range[0]), self.ax.c2p(h, y_range[1]), color=MUTED)


def wait_until(scene, t):
    """Hold the frame until t seconds into the clip (the start of the next sentence)."""
    dt = t - scene.renderer.time
    if dt > 0.01:
        scene.wait(dt)


def show_panel(scene, panel, run_time=None):
    """Draw the axes, then the curve with its caption. run_time: total seconds for both (default: Manim's own)."""
    kw = {} if run_time is None else {"run_time": run_time * 0.4}
    scene.play(Create(panel.ax), FadeIn(panel.axis_labels), **kw)
    kw = {} if run_time is None else {"run_time": run_time * 0.6}
    scene.play(Create(panel.graph), Write(panel.caption), **kw)


def step(reason, *results, size=28):
    """One line of a solution: the reason, then what follows from it, one line each, indented below."""
    group = VGroup(Tex(reason, font_size=size), *[Tex(r, font_size=size) for r in results])
    group.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    for line in group[1:]:
        line.shift(RIGHT * 0.4)
    return group


# ----------------------------------------------------------------------------
# Opening title
# ----------------------------------------------------------------------------
INTRO_LENGTH = 21.56    # seconds: the length of the spoken introduction


class Intro(Scene):
    def construct(self):
        name = Tex("Quadratic Equation", font_size=72)
        self.play(Write(name), run_time=2)
        self.wait(INTRO_LENGTH - 2)


# ----------------------------------------------------------------------------
# Topic 1: How to plot a parabola?
# ----------------------------------------------------------------------------
class ParabolaParts(Scene):
    # When each step starts, in seconds from the start of this clip's voiceover
    CUES = {
        "graph": 3.0,
        "roots": 5.5,
        "y_intercept": 12.5,
        "axis": 19.9,
        "discriminant": 37.1,
        "vertex": 44.6,
        "end": 58.1,
    }

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings("How to plot a parabola?")
        self.play(Write(heads))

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
        fit_width(panel, config.frame_width / 2 - 1.0)
        panel.next_to(ax, RIGHT, buff=0.5).align_to(ax, UP)

        cue("graph")
        self.play(Create(ax), FadeIn(axis_labels), Write(eq), run_time=1)
        self.play(Create(graph), run_time=1.4)

        # Roots: where the graph cuts the x-axis (y = 0)
        alpha, beta = Dot(ax.c2p(-3, 0), color=HIGHLIGHT), Dot(ax.c2p(-2, 0), color=HIGHLIGHT)
        alpha_label = MathTex(r"\alpha", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(alpha, DL, buff=0.1)
        beta_label = MathTex(r"\beta", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(beta, DR, buff=0.1)
        cue("roots")
        self.play(Write(roots_1), Write(roots_2), FadeIn(alpha, scale=2), FadeIn(beta, scale=2),
                  Write(alpha_label), Write(beta_label))

        # y-intercept: x = 0 gives y = c
        c_dot = Dot(ax.c2p(0, 6), color=HIGHLIGHT)
        c_label = MathTex(r"(0,\, 6)", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(c_dot, LEFT, buff=0.15)
        cue("y_intercept")
        self.play(Write(y_int), FadeIn(c_dot, scale=2), Write(c_label))

        # Axis of symmetry
        axis_line = DashedLine(ax.c2p(-2.5, -0.6), ax.c2p(-2.5, 7), color=MUTED)
        axis_label = MathTex(r"x = -\tfrac{5}{2}", font_size=LABEL_SIZE, color=MUTED).next_to(
            ax.c2p(-2.5, 6.6), RIGHT, buff=0.15
        )
        cue("axis")
        self.play(Write(axis), Create(axis_line), Write(axis_label))

        # Vertex: the turning point, on the axis of symmetry
        v_dot = Dot(ax.c2p(-2.5, -0.25), color=HIGHLIGHT)
        v_label = MathTex("V", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(v_dot, DOWN, buff=0.15)
        cue("discriminant")
        self.play(Write(disc))
        cue("vertex")
        self.play(Write(vertex), FadeIn(v_dot, scale=2), Write(v_label))
        self.play(Indicate(v_dot, color=HIGHLIGHT, scale_factor=2))
        cue("end")


# ----------------------------------------------------------------------------
# Topic 2 (i): a decides which way the parabola opens
# ----------------------------------------------------------------------------
class EffectOfA(Scene):
    # When each step starts, in seconds from the start of this clip's voiceover
    CUES = {"upward": 35.3, "downward": 39.5, "end": 44.74}

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings(TOPIC_2, r"(i) $a$ decides which way the parabola opens")
        self.play(Write(heads))

        up = Panel(lambda x: x**2 - 1, r"$a > 0$: opens upward")
        down = Panel(lambda x: -(x**2) + 1, r"$a < 0$: opens downward")
        VGroup(up, down).arrange(RIGHT, buff=1.0).next_to(heads, DOWN, buff=0.7)

        cue("upward")
        show_panel(self, up)
        cue("downward")
        show_panel(self, down)
        cue("end")


# ----------------------------------------------------------------------------
# Topic 2 (ii): b, together with a, decides whether the vertex is left or right
# (only left/right of the y-axis matters here, so the x-axis is left out)
# ----------------------------------------------------------------------------
class EffectOfB(Scene):
    # When each step starts, in seconds from the start of this clip's voiceover
    CUES = {
        "vertex_rule": 2.9,
        "right": 11.4,
        "left": 17.4,
        "sign_rules": 26.9,
        "slider": 43.3,
        "b_zero": 55.4,
        "end": 61.36,
    }

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings(TOPIC_2, r"(ii) $b$, together with $a$, decides where the vertex lies")
        rule = Tex(r"The vertex is at $x = -\dfrac{b}{2a}$", font_size=BODY_SIZE).next_to(heads, DOWN, buff=0.25)
        note = Tex(r"(drawn for $a > 0$)", font_size=24, color=MUTED).to_corner(DR, buff=0.3)
        bring_in_headings(self, heads, carried=1)
        cue("vertex_rule")
        self.play(Write(rule), FadeIn(note))

        x_range, y_range = (-5, 5), (-1, 7)
        right = Panel(lambda x: x**2 - 4 * x + 5, r"$-\dfrac{b}{2a} > 0$: vertex right of the $y$-axis",
                      x_range, y_range, width=5.2, height=3.0, hide="x")
        left = Panel(lambda x: x**2 + 4 * x + 5, r"$-\dfrac{b}{2a} < 0$: vertex left of the $y$-axis",
                     x_range, y_range, width=5.2, height=3.0, hide="x")
        VGroup(right, left).arrange(RIGHT, buff=1.0).next_to(rule, DOWN, buff=0.35)

        for name, panel, h in [("right", right, 2), ("left", left, -2)]:
            cue(name)
            show_panel(self, panel)
            self.play(Create(panel.axis_line(h, y_range)), FadeIn(panel.vertex_dot(h, 1), scale=2))

        # Same picture, as a rule about the sign of ab
        rules = VGroup(
            step(r"$a,\, b$ opposite signs $\Rightarrow ab < 0$",
                 r"$\Rightarrow -\dfrac{b}{2a} > 0$: vertex on the right", size=30),
            step(r"$a,\, b$ same sign $\Rightarrow ab > 0$",
                 r"$\Rightarrow -\dfrac{b}{2a} < 0$: vertex on the left", size=30),
            Tex(r"$b = 0 \Rightarrow$ vertex on the $y$-axis", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        fit_width(rules, 6.4).to_edge(LEFT, buff=0.5).shift(DOWN * 0.5)

        # Slide b from 4 to -4 (a = 1): the vertex crosses the y-axis at b = 0
        b = ValueTracker(4)
        demo_y = (-1, 8)
        ax, axis_labels = make_axes((-5, 5), demo_y, 5.2, 4.4, hide="x")
        VGroup(ax, axis_labels).to_edge(RIGHT, buff=0.4).shift(DOWN * 0.6)
        f = lambda x: x**2 + b.get_value() * x + 5
        graph = always_redraw(lambda: plot_clipped(ax, f, (-5, 5), demo_y))
        vertex = always_redraw(lambda: Dot(ax.c2p(-b.get_value() / 2, f(-b.get_value() / 2)), color=HIGHLIGHT))
        readout = VGroup(MathTex("a = 1,\\ b =", font_size=32), DecimalNumber(4, num_decimal_places=1, font_size=32))
        readout.arrange(RIGHT, buff=0.15).next_to(ax, UP, buff=0.35)
        readout[1].add_updater(lambda m: m.set_value(b.get_value()))

        cue("sign_rules")
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (heads, note)])
        self.play(Write(rules[0]), Write(rules[1]), run_time=2)
        def sweep(*values, until):
            """Slide b through the given values, slowly, so the last one is reached at the cue `until`."""
            legs = [abs(v - w) for v, w in zip([b.get_value(), *values], values)]
            total = self.CUES[until] - self.renderer.time
            for v, leg in zip(values, legs):
                self.play(b.animate.set_value(v), run_time=total * leg / sum(legs))

        cue("slider")
        self.play(Create(ax), FadeIn(axis_labels), Create(graph), FadeIn(vertex), Write(readout))
        sweep(-4, 0, until="b_zero")          # right of the axis, then left, then back to b = 0
        self.play(Write(rules[2]))
        cue("end")


# ----------------------------------------------------------------------------
# Topic 2 (iii): c decides where the graph meets the y-axis
# ----------------------------------------------------------------------------
class EffectOfC(Scene):
    # When each step starts, in seconds from the start of this clip's voiceover
    CUES = {"y_axis_rule": 4.9, "above": 11.0, "below": 13.8, "origin": 15.6, "end": 17.62}

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings(TOPIC_2, r"(iii) $c$ decides where the graph meets the $y$-axis")
        rule = Tex(r"Put $x = 0$: $y = c$, so the graph meets the $y$-axis at $(0,\, c)$",
                   font_size=BODY_SIZE).next_to(heads, DOWN, buff=0.25)
        note = Tex(r"(drawn for $a > 0$)", font_size=24, color=MUTED).to_corner(DR, buff=0.3)
        bring_in_headings(self, heads, carried=1)
        cue("y_axis_rule")
        self.play(Write(rule), FadeIn(note), run_time=1.2)

        x_range, y_range = (-2, 5), (-5, 6)
        above = Panel(lambda x: x**2 - 4 * x + 3, r"$c > 0$: above the origin", x_range, y_range, height=3.2)
        below = Panel(lambda x: x**2 - 2 * x - 3, r"$c < 0$: below the origin", x_range, y_range, height=3.2)
        VGroup(above, below).arrange(RIGHT, buff=1.0).next_to(rule, DOWN, buff=0.3)

        for name, panel, c in [("above", above, 3), ("below", below, -3)]:
            cue(name)
            show_panel(self, panel, run_time=1.2)
            dot = Dot(panel.ax.c2p(0, c), color=HIGHLIGHT)
            label = MathTex(r"(0,\, c)", font_size=LABEL_SIZE, color=HIGHLIGHT).next_to(dot, LEFT, buff=0.15)
            self.play(FadeIn(dot, scale=2), Write(label), run_time=0.5)

        last = Tex(r"$c = 0$: the graph passes through the origin", font_size=BODY_SIZE)
        last.to_edge(DOWN, buff=0.35)
        cue("origin")
        self.play(Write(last), run_time=1.0)
        cue("end")


# ----------------------------------------------------------------------------
# Topic 2 (iv): -D/4a decides whether the vertex is above or below the x-axis
# ----------------------------------------------------------------------------
class VertexHeight(Scene):
    # When each step starts, in seconds from the start of this clip's voiceover
    CUES = {"height_rule": 4.9, "above": 13.25, "below": 20.95, "end": 29.68}

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings(TOPIC_2, r"(iv) $D$ decides whether the vertex is above or below the $x$-axis")
        rule = Tex(r"The $y$-coordinate of the vertex is $-\dfrac{D}{4a}$", font_size=BODY_SIZE)
        rule.next_to(heads, DOWN, buff=0.25)
        note = Tex(r"(drawn for $a > 0$)", font_size=24, color=MUTED).to_corner(DR, buff=0.3)
        bring_in_headings(self, heads, carried=1)
        cue("height_rule")
        self.play(Write(rule), FadeIn(note))

        x_range, y_range = (-2, 4), (-5, 6)
        above = Panel(lambda x: x**2 - 2 * x + 3, r"$-\dfrac{D}{4a} > 0$: vertex above the $x$-axis",
                      x_range, y_range, height=3.3)
        below = Panel(lambda x: x**2 - 2 * x - 3, r"$-\dfrac{D}{4a} < 0$: vertex below the $x$-axis",
                      x_range, y_range, height=3.3)
        VGroup(above, below).arrange(RIGHT, buff=1.0).next_to(rule, DOWN, buff=0.3)

        for name, panel, k in [("above", above, 2), ("below", below, -4)]:
            cue(name)
            show_panel(self, panel)
            dot = panel.vertex_dot(1, k)
            height = DashedLine(panel.ax.c2p(1, 0), panel.ax.c2p(1, k), color=MUTED)
            self.play(Create(height), FadeIn(dot, scale=2))
        cue("end")


# ----------------------------------------------------------------------------
# Topic 2 (v): D decides how many times the graph meets the x-axis,
# and the sign of aD decides which side of the x-axis the vertex is on
# (only the x-axis matters here, so the y-axis is left out)
# ----------------------------------------------------------------------------
class DCases(Scene):
    # When each step starts, in seconds from the start of this clip's voiceover.
    # Only the three conclusions are spoken; everything before them is paced to finish by "below".
    CUES = {"below": 22.6, "on": 25.4, "above": 28.0, "end": 48.84}

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings(TOPIC_2, r"(v) $D$ decides how many times the graph meets the $x$-axis")
        bring_in_headings(self, heads, carried=1)

        x_range, y_range = (-2.5, 2.5), (-2.5, 2.5)
        shifts = [-1, 0, 1]   # a > 0: x^2 - 1 (D > 0), x^2 (D = 0), x^2 + 1 (D < 0)
        cells = []
        for a in (1, -1):
            row = []
            for k in shifts:
                f = lambda x, a=a, k=k: a * (x**2 + k)
                ax, labels = make_axes(x_range, y_range, 3.2, 1.65, hide="y")
                row.append(VGroup(ax, labels, plot_clipped(ax, f, x_range, y_range)))
            cells.append(row)

        # Each graph gets its own label ("a > 0, D > 0", ...) and the product term it turns into at the end
        case_labels, product_labels, products = [], [], []
        for row, a_sign in zip(cells, [1, -1]):
            for cell, d_sign in zip(row, [1, 0, -1]):
                label = MathTex(SIGN_TEXT["a"][a_sign] + r",\ " + SIGN_TEXT["D"][d_sign], font_size=32)
                label.next_to(cell[0], UP, buff=0.25)
                cell.add(label)
                case_labels.append(label)
                product_labels.append(MathTex(SIGN_TEXT["aD"][a_sign * d_sign], font_size=32, color=HIGHLIGHT))
                products.append(a_sign * d_sign)

        grid = VGroup(*[VGroup(*row).arrange(RIGHT, buff=0.8) for row in cells]).arrange(DOWN, buff=0.3)
        grid.next_to(heads, DOWN, buff=0.25)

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
            Tex(t, font_size=24).next_to(cells[1][i][0], DOWN, buff=0.15)
            for i, t in enumerate([
                r"cuts the $x$-axis at two points\\(two real roots)",
                r"touches the $x$-axis\\(equal roots)",
                r"does not meet the $x$-axis\\(no real roots)",
            ])
        ])

        # One graph at a time: its label, its axis, then the curve and where it meets the x-axis
        for r in range(2):
            for c in range(3):
                ax, labels, graph, label = cells[r][c]
                self.play(Write(label), Create(ax), FadeIn(labels), run_time=0.8)
                self.play(Create(graph), FadeIn(root_dots[3 * r + c], scale=2), run_time=1)
                self.wait(0.6)
        self.play(Write(captions), run_time=1.2)
        self.wait(1.0)

        # Every pair of signs becomes one product term
        for product, label in zip(product_labels, case_labels):
            product.move_to(label)
        self.play(FadeOut(captions), run_time=0.5)
        self.play(*[ReplacementTransform(label, product)
                    for label, product in zip(case_labels, product_labels)], run_time=1.5)
        self.wait(0.6)

        # Make room under the grid for the conclusion
        on_screen = Group(*[m for m in self.mobjects if m is not heads])
        self.play(on_screen.animate.scale(0.8).next_to(heads, DOWN, buff=0.2), run_time=0.8)

        conclusion = VGroup(*[
            Tex(t, font_size=28) for t in [
                r"$aD > 0$: vertex below the $x$-axis",
                r"$aD = 0$: vertex on the $x$-axis",
                r"$aD < 0$: vertex above the $x$-axis",
            ]
        ]).arrange(RIGHT, buff=0.6)
        fit_width(conclusion)
        reason = Tex(r"(the vertex height is $-\dfrac{D}{4a}$, so its sign is opposite to that of $aD$)",
                     font_size=24, color=MUTED)
        VGroup(conclusion, reason).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.3)

        # Circle the two graphs of each case (aD > 0, then = 0, then < 0), then let the circles fade
        flat_cells = [cell for row in cells for cell in row]
        for name, line, sign in zip(["below", "on", "above"], conclusion, [1, 0, -1]):
            rings = VGroup(*[
                SurroundingRectangle(VGroup(flat_cells[i][0], flat_cells[i][2], product_labels[i]),
                                     color=HIGHLIGHT, corner_radius=0.25, buff=0.12)
                for i, p in enumerate(products) if p == sign
            ])
            cue(name)
            self.play(Create(rings), Write(line), run_time=0.8)
            self.wait(1)
            self.play(FadeOut(rings), run_time=0.6)
        self.play(FadeIn(reason))
        cue("end")


# ----------------------------------------------------------------------------
# Questions on Topic 2
# ----------------------------------------------------------------------------
class Question211(Scene):
    """Signs of a, b, c and D from a graph."""
    # When each step starts, in seconds from the start of this clip's voiceover
    CUES = {"a": 9.0, "b": 16.95, "D": 26.7, "c": 47.2, "end": 53.26}

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings(TOPIC_2, "Question")
        question = Tex(r"From the graph of $y = ax^2 + bx + c$, find the signs of $a$, $b$, $c$ and $D$.",
                       font_size=30)
        fit_width(question).next_to(heads, DOWN, buff=0.3)

        h, k = 1.2, 2.0
        f = lambda x: -((x - h) ** 2) + k
        x_range, y_range = (-2, 4), (-3, 3)
        ax, labels = make_axes(x_range, y_range, 5.4, 4.2)
        graph = plot_clipped(ax, f, x_range, y_range)
        VGroup(ax, labels, graph).next_to(question, DOWN, buff=0.5).to_edge(LEFT, buff=0.5)

        bring_in_headings(self, heads, carried=1)
        self.play(Write(question), run_time=1.2)
        self.play(Create(ax), FadeIn(labels), run_time=0.6)
        self.play(Create(graph), run_time=1.0)

        steps = VGroup(
            step(r"Opens downward", r"$\Rightarrow a < 0$"),
            step(r"Vertex right of the $y$-axis",
                 r"$\Rightarrow -\dfrac{b}{2a} > 0$ or $ab < 0$",
                 r"$\Rightarrow b > 0$*"),
            step(r"Vertex above the $x$-axis (it cuts the $x$-axis twice)",
                 r"$\Rightarrow -\dfrac{D}{4a} > 0$ or $aD < 0$",
                 r"$\Rightarrow D > 0$"),
            step(r"Meets the $y$-axis above $O$", r"$\Rightarrow c > 0$"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        fit_width(steps, 6.6).next_to(ax, RIGHT, buff=0.4).next_to(question, DOWN, buff=0.35, coor_mask=[0, 1, 0])
        answer = MathTex(r"a < 0,\quad b > 0,\quad c > 0,\quad D > 0", font_size=32, color=HIGHLIGHT)
        answer.next_to(steps, DOWN, buff=0.3).align_to(steps, LEFT)
        box = SurroundingRectangle(answer, color=HIGHLIGHT, buff=0.15)

        vertex = Dot(ax.c2p(h, k), color=HIGHLIGHT)
        axis_line = DashedLine(ax.c2p(h, y_range[0]), ax.c2p(h, y_range[1]), color=MUTED)
        height = DashedLine(ax.c2p(h, 0), ax.c2p(h, k), color=HIGHLIGHT)
        roots = VGroup(*[Dot(ax.c2p(h + s * np.sqrt(k), 0), color=HIGHLIGHT) for s in (-1, 1)])
        y_int = Dot(ax.c2p(0, f(0)), color=HIGHLIGHT)

        # The voiceover says b < 0 here by mistake; this note corrects it on screen
        correction = Tex(r"*opposite sign $\Rightarrow b > 0$", font_size=26, color=HIGHLIGHT)
        correction.to_corner(DL, buff=0.35)

        cue("a")
        self.play(Write(steps[0]), Indicate(graph, color=HIGHLIGHT))
        cue("b")
        self.play(Write(steps[1]), Create(axis_line), FadeIn(vertex, scale=2))
        self.play(FadeIn(correction))
        cue("D")
        self.play(Write(steps[2]), FadeOut(axis_line), Create(height), FadeIn(roots, scale=2))
        cue("c")
        self.play(Write(steps[3]), FadeIn(y_int, scale=2))
        self.play(Write(answer), Create(box))
        cue("end")


class Question212(Scene):
    """Which graph fits a > 0, b < 0, c < 0? Solved by ruling options out."""
    # When each step starts, in seconds from the start of this clip's voiceover
    CUES = {"question": 4.3, "a": 16.9, "c": 20.5, "check_b": 28.2, "answer": 38.2, "end": 42.6}

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings(TOPIC_2, "Question")
        question = Tex(r"Which of the following graphs represents $f(x) = ax^2 + bx + c\ (a \neq 0)$\\"
                       r"when $a > 0$, $b < 0$ and $c < 0$?", font_size=30)
        fit_width(question).next_to(heads, DOWN, buff=0.3)

        x_range, y_range = (-1.5, 3.5), (-2.5, 3)
        options = {   # name: (f, vertex x)
            "A": (lambda x: (x - 1.5) ** 2 - 1, 1.5),
            "B": (lambda x: (x - 0.4) ** 2 - 1, 0.4),
            "C": (lambda x: (x - 0.5) ** 2 + 1, 0.5),
            "D": (lambda x: -((x - 0.5) ** 2) - 0.5, 0.5),
        }
        panels = {}
        for name, (f, _) in options.items():
            ax, labels = make_axes(x_range, y_range, 2.7, 2.3)
            graph = plot_clipped(ax, f, x_range, y_range)
            tag = Tex(f"({name})", font_size=30).next_to(ax, UP, buff=0.4)
            panels[name] = VGroup(ax, labels, graph, tag)
        row = VGroup(*panels.values()).arrange(RIGHT, buff=0.45)
        fit_width(row).next_to(question, DOWN, buff=0.4)

        bring_in_headings(self, heads, carried=2)
        cue("question")
        self.play(Write(question))
        self.play(LaggedStart(*[FadeIn(p) for p in panels.values()], lag_ratio=0.3))

        def explain(text, previous=None, run_time=None):
            line = Tex(text, font_size=30).to_edge(DOWN, buff=0.6)
            fit_width(line)
            kw = {} if run_time is None else {"run_time": run_time}
            if previous is None:
                self.play(Write(line), **kw)
            else:
                self.play(ReplacementTransform(previous, line), **kw)
            return line

        def rule_out(*names, run_time=1):
            self.play(*[panels[n].animate.fade(0.8) for n in names], run_time=run_time)

        # a > 0: must open upward
        cue("a")
        line = explain(r"$a > 0$: the graph opens upward, so (D) is ruled out.", run_time=1.4)
        self.play(Indicate(panels["D"][2], color=HIGHLIGHT), run_time=0.8)
        rule_out("D", run_time=0.8)

        # c < 0: must meet the y-axis below O
        cue("c")
        line = explain(r"$c < 0$: the graph meets the $y$-axis below $O$, so (A) and (C) are ruled out.", line)
        y_dots = VGroup(*[Dot(panels[n][0].c2p(0, options[n][0](0)), color=HIGHLIGHT) for n in "ABC"])
        self.play(FadeIn(y_dots, scale=2))
        self.wait(PAUSE)
        rule_out("A", "C")
        self.play(FadeOut(y_dots[0]), FadeOut(y_dots[2]))

        # Check (B): a > 0 and b < 0 give ab < 0, so the vertex is right of the y-axis
        cue("check_b")
        line = explain(r"Check (B): $a > 0,\ b < 0 \Rightarrow ab < 0 \Rightarrow$ vertex right of the $y$-axis", line)
        ax_b, h = panels["B"][0], options["B"][1]
        self.play(Create(DashedLine(ax_b.c2p(h, y_range[0]), ax_b.c2p(h, y_range[1]), color=MUTED)),
                  FadeIn(Dot(ax_b.c2p(h, options["B"][0](h)), color=HIGHLIGHT), scale=2))

        answer = Tex(r"Answer: (B)", font_size=36, color=HIGHLIGHT)
        cue("answer")
        self.play(ReplacementTransform(line, answer.to_edge(DOWN, buff=0.6)),
                  Create(SurroundingRectangle(panels["B"], color=HIGHLIGHT, buff=0.15)))
        cue("end")


class Question213(Scene):
    """Matrix match: the sign of abc and of abc/D for four graphs."""
    # When each step starts, in seconds from the start of this clip's voiceover.
    # Inside each graph's working, its lines are spread evenly until the next cue.
    CUES = {
        "p": 48.9, "q": 63.5, "r": 80.1, "s": 94.4,
        "A": 117.6, "B": 122.2, "C": 125.9, "D": 130.6,
        "end": 135.32,
    }

    def construct(self):
        cue = lambda name: wait_until(self, self.CUES[name])
        heads = headings(TOPIC_2, "Question")
        question = Tex(r"The graphs of $f(x) = ax^2 + bx + c\ (a \neq 0)$ are given in Column II, "
                       r"where $D = b^2 - 4ac$.\\ Match the items in Column I with those in Column II.",
                       font_size=26)
        fit_width(question).next_to(heads, DOWN, buff=0.25)

        # Column I
        conditions = [   # (label, which product, its sign)
            ("A", r"\dfrac{abc}{D}", 1), ("B", r"\dfrac{abc}{D}", -1),
            ("C", "abc", 1), ("D", "abc", -1),
        ]
        col_1 = VGroup(*[
            MathTex(rf"\text{{({name})}}\quad " + SIGN_TEXT[q][s], font_size=34) for name, q, s in conditions
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        col_1_head = Tex(r"\textbf{Column I}", font_size=30)

        # Column II: every vertex is right of the y-axis
        x_range, y_range = (-1, 4), (-4, 4)
        graphs = {   # name: (f, signs of a, c, D)
            "p": (lambda x: (x - 2) ** 2 - 1, 1, 1, 1),
            "q": (lambda x: -((x - 1.5) ** 2) + 3, -1, 1, 1),
            "r": (lambda x: (x - 1.5) ** 2 + 1, 1, 1, -1),
            "s": (lambda x: -((x - 1.5) ** 2) - 1, -1, -1, -1),
        }
        cells = {}
        for name, (f, *_rest) in graphs.items():
            ax, labels = make_axes(x_range, y_range, 2.4, 1.45)
            graph = plot_clipped(ax, f, x_range, y_range)
            tag = Tex(f"({name})", font_size=28).next_to(ax, LEFT, buff=0.15)
            cells[name] = VGroup(ax, labels, graph, tag)
        col_2 = VGroup(
            VGroup(cells["p"], cells["q"]).arrange(RIGHT, buff=0.5),
            VGroup(cells["r"], cells["s"]).arrange(RIGHT, buff=0.5),
        ).arrange(DOWN, buff=0.5)
        col_2_head = Tex(r"\textbf{Column II}", font_size=30)

        left = VGroup(col_1_head, col_1).arrange(DOWN, buff=0.4)
        right = VGroup(col_2_head, col_2).arrange(DOWN, buff=0.3)
        left.to_edge(LEFT, buff=0.6).next_to(question, DOWN, buff=0.35, coor_mask=[0, 1, 0])
        right.to_edge(RIGHT, buff=0.4).next_to(question, DOWN, buff=0.3, coor_mask=[0, 1, 0])

        bring_in_headings(self, heads, carried=2)
        self.play(Write(question))
        self.play(FadeIn(left), FadeIn(right))

        # Work from the right: find the signs for each graph, then abc and abc/D
        signs = {}
        work_box = Rectangle(width=right.get_left()[0] + config.frame_width / 2 - 1.0, height=4.4)
        work_box.set_opacity(0).to_edge(LEFT, buff=0.5).align_to(left, UP)
        next_cue = {"p": "q", "q": "r", "r": "s", "s": "A"}
        for name, (f, a, c, d) in graphs.items():
            b = -a                       # vertex right of the y-axis: ab < 0
            abc, abc_d = a * b * c, a * b * c * d
            signs[name] = {"abc": abc, r"\dfrac{abc}{D}": abc_d}

            ring = SurroundingRectangle(cells[name], color=HIGHLIGHT, buff=0.1)
            work = VGroup(
                Tex(rf"Graph ({name})", font_size=30, color=HIGHLIGHT),
                step("Opens upward" if a > 0 else "Opens downward", rf"$\Rightarrow {SIGN_TEXT['a'][a]}$", size=26),
                step(r"Vertex right of the $y$-axis", rf"$\Rightarrow ab < 0 \Rightarrow {SIGN_TEXT['b'][b]}$", size=26),
                step(r"Meets the $y$-axis " + ("above" if c > 0 else "below") + r" $O$",
                     rf"$\Rightarrow {SIGN_TEXT['c'][c]}$", size=26),
                step(r"Cuts the $x$-axis twice" if d > 0 else r"Does not meet the $x$-axis",
                     rf"$\Rightarrow {SIGN_TEXT['D'][d]}$", size=26),
                MathTex(SIGN_TEXT["abc"][abc] + r",\qquad " + SIGN_TEXT[r"\dfrac{abc}{D}"][abc_d],
                        font_size=32, color=HIGHLIGHT),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            fit_width(work, work_box.width).move_to(work_box, aligned_edge=UL)

            cue(name)
            first = [FadeOut(left)] if name == "p" else []
            self.play(Create(ring), Write(work[0]), *first, run_time=0.8)
            stop = self.CUES[next_cue[name]] - 0.6          # leave time to clear before the next cue
            per_line = (stop - self.renderer.time - 1.0 - 0.3) / 4
            for line in work[1:5]:
                self.play(Write(line), run_time=min(1.2, per_line))
                self.wait(max(per_line - 1.2, 0))
            self.play(Write(work[5]), run_time=1.0)
            wait_until(self, stop)
            self.play(FadeOut(work), FadeOut(ring), run_time=0.6)

        # Match each item of Column I with the graphs that satisfy it
        matches = VGroup()
        for item, (name, q, s) in zip(col_1, conditions):
            cue(name)
            if name == "A":
                self.play(FadeIn(left), run_time=0.5)
            hits = [g for g in graphs if signs[g][q] == s]
            rings = VGroup(*[SurroundingRectangle(cells[g], color=HIGHLIGHT, buff=0.1) for g in hits])
            match = MathTex(r"\rightarrow\ " + ",\\ ".join(f"({g})" for g in hits), font_size=34, color=HIGHLIGHT)
            match.next_to(item, RIGHT, buff=0.3)
            matches.add(match)
            self.play(Indicate(item, color=HIGHLIGHT), Create(rings), run_time=0.8)
            self.play(Write(match), run_time=0.8)
            self.wait(0.8)
            self.play(FadeOut(rings), run_time=0.6)
        self.play(Create(SurroundingRectangle(VGroup(col_1, matches), color=HIGHLIGHT, buff=0.2)), run_time=0.8)
        cue("end")

        # Outro, as in the first video (the voiceover's "Thank you" starts with the writing)
        self.play(*[FadeOut(m) for m in self.mobjects])
        thankyou = Text("Thank You!", font_size=60, gradient=(BLUE, GREEN))
        self.play(Write(thankyou), run_time=2)
        self.wait(3)
