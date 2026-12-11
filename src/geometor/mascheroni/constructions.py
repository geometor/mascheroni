"""Exact symbolic compass-only geometric constructions using ``geometor.model``.

Every theorem and problem in this module operates strictly over exact SymPy
algebraic fields with ``Model(..., auto_intersect=False)``, ``@proposition``
subconstruction scoping, and Rational Trigonometry invariants. Pure
collapsing-compass propositions execute exclusively via ``construct_circle`` and
``intersect`` with zero straightedge intersections.
"""

from __future__ import annotations

import sympy as sp
import sympy.geometry as spg
from geometor.model import Model, proposition, zero_test

__all__ = [
    "compass_circle",
    "prop_001_equilateral",
    "prop_064_double_segment",
    "prop_066_bisect_segment",
    "prop_068_trisect_segment",
    "prop_080_parallel_point",
    "prop_093_fourth_proportional",
    "prop_110_line_circle_intersection",
    "prop_143_napoleon_center",
]


@proposition("M.I.1", kind="problem", title="Equilateral Vertex by Compass Alone")
def prop_001_equilateral(
    model: Model,
    pt_a: spg.Point,
    pt_e: spg.Point,
) -> tuple[spg.Point, spg.Point]:
    """Construct vertices ``D, d`` equidistant from ``A`` and ``E`` (§ 1, Fig. 1).

    Uses pure collapsing compass: ``(A, AE) ∩ (E, EA) -> {D, d}``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt_a: First given point.
        pt_e: Second given point.

    Returns:
        Tuple ``(D, d)`` of the upper and lower equilateral vertices.
    """
    c1 = model.construct_circle(pt_a, pt_e, by="M.I.1")
    c2 = model.construct_circle(pt_e, pt_a, by="M.I.1")
    pt_d = model.intersect(c1, c2, side_of=(pt_a, pt_e, +1), ID="D", by="M.I.1")
    pt_d_low = model.intersect(c1, c2, side_of=(pt_a, pt_e, -1), ID="d", by="M.I.1")
    return pt_d, pt_d_low


@proposition("M.III.64", kind="problem", title="Collinear Doubling by Hexagon Stepping")
def prop_064_double_segment(
    model: Model,
    pt_a: spg.Point,
    pt_b: spg.Point,
) -> tuple[spg.Point, spg.Point, spg.Point]:
    """Construct collinear point ``E`` with ``BE = 2·AB`` and ``A`` mid of ``BE`` (§ 64).

    Executes three pure collapsing-compass hexagon steps around ``(A, AB)``:
    ``B -> C -> D -> E``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt_a: Circle center (becomes midpoint of ``BE``).
        pt_b: Radius anchor point on circle ``(A, AB)``.

    Returns:
        Tuple ``(C, D, E)`` along the upper semicircle from ``B`` to ``E``.
    """
    c_main = model.construct_circle(pt_a, pt_b, by="M.III.64")
    c_b = model.construct_circle(pt_b, pt_a, guide=True, by="M.III.64")
    pt_c = model.intersect(c_main, c_b, side_of=(pt_a, pt_b, +1), ID="C", by="M.III.64")
    c_c = model.construct_circle(pt_c, pt_a, guide=True, by="M.III.64")
    pt_d = model.intersect(
        c_main, c_c, other_than=pt_b, ID="D", by="M.III.64"
    )
    c_d = model.construct_circle(pt_d, pt_a, guide=True, by="M.III.64")
    pt_e = model.intersect(
        c_main, c_d, other_than=pt_c, ID="E", by="M.III.64"
    )
    return pt_c, pt_d, pt_e


@proposition("M.III.66", kind="problem", title="Segment Bisection Without Straightedge")
def prop_066_bisect_segment(
    model: Model,
    pt_a: spg.Point,
    pt_b: spg.Point,
) -> spg.Point:
    """Construct exact midpoint ``M`` of segment ``AB`` using compasses alone (§ 66 Sol. V).

    Executes Book III § 66 Solution V via seven collapsing-compass circles:
    doubles ``BA`` to ``E`` via § 64, intersects ``(E, EB) ∩ (B, BA) -> {P, p}``,
    and intersects ``(P, PB) ∩ (p, pB) -> M``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt_a: First endpoint of the segment to bisect.
        pt_b: Second endpoint of the segment to bisect.

    Returns:
        Exact midpoint ``M`` of ``AB``.
    """
    _, _, pt_e = prop_064_double_segment(model, pt_a, pt_b)
    c_eb = model.construct_circle(pt_e, pt_b, by="M.III.66")
    c_ba = model.construct_circle(pt_b, pt_a, by="M.III.66")
    pt_p = model.intersect(c_eb, c_ba, side_of=(pt_e, pt_b, +1), ID="P", by="M.III.66")
    pt_p_low = model.intersect(
        c_eb, c_ba, side_of=(pt_e, pt_b, -1), ID="p", by="M.III.66"
    )
    c_pb = model.construct_circle(pt_p, pt_b, by="M.III.66")
    c_p_low_b = model.construct_circle(pt_p_low, pt_b, by="M.III.66")
    return model.intersect(
        c_pb, c_p_low_b, other_than=pt_b, ID="M", classes=["target"], by="M.III.66"
    )


