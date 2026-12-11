:order: 3
:layout: book
:title: § 67
:subtitle: Repeated Binary Subdivision
:nav_title: § 67
:breadcrumb_title: § 67
:folio: 0059
:folios: 0059, 0060, 0061
:page: 34
:tracks: English: index | Italian: it | Summary: summary | Notes: notes
:excerpt: Reusing a single collinear doubling axis, I bisect a distance repeatedly into halves, quarters, eighths, and any power of two with minimal compass strokes.

.. _mascheroni-03-book-03-03-sec-67-binary-en:
.. _mascheroni-libro-3-sec-67-en:

====
§ 67
====

.. rubric:: *Libro Terzo · Suddivisione binaria (§ 67)*

.. enunciation::

   **67.** *Prob.* To continue subdividing into two equal parts by the simplest construction (fig. 18), :math:`AM` at :g:`N <0059.g1:N>`, :math:`AN` at :g:`O <0059.g1:O>`, etc., to infinity.

.. picture:: 0059.g1.svg
   :alt: Calibrated 5-layer vector diagram of Book III § 67 (Fig. 18): Continued binary halving M, N, O

*Sol. I.* Having described the semicircumference :math:`BCDE` with radius :math:`AB` (§ 64), and with the same radius and center :g:`B <0059.g1:B>` the indefinite arc :math:`P'CAp'`; with centers :g:`E <0059.g1:E>` and :g:`B <0059.g1:B>` and radius :g:`BE <0059.g1:/ B E />` the two arcs :math:`R'Q'P'Bp'q'r'`, :math:`PQRErqp`; with center :g:`E <0059.g1:E>` and radius :math:`EC` the arc :math:`PCp`;
if with centers :math:`P'` and :math:`p'` and radius :math:`AB` two arcs be described, they will intersect at :g:`M <0059.g1:M>` at the midpoint of :math:`AB` (Sol. V, § 66). If with the two centers :g:`P <0059.g1:P>` and :g:`p <0059.g1:p>` and radius :math:`PE` two arcs be described, they will also intersect at the same point :g:`M <0059.g1:M>` (Sol. III, § 66).

Now make :math:`AP' = BQ' = Bq' = q'N = Q'N` (§ 11). Point :g:`N <0059.g1:N>` will be at the midpoint of :math:`AM`.

Make :math:`AQ' = BR' = Br' = r'O = R'O`. Point :g:`O <0059.g1:O>` will be at the midpoint of :math:`AN`.

Continuing by the same method, :math:`AO` would be divided into two equal parts, etc., to infinity.

*Dem.* Imagine a straight line :math:`P'A`, which bisects the base :g:`BE <0059.g1:/ B E />` of triangle :math:`P'BE` (§ 12). We shall have :math:`(BP')^2 + (P'E)^2 = 2(AB)^2 + 2(AP')^2` (§ 26). Hence substituting the values of :math:`BP' = AB` and :math:`P'E = 2\,AB`, and subtracting :math:`2(AB)^2`, we obtain :math:`3(AB)^2 = 2(AP')^2`, and dividing by :math:`2`, :math:`(AP')^2 = (BQ')^2 = \frac{3}{2}(AB)^2`.
Then since :g:`N <0059.g1:N>` lies on straight line :g:`BE <0059.g1:/ B E />` (§ 13), the isosceles triangle :math:`Q'BN` will be similar to the isosceles triangle :math:`Q'BE` by the common angle at :g:`B <0059.g1:B>` (:just:`[I.5] <euclid:i.5>` and :just:`[32] <euclid:i.32>`; :just:`[VI.4] <euclid:vi.4>`). Hence :math:`(BQ')^2 = BN \cdot BE` (:just:`[VI.17] <euclid:vi.17>`). Comparing the two values of :math:`(BQ')^2`, we have :math:`\frac{3}{2}(AB)^2 = BN \cdot BE = 2\,BN \cdot AB`, and dividing by :math:`2\,AB`, we obtain :math:`\frac{3}{4}AB = BN`. Therefore :math:`AN = \frac{1}{4}AB`.

Likewise we shall have :math:`(BQ')^2 + (Q'E)^2 = 2(AB)^2 + 2(AQ')^2` (§ 26), hence :math:`\frac{3}{2}(AB)^2 + 4(AB)^2 = 2(AB)^2 + 2(AQ')^2`, and reducing, :math:`\frac{7}{4}(AB)^2 = (AQ')^2 = (BR')^2`. But :math:`(BR')^2 = BO \cdot BE = 2\,AB \cdot BO`. Therefore :math:`\frac{7}{4}(AB)^2 = 2\,AB \cdot BO`, and hence :math:`\frac{7}{8}AB = BO`; and :math:`AO = \frac{1}{8}AB`; etc.

*Sol. II.* Make :math:`AP = EQ = Eq = qN = QN`. Point :g:`N <0059.g1:N>` will be at the midpoint of :math:`AM`. Make :math:`AQ = ER = Er = rO = RO`. Point :g:`O <0059.g1:O>` will be at the midpoint of :math:`AN`. Continuing by the same method, :math:`AO` would be bisected, and so on to infinity.

