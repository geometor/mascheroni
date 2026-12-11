"""Unit tests for exact symbolic ``geometor.model`` compass-only constructions."""

from __future__ import annotations

import pytest
import sympy as sp
from geometor.model import Model, orientation, quadrance, zero_test

from geometor.mascheroni.constructions import (
    prop_001_equilateral,
    prop_064_double_segment,
    prop_066_bisect_segment,
    prop_068_trisect_segment,
    prop_080_parallel_point,
    prop_093_fourth_proportional,
    prop_110_line_circle_intersection,
    prop_143_napoleon_center,
)


def _assert_no_floats(model: Model) -> None:
    """Assert every registered point in ``model`` is purely symbolic (zero ``sp.Float``)."""
    for pt in model.points:
        assert not pt.x.has(sp.Float), f"Float found in x={pt.x}"
        assert not pt.y.has(sp.Float), f"Float found in y={pt.y}"


def test_prop_001_equilateral_exact() -> None:
    """Verify Book I § 1 constructs equilateral vertices strictly over Q(sqrt(3))."""
    m = Model("M.I.1", auto_intersect=False, enable_logging=False)
    pt_a = m.given_point(0, 0, ID="A")
    pt_e = m.given_point(2, 0, ID="E")
    pt_d, pt_d_low = prop_001_equilateral(m, pt_a, pt_e)

    _assert_no_floats(m)
    q_ae = quadrance(pt_a, pt_e)
    assert zero_test(quadrance(pt_a, pt_d) - q_ae)
    assert zero_test(quadrance(pt_e, pt_d) - q_ae)
    assert zero_test(quadrance(pt_a, pt_d_low) - q_ae)


def test_prop_064_and_066_bisect_exact() -> None:
    """Verify Book III §§ 64 & 66 Sol. V double and bisect AB with pure collapsing compass."""
    m = Model("M.III.66", auto_intersect=False, enable_logging=False)
    pt_a = m.given_point(0, 0, ID="A")
    pt_b = m.given_point(6, 0, ID="B")
    _, _, pt_e = prop_064_double_segment(m, pt_a, pt_b)

    assert zero_test(pt_e.x + 6) and zero_test(pt_e.y)

    pt_m = prop_066_bisect_segment(m, pt_a, pt_b)
    _assert_no_floats(m)
    assert zero_test(pt_m.x - 3) and zero_test(pt_m.y)
    assert zero_test(quadrance(pt_a, pt_m) - sp.Rational(1, 4) * quadrance(pt_a, pt_b))


def test_prop_068_trisect_exact() -> None:
    """Verify Book III § 68 trisects arbitrary oblique segment AB with pure collapsing compass."""
    m = Model("M.III.68", auto_intersect=False, enable_logging=False)
    pt_a = m.given_point(0, 0, ID="A")
    pt_b = m.given_point(3, 6, ID="B")
    pt_t, pt_t_small = prop_068_trisect_segment(m, pt_a, pt_b)

    _assert_no_floats(m)
    assert orientation(pt_a, pt_b, pt_t) == 0
    assert orientation(pt_a, pt_b, pt_t_small) == 0
    q_ab = quadrance(pt_a, pt_b)
    assert zero_test(quadrance(pt_a, pt_t) - sp.Rational(1, 9) * q_ab)
    assert zero_test(quadrance(pt_t, pt_t_small) - sp.Rational(1, 9) * q_ab)
    assert zero_test(quadrance(pt_t_small, pt_b) - sp.Rational(1, 9) * q_ab)


def test_prop_080_parallel_point_exact() -> None:
    """Verify Book IV § 80 produces CD || AB with CD = AB."""
    m = Model("M.IV.80", auto_intersect=False, enable_logging=False)
    pt_a = m.given_point(0, 0, ID="A")
    pt_b = m.given_point(4, 1, ID="B")
    pt_c = m.given_point(1, 3, ID="C")
    pt_d = prop_080_parallel_point(m, pt_a, pt_b, pt_c)

    _assert_no_floats(m)
    # Vector AB == Vector CD
    assert zero_test((pt_d.x - pt_c.x) - (pt_b.x - pt_a.x))
    assert zero_test((pt_d.y - pt_c.y) - (pt_b.y - pt_a.y))


def test_prop_093_fourth_proportional_exact() -> None:
    """Verify Book V § 93 constructs chord DE = (b / a) · AP on concentric circle."""
    m = Model("M.V.93", auto_intersect=False, enable_logging=False)
    pt_o = m.given_point(0, 0, ID="O")
    pt_a = m.given_point(5, 0, ID="A")
    pt_b = m.given_point(8, 0, ID="B")
    pt_p = m.given_point(3, 4, ID="P")  # |OP| = 5 = |OA|, |AP| = sqrt(20)
    pt_d, pt_e = prop_093_fourth_proportional(m, pt_o, pt_a, pt_b, pt_p)

    _assert_no_floats(m)
    # Quadrance ratio Q(DE) / Q(AP) == Q(OB) / Q(OA) = 64 / 25
    assert zero_test(
        quadrance(pt_d, pt_e) * quadrance(pt_o, pt_a)
        - quadrance(pt_a, pt_p) * quadrance(pt_o, pt_b)
    )


def test_prop_110_line_circle_intersection_exact() -> None:
    """Verify Book VII § 110 finds exact intersections of line AB and circle (O, R)."""
    m = Model("M.VII.110", auto_intersect=False, enable_logging=False)
    pt_a = m.given_point(-3, 2, ID="A")
    pt_b = m.given_point(5, 2, ID="B")
    pt_o = m.given_point(0, 0, ID="O")
    pt_r = m.given_point(4, 0, ID="R")  # circle x^2 + y^2 = 16, line y = 2 -> x = +- sqrt(12)
    hits = prop_110_line_circle_intersection(m, pt_a, pt_b, pt_o, pt_r)

    _assert_no_floats(m)
    assert len(hits) == 2
    for pt in hits:
        assert zero_test(pt.y - 2)
        assert zero_test(pt.x**2 - 12)


@pytest.mark.parametrize(
    ("cx", "cy", "bx", "by", "px", "py"),
    [
        (0, 0, -5, 0, 0, 5),      # r = 5*sqrt(2) with R = 5
        (2, -1, 7, -1, 5, 3),     # rational 3-4-5 rotated: |BC| = sqrt(20), R = 5
    ],
)
def test_prop_143_napoleon_center_exact(
    cx: int, cy: int, bx: int, by: int, px: int, py: int
) -> None:
    """Verify Book X § 143 recovers unknown circle center with 6 pure collapsing circles."""
    m = Model("M.X.143", auto_intersect=False, enable_logging=False)
    # Build given circle symbolically without revealing center label as target
    pt_o_true = m.given_point(cx, cy, ID="O_given")
    pt_b = m.given_point(bx, by, ID="B")
    circle_0 = m.construct_circle(pt_o_true, pt_b, ID="( circle_0 )", guide=True)
    pt_c = m.given_point(px, py, ID="C")

    pt_o_found = prop_143_napoleon_center(m, circle_0, pt_b, pt_c)
    _assert_no_floats(m)
    assert zero_test(pt_o_found.x - cx)
    assert zero_test(pt_o_found.y - cy)