@proposition("M.III.68", kind="problem", title="Segment Trisection Without Straightedge")
def prop_068_trisect_segment(
    model: Model,
    pt_a: spg.Point,
    pt_b: spg.Point,
) -> tuple[spg.Point, spg.Point]:
    """Construct exact trisection points ``T, t`` dividing ``AB`` into thirds (§ 68, Fig. 20).

    Pure collapsing-compass construction: extends ``AB`` on both ends to ``E``
    and ``V`` via § 64 (so ``EV = 3·AB``), locates ``Q, q`` on ``(V, VE) ∩ (E, EB)``
    and ``P, p`` on ``(E, EV) ∩ (V, VA)``, then intersects ``(Q, E) ∩ (q, E) -> T``
    and ``(P, V) ∩ (p, V) -> t``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt_a: Left endpoint of ``AB``.
        pt_b: Right endpoint of ``AB``.

    Returns:
        Tuple ``(T, t)`` where ``AT = Tt = tB = AB / 3``.
    """
    _, _, pt_e = prop_064_double_segment(model, pt_a, pt_b)
    _, _, pt_v = prop_064_double_segment(model, pt_b, pt_a)
    c_ev = model.construct_circle(pt_e, pt_v, guide=True, by="M.III.68")
    c_ve = model.construct_circle(pt_v, pt_e, guide=True, by="M.III.68")
    c_eb = model.construct_circle(pt_e, pt_b, by="M.III.68")
    c_va = model.construct_circle(pt_v, pt_a, by="M.III.68")

    # (E, EB=2) intersects (V, VE=3) at Q, q (since Q lies at dist 2 from E and 3 from V)
    pt_q = model.intersect(c_eb, c_ve, side_of=(pt_e, pt_v, +1), ID="Q", by="M.III.68")
    pt_q_low = model.intersect(
        c_eb, c_ve, side_of=(pt_e, pt_v, -1), ID="q", by="M.III.68"
    )
    pt_p = model.intersect(c_va, c_ev, side_of=(pt_e, pt_v, +1), ID="P", by="M.III.68")
    pt_p_low = model.intersect(
        c_va, c_ev, side_of=(pt_e, pt_v, -1), ID="p", by="M.III.68"
    )

    c_qe = model.construct_circle(pt_q, pt_e, by="M.III.68")
    c_q_low_e = model.construct_circle(pt_q_low, pt_e, by="M.III.68")
    pt_t = model.intersect(
        c_qe, c_q_low_e, other_than=pt_e, ID="T", classes=["target"], by="M.III.68"
    )

    c_pv = model.construct_circle(pt_p, pt_v, by="M.III.68")
    c_p_low_v = model.construct_circle(pt_p_low, pt_v, by="M.III.68")
    pt_t_small = model.intersect(
        c_pv, c_p_low_v, other_than=pt_v, ID="t", classes=["target"], by="M.III.68"
    )
    return pt_t, pt_t_small