*Dem.* Since we have (§ 26) :math:`(PE)^2 + (PB)^2 = 2(AB)^2 + 2(AP)^2`, and substituting the values :math:`(PE)^2 = (CE)^2 = 3(AB)^2` (:just:`[XIII.12] <euclid:xiii.12>`) (§ 2), and :math:`(PB)^2 = (BE)^2 = 4(AB)^2`, we get :math:`7(AB)^2 = 2(AB)^2 + 2(AP)^2`. Hence taking away :math:`2(AB)^2` and dividing by :math:`2`, we obtain :math:`\frac{5}{2}(AB)^2 = (AP)^2 = (EQ)^2`.
But :math:`(EQ)^2 = EN \cdot EB` because of the similar isosceles triangles :math:`EQN, EQB` (§ 13) (:just:`[I.5] <euclid:i.5>` and :just:`[32] <euclid:i.32>`; :just:`[VI.4] <euclid:vi.4>` and :just:`[17] <euclid:vi.17>`). Therefore :math:`\frac{5}{2}(AB)^2 = EN \cdot EB = 2\,EN \cdot AB`; and dividing by :math:`2\,AB` gives :math:`\frac{5}{4}AB = EN`; and :math:`AN = \frac{1}{4}AB`.
Reasoning by the same method, we shall have :math:`(QE)^2 + (QB)^2 = 2(AB)^2 + 2(AQ)^2`. Hence :math:`\frac{5}{2}(AB)^2 + 4(AB)^2 = 2(AB)^2 + 2(AQ)^2`. Hence also :math:`\frac{9}{4}(AB)^2 = (AQ)^2 = (ER)^2 = EO \cdot EB = 2\,AB \cdot EO`. Therefore dividing by :math:`2\,AB`, we obtain :math:`\frac{9}{8}AB = EO`; and :math:`AO = \frac{1}{8}AB`; etc.

*Sol. III.* With center :g:`A <0060.g1:A>` and radius :math:`AB` having described the semicircumference :math:`BCDE` (§ 64) (fig. 19), with the same radius :math:`AB` and centers :g:`B <0060.g1:B>` and :g:`E <0060.g1:E>` having described the indefinite arcs :math:`CP, Dp`, and with the same centers :g:`B <0060.g1:B>` and :g:`E <0060.g1:E>` and radius :g:`BE <0060.g1:/ B E />` the arcs :math:`Epqr, BPQR`, point :g:`M <0060.g1:M>` can be found by making :math:`PM = PB` and :math:`EM = Pp` (Sol. II, § 66).

.. picture:: 0060.g1.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book III § 67 (Fig. 19): Binary Subdivision of a Segment

Now make :math:`AP = BQ = QN = Eq`. Make also :math:`Qq = EN`. Point :g:`N <0060.g1:N>` will be at the midpoint of :g:`AM <0060.g1:/ M A />`. Likewise make :math:`AQ = BR = RO = Er`. Make also :math:`Rr = EO`. Point :g:`O <0060.g1:O>` will be at the midpoint of :math:`AN`. Etc.

*Dem.* Making the due substitutions in Fig. 5 (§ 23), we shall have :math:`Qq \cdot BE = (BE)^2 - (BQ)^2`. But :math:`BE = 2\,AB`; and :math:`(BQ)^2 = \frac{3}{2}(AB)^2` (see the demonstration of Sol. I). Therefore :math:`2\,Qq \cdot AB = 4(AB)^2 - \frac{3}{2}(AB)^2`, and dividing by :math:`2\,AB` and reducing, we have :math:`Qq = \frac{5}{4}AB`.
Therefore also :math:`EN = \frac{5}{4}AB`. Hence, :math:`AB` being the same in both Figures 18 and 19, the sides of the two triangles :math:`Q'NE` (Fig. 18) and :math:`QNE` (Fig. 19) will also be the same. Thus superposing the three points :math:`B, Q, E` of Fig. 19 upon the three :math:`B, Q', E` of 18, the points :g:`N <0060.g1:N>` of the two Figures will also coincide. Therefore etc.

Likewise making the due substitutions in Fig. 5 (§ 23), we have :math:`Rr \cdot BE = (BE)^2 - (BR)^2`. But :math:`(BR)^2 = \frac{7}{4}(AB)^2` (Dem. of Sol. I); therefore :math:`Rr \cdot BE = (BE)^2 - \frac{7}{4}(AB)^2`. Or substituting :math:`2\,AB` for :g:`BE <0060.g1:/ B E />`: :math:`2\,AB \cdot Rr = 4(AB)^2 - \frac{7}{4}(AB)^2`. Dividing by :math:`2\,AB` and reducing gives :math:`Rr = \frac{9}{8}AB = OE`.
Therefore, the points :math:`E, R, B` of this Fig. 19 coinciding with the points :math:`E, R', B` of Fig. 18, and here :math:`RO` and :math:`EO` being respectively equal to :math:`R'O, EO` of Fig. 18, point :g:`O <0060.g1:O>` will also coincide. Hence :g:`O <0060.g1:O>` will be at the midpoint of :math:`AN`. In the same manner it would be demonstrated thereafter to infinity.

Other ways of finding the same points could be used; but we shall pass to other divisions of :math:`AB` into a different number of parts.

.. toctree::
   :hidden:

   it
   summary
   notes
