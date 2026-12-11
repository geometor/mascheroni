:order: 4
:layout: book
:title: §§ 23–26
:subtitle: Parallelograms & Apollonius's Median Theorem
:nav_title: §§ 23–26
:breadcrumb_title: §§ 23–26
:folio: 0046
:folios: 0046, 0047
:page: 17
:tracks: English: index | Italian: it | Summary: summary | Notes: notes
:excerpt: I prove the symmetric trapezoid product law (§ 23), the parallelogram diagonal identity (§ 25), and the median square-sum theorem (§ 26) needed throughout our demonstrations.

.. _mascheroni-01-book-01-04-sec-23-parallelograms-en:

========
§§ 23–26
========

.. rubric:: *Libro Primo · Parallelogrammi e mediana (§§ 23–26)*

.. enunciation::

   **23.** *Lemma.* If :math:`AB = AC = BD`, and :math:`AD = BC`; then (fig. 5) :math:`DC \cdot AB = (AB)^2 - (AD)^2`.

*Dem.* The two triangles :math:`ADB`, :math:`ACB`, having their sides respectively equal, will be equal (:just:`[I.8] <euclid:i.8>` and :just:`[26] <euclid:i.26>`).
Being moreover both placed upon the same base :math:`AB`, they will lie between the same parallels :math:`DC`, :math:`AB` (:just:`[I.39] <euclid:i.39>`). If therefore upon :math:`BA` we take :math:`BE = DC`, :math:`DE` will be equal and parallel to :math:`BC` (:just:`[I.33] <euclid:i.33>`), and equal also to :math:`DA`.
Hence the two isosceles triangles :math:`BDA`, :math:`DAE`, which have a common angle at :math:`A`, will be similar (:just:`[I.5] <euclid:i.5>` and :just:`[32] <euclid:i.32>`, and :just:`[VI.4] <euclid:vi.4>`), and :math:`AB : AD :: AD : AE`; therefore :math:`AB \cdot AE = (AD)^2` (:just:`[VI.17] <euclid:vi.17>`). We have moreover :math:`AB \cdot AE + AB \cdot BE = (AB)^2` (:just:`[II.2] <euclid:ii.2>`).
Hence substituting :math:`(AD)^2` for :math:`AB \cdot AE`, and :math:`DC` for :math:`BE`, we have :math:`(AD)^2 + AB \cdot DC = (AB)^2`. And subtracting :math:`(AD)^2`, we shall have :math:`DC \cdot AB = (AB)^2 - (AD)^2`.

.. enunciation::

   **24.** *Lemma.* If in the circle :math:`B\mu G` with radius :math:`AB` we erect at the center :math:`A` the perpendicular :math:`Ae` equal to the chord :math:`BG` of the arc :math:`B\mu G`; and with center :math:`e` and radius :math:`AB` we describe an arc cutting the circumference at :math:`\mu`; the arc :math:`B\mu` will be equal to half of the arc :math:`B\mu G`.

.. picture:: 0046.g2.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book I § 23 (Fig. 6): Arc Locus and Parallelogram Relation

*Dem.* By the equality of the sides of the two triangles :math:`ABG`, :math:`A\mu e` (fig. 6), angle :math:`GAB = A\mu e` (:just:`[I.8] <euclid:i.8>`). Let angle :math:`A\mu e` be bisected by the straight line :math:`\mu M`; since triangle :math:`\mu eA` is isosceles, angle :math:`\mu eM = \mu AM`; hence in the two triangles :math:`\mu eM`, :math:`\mu AM`, the other two angles being equal to each other, :math:`\mu Me = \mu MA` also (:just:`[I.32, Coroll.] <euclid:i.32>`);
therefore :math:`\mu M` is perpendicular to :g:`Ae <0046.g2:/ A e />` (:just:`[I.13] <euclid:i.13>`), and hence parallel to :g:`AB <0046.g2:/ A B />` (:just:`[I.29] <euclid:i.29>`), and angle :math:`M\mu A = \mu AB` (:just:`[I.27] <euclid:i.27>`); therefore :math:`\mu AB` will be half of angle :math:`GAB`, and hence also arc :math:`B\mu` half of arc :math:`B\mu G`.

**25.** If in the parallelogram :math:`ABMN` the diagonal :g:`MA <0046.g2:/ A M />` be equal to the opposite sides :math:`MB`, :math:`AN`; the square on the other diagonal :math:`BN` will be equal to the square on the first increased by the two squares on the other two sides.

.. picture:: 0047.g1.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book I § 25 (Fig. 7): Parallelogram BMNA and Projections

*Dem.* Let :math:`AB` be bisected at :g:`m <0047.g1:m>` (fig. 7) by the perpendicular :g:`Mm <0047.g1:/ M m />` (:just:`[I.10] <euclid:i.10>`, :just:`[11] <euclid:i.11>`), and upon :math:`BA` produced let :math:`An = Bm` be taken; then :math:`mn = BA = MN`; and hence :math:`MNnm` is a parallelogram (:just:`[I.33] <euclid:i.33>`), and angle :math:`NnB` will be right (:just:`[I.27] <euclid:i.27>`).
Therefore :math:`(BN)^2 = (AB)^2 + (AN)^2 + 2AB \cdot An` (:just:`[II.12] <euclid:ii.12>`). But :math:`An = \frac{1}{2} AB`. Therefore :math:`(NB)^2 = (AN)^2 + 2(AB)^2 = (AN)^2 + (AB)^2 + (MN)^2`.

**26.** If in any triangle :math:`BPE` the base :g:`BE <0047.g2:/ B E />` be cut into two equal parts at :g:`A <0047.g2:A>`, and from the opposite angle :g:`P <0047.g2:P>` the straight line :g:`PA <0047.g2:/ P A />` be drawn (fig. 8); the sum of the squares on the sides :g:`BP <0047.g2:/ P B />` and :g:`PE <0047.g2:/ P E />` will be equal to the sum of the equal squares on the two segments, increased by twice the square on :g:`AP <0047.g2:/ P A />`.

.. picture:: 0047.g2.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book I § 26 (Fig. 8): Triangle Metric Relation about Altitude PR

*Dem.* For if the perpendicular :g:`PR <0047.g2:/ P R />` be dropped upon the base :g:`BE <0047.g2:/ B E />`, :math:`(BP)^2 = (BA)^2 + (AP)^2 + 2BA \cdot AR` (:just:`[II.12] <euclid:ii.12>`). Likewise :math:`(PE)^2 = (AE)^2 + (AP)^2 - 2AE \cdot AR` (:just:`[II.13] <euclid:ii.13>`).
Taking therefore the sum of the values of the two squares :math:`(BP)^2` and :math:`(PE)^2`, since :math:`BA = AE`, we shall have :math:`(BP)^2 + (PE)^2 = (BA)^2 + (AE)^2 + 2(AP)^2 = 2(AB)^2 + 2(AP)^2`.

.. toctree::
   :hidden:

   it
   summary
   notes
