from manim import *

class EuclideanDistanceFormula(Scene):
    def construct(self):

        # ----------------------------
        # Title
        # ----------------------------
        title = Text(
            "Euclidean Distance Formula",
            font_size=42
        )
        title.move_to([-3.2, 3.1, 0])

        self.play(Write(title))

        # ----------------------------
        # Coordinate Plane
        # ----------------------------
        plane = NumberPlane(
            x_range=[-1, 6, 1],
            y_range=[-2, 5, 1],
            x_length=7,
            y_length=5,
            background_line_style={
                "stroke_opacity": 0.4
            }
        )

        plane.move_to(LEFT * 2 + UP * 0.3)

        self.play(Create(plane))

        # ----------------------------
        # Points
        # ----------------------------
        dot1 = Dot(
            plane.c2p(0, 0),
            color=BLUE
        )

        dot2 = Dot(
            plane.c2p(4, 3),
            color=RED
        )

        label1 = MathTex("(x_1,y_1)")
        label1.move_to(
            plane.c2p(-0.3, -0.8)
        )

        label2 = MathTex("(x_2,y_2)")
        label2.move_to(
            plane.c2p(4.7, 3.4)
        )

        self.play(
            FadeIn(dot1),
            FadeIn(dot2)
        )

        self.play(
            Write(label1),
            Write(label2)
        )

        # ----------------------------
        # Triangle Sides
        # ----------------------------
        horizontal = Line(
            plane.c2p(0, 0),
            plane.c2p(4, 0),
            color=GREEN
        )

        vertical = Line(
            plane.c2p(4, 0),
            plane.c2p(4, 3),
            color=YELLOW
        )

        hypotenuse = Line(
            plane.c2p(0, 0),
            plane.c2p(4, 3),
            color=WHITE,
            stroke_width=6
        )

        self.play(Create(horizontal))
        self.play(Create(vertical))

        # ----------------------------
        # Side Labels
        # ----------------------------
        dx = MathTex("x_2-x_1")
        dx.move_to(
            plane.c2p(2, -0.5)
        )

        dy = MathTex("y_2-y_1")
        dy.move_to(
            plane.c2p(4.8, 1.5)
        )

        self.play(
            Write(dx),
            Write(dy)
        )

        # ----------------------------
        # Hypotenuse
        # ----------------------------
        self.play(Create(hypotenuse))

        d_label = MathTex("d")
        d_label.move_to(
            plane.c2p(2.1, 1.9)
        )

        self.play(Write(d_label))

        self.wait(1)

        # ----------------------------
        # Pythagoras Formula
        # ----------------------------
        pythagoras = MathTex(
            "d^2",
            "=",
            "(x_2-x_1)^2",
            "+",
            "(y_2-y_1)^2"
        )

        pythagoras.scale(0.9)
        pythagoras.move_to([0, -2.7, 0])

        self.play(
            Write(pythagoras)
        )

        self.wait(1)

        # ----------------------------
        # Final Distance Formula
        # ----------------------------
        final_formula = MathTex(
            "d=",
            "\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}"
        )

        final_formula.scale(1.05)
        final_formula.move_to([0, -2.0, 0])

        self.play(
            TransformFromCopy(
                pythagoras,
                final_formula
            )
        )

        self.wait(3)