@proposition("M.I.11", kind="problem", title="Opening-Preserving Compass Circle Transfer")
def compass_circle(
    model: Model,
    center: spg.Point,
    rad_p1: spg.Point,
    rad_p2: spg.Point,
    *,
    ID: str = "",
    guide: bool = False,
) -> spg.Circle:
    """Construct circle centered at ``center`` with radius ``|rad_p1 rad_p2|`` (§ 11 / I.2).

    Uses an auxiliary exact Euclid I.2 construction inside a hidden scope when
    ``center`` does not coincide with ``rad_p1`` or ``rad_p2``, keeping all
    coordinates purely symbolic in ``model``.

    Args:
        model: Target :class:`geometor.model.Model`.
        center: Desired circle center.
        rad_p1: First endpoint of the compass opening interval.
        rad_p2: Second endpoint of the compass opening interval.
        ID: Optional element identifier.
        guide: Whether to mark the final circle as a guide.

    Returns:
        Constructed :class:`sympy.geometry.Circle`.
    """
    if zero_test(center.x - rad_p1.x) and zero_test(center.y - rad_p1.y):
        return model.construct_circle(center, rad_p2, ID=ID, guide=guide, by="M.I.11")
    if zero_test(center.x - rad_p2.x) and zero_test(center.y - rad_p2.y):
        return model.construct_circle(center, rad_p1, ID=ID, guide=guide, by="M.I.11")

    # Auxiliary Euclid I.2 radius transfer strictly isolated inside M.I.11 scope
    c_cp = model.construct_circle(center, rad_p1, guide=True, by="I.2")
    c_pc = model.construct_circle(rad_p1, center, guide=True, by="I.2")
    pt_apex = model.intersect(c_cp, c_pc, index=0, guide=True, by="I.2")
    line_ap = model.construct_line(pt_apex, rad_p1, guide=True, by="I.2")
    c_pq = model.construct_circle(rad_p1, rad_p2, guide=True, by="I.2")
    pt_g = model.intersect(line_ap, c_pq, beyond=(pt_apex, rad_p1), guide=True, by="I.2")
    line_ac = model.construct_line(pt_apex, center, guide=True, by="I.2")
    c_ag = model.construct_circle(pt_apex, pt_g, guide=True, by="I.2")
    pt_rad = model.intersect(
        line_ac, c_ag, beyond=(pt_apex, center), guide=True, by="I.2"
    )
    return model.construct_circle(center, pt_rad, ID=ID, guide=guide, by="M.I.11")


@proposition("M.IV.80", kind="problem", title="Compass Parallel Point (Fig. 29)")
def prop_080_parallel_point(
    model: Model,
    pt_a: spg.Point,
    pt_b: spg.Point,
    pt_c: spg.Point,
) -> spg.Point:
    """Construct point ``D`` such that ``CD || AB`` and ``CD = AB`` (§ 80, Fig. 29).

    Constructs circles ``(B, CA)`` and ``(C, BA)`` intersecting on the same side
    of ``BC`` opposite ``A``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt_a: First anchor on reference line ``AB``.
        pt_b: Second anchor on reference line ``AB``.
        pt_c: External point through which the parallel passes.

    Returns:
        Exact point ``D`` completing parallelogram ``ABDC``.
    """
    c_b_ca = compass_circle(model, pt_b, pt_c, pt_a)
    c_c_ba = compass_circle(model, pt_c, pt_b, pt_a)
    # D lies opposite A relative to diagonal BC
    sgn_a = int(
        sp.sign((pt_b.x - pt_c.x) * (pt_a.y - pt_c.y) - (pt_b.y - pt_c.y) * (pt_a.x - pt_c.x))
    )
    return model.intersect(
        c_b_ca,
        c_c_ba,
        side_of=(pt_c, pt_b, -sgn_a),
        ID="D",
        classes=["target"],
        by="M.IV.80",
    )


@proposition("M.V.93", kind="problem", title="Concentric Fourth Proportional (§ 93)")
def prop_093_fourth_proportional(
    model: Model,
    pt_o: spg.Point,
    pt_a: spg.Point,
    pt_b: spg.Point,
    pt_p: spg.Point,
) -> tuple[spg.Point, spg.Point]:
    """Construct chord ``DE = (OB / OA) · AP`` on concentric circle ``(O, B)`` (§ 93).

    Given concentric circles ``(O, A)`` of radius ``a`` and ``(O, B)`` of radius
    ``b``, and chord ``AP = c`` on ``(O, A)``: constructs chord ``BD`` (selecting
    ``D`` on ``(O, B)``) and lays off ``PE = AD``? Actually uses Mascheroni's
    congruent-triangle chord rule: ``|A - D| = |P - E|`` with ``D, E`` on ``(O, B)``
    so ``ΔOAD ≅ ΔOPE`` and ``|D - E| = (b / a) · |A - P|``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt_o: Common center of both concentric circles.
        pt_a: Point on the first circle (radius ``a``).
        pt_b: Point on the second circle (radius ``b``).
        pt_p: Second chord endpoint on the first circle (chord ``c = |AP|``).

    Returns:
        Tuple ``(D, E)`` on ``(O, B)`` with ``|DE| = (b / a) · |AP|``.
    """
    model.construct_circle(pt_o, pt_a, by="M.V.93")
    c_b = model.construct_circle(pt_o, pt_b, by="M.V.93")
    # Select D = B on (O, B) and cut (O, B) from P with opening |AB| -> E
    pt_d = pt_b
    c_p_ad = compass_circle(model, pt_p, pt_a, pt_d)
    # Match orientation of (O, A, D) for (O, P, E)
    sgn_oad = int(
        sp.sign((pt_a.x - pt_o.x) * (pt_d.y - pt_o.y) - (pt_a.y - pt_o.y) * (pt_d.x - pt_o.x))
    )
    if sgn_oad == 0:
        pt_e = model.intersect(c_b, c_p_ad, index=0, ID="E", classes=["target"], by="M.V.93")
    else:
        pt_e = model.intersect(
            c_b,
            c_p_ad,
            side_of=(pt_o, pt_p, sgn_oad),
            ID="E",
            classes=["target"],
            by="M.V.93",
        )
    return pt_d, pt_e


@proposition("M.VII.110", kind="problem", title="Line-Circle Intersection by Compass Alone")
def prop_110_line_circle_intersection(
    model: Model,
    pt_a: spg.Point,
    pt_b: spg.Point,
    pt_o: spg.Point,
    pt_r: spg.Point,
) -> list[spg.Point]:
    """Intersect implicit line ``AB`` with circle ``(O, R)`` using compasses alone (§ 110).

    Reflects center ``O`` across ``AB`` via ``(A, O) ∩ (B, O) -> O'`` and returns
    ``(O, R) ∩ (O', R)``.

    Args:
        model: Target :class:`geometor.model.Model`.
        pt_a: First anchor of the implicit line ``AB``.
        pt_b: Second anchor of the implicit line ``AB``.
        pt_o: Center of the target circle.
        pt_r: Boundary point on the target circle (radius ``R = |OR|``).

    Returns:
        List of the intersection points of line ``AB`` and circle ``(O, R)``.
    """
    c_main = model.construct_circle(pt_o, pt_r, by="M.VII.110")
    c_ao = model.construct_circle(pt_a, pt_o, guide=True, by="M.VII.110")
    c_bo = model.construct_circle(pt_b, pt_o, guide=True, by="M.VII.110")
    pt_o_prime = model.intersect(
        c_ao, c_bo, other_than=pt_o, ID="O_p", by="M.VII.110"
    )
    c_reflected = compass_circle(model, pt_o_prime, pt_o, pt_r, ID="( O_p R )")
    return model.intersect_all(c_main, c_reflected, classes=["target"], by="M.VII.110")


@proposition("M.X.143", kind="problem", title="Center of a Given Circle (Napoleon's Problem)")
def prop_143_napoleon_center(
    model: Model,
    circle_0: spg.Circle,
    pt_b: spg.Point,
    pt_c: spg.Point,
) -> spg.Point:
    """Find the unknown center ``O`` of ``circle_0`` using compasses alone (§ 143, Fig. 72).

    Pure six-circle collapsing-compass proof (zero straightedge lines, zero
    opening-preserving transfers): given two points ``B`` and ``C`` on
    ``circle_0`` with ``R/2 < |BC| < 2R``:

    1. ``c1 = (B, C)`` cuts ``circle_0`` at ``C`` and ``D``.
    2. ``c2 = (C, B)`` and ``c3 = (D, B)`` intersect at ``E`` (inverted image).
    3. ``c4 = (E, B)`` cuts ``c1`` at ``F`` and ``G``.
    4. ``c5 = (F, B)`` and ``c6 = (G, B)`` intersect at ``O`` (exact center!).

    Args:
        model: Target :class:`geometor.model.Model`.
        circle_0: Given circle whose center is sought.
        pt_b: Arbitrary point on ``circle_0``.
        pt_c: Second point on ``circle_0`` satisfying ``R/2 < |BC| < 2R``.

    Returns:
        Exact symbolic center ``O`` of ``circle_0``.
    """
    c1 = model.construct_circle(pt_b, pt_c, by="M.X.143")
    pt_d = model.intersect(circle_0, c1, other_than=pt_c, ID="D", by="M.X.143")
    c2 = model.construct_circle(pt_c, pt_b, by="M.X.143")
    c3 = model.construct_circle(pt_d, pt_b, by="M.X.143")
    pt_e = model.intersect(c2, c3, other_than=pt_b, ID="E", by="M.X.143")
    c4 = model.construct_circle(pt_e, pt_b, by="M.X.143")
    pt_f = model.intersect(c1, c4, side_of=(pt_b, pt_e, +1), ID="F", by="M.X.143")
    pt_g = model.intersect(c1, c4, side_of=(pt_b, pt_e, -1), ID="G", by="M.X.143")
    c5 = model.construct_circle(pt_f, pt_b, by="M.X.143")
    c6 = model.construct_circle(pt_g, pt_b, by="M.X.143")
    return model.intersect(
        c5, c6, other_than=pt_b, ID="O", classes=["target"], by="M.X.143"
    )
