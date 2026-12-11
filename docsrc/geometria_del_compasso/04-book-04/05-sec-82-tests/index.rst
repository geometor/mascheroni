:order: 5
:layout: book
:title: §§ 82–85
:subtitle: Collinearity, Right-Angle & Parallel Tests
:nav_title: §§ 82–85
:breadcrumb_title: §§ 82–85
:folio: 0069
:folios: 0069, 0070, 0071
:page: 44
:tracks: English: index | Italian: it | Summary: summary | Notes: notes
:excerpt: I show how to test with the compass alone whether three points are collinear (§ 82), form a right angle (§ 83), or determine perpendicular (§ 84) and parallel (§ 85) lines.

.. _mascheroni-04-book-04-05-sec-82-tests-en:

========
§§ 82–85
========

.. rubric:: *Libro Quarto · Esami di posizione (§§ 82–85)*

.. enunciation::

   **82.** *Prob.* To examine whether the three points :math:`A, B, C` lie in a straight line (fig. 31).

.. picture:: 0069.g2.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book IV § 82 (Fig. 31): Collinearity Test by Compass

*Sol.* With centers :g:`A <0069.g2:A>` and :g:`C <0069.g2:C>` and an arbitrary radius, for instance :g:`AC <0069.g2:/ A C />`, mark two arcs intersecting at :g:`D <0069.g2:D>` and :g:`E <0069.g2:E>`. Observe whether :math:`DB = ED`. If so, the three points :math:`A, B, C` are in a straight line; otherwise not.

*Dem.* If :math:`DB = EB` as well, then angle :math:`DAB = EAB = \frac{1}{2} DAE` (:just:`[I.8] <euclid:i.8>`), by reason of the equal sides in the two triangles :math:`DAB, EAB`. But in triangles :math:`DAC, EAC` for the same reason angles :math:`DAC, EAC` are equal, and therefore each is equal to half the angle :math:`DAE`. Hence :math:`DAB = DAC`, and thus the three points :math:`A, B, C` lie in a straight line.
If however :math:`DB` be greater or less than :math:`EB`, angle :math:`DAB` will also be greater or less than angle :math:`EAB` (:just:`[I.25] <euclid:i.25>`), and hence cannot be equal to angle :math:`DAC`, since it cannot be equal to half the angle :math:`DAE`. Therefore the three points :math:`A, B, C` cannot lie in a straight line.

.. enunciation::

   **83.** *Prob.* Given the three points :math:`A, B, D`, to examine whether :math:`DA` is perpendicular to :math:`AB` (fig. 32).

.. picture:: 0070.g1.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book IV § 83 (Fig. 32): Right-Angle Test on Semicircle

*Sol.* Double :math:`AB` at :g:`E <0070.g1:E>` (§ 64) by means of the semicircle :math:`BPQE`. Observe whether :math:`DB = DE`. If it is, the angle :math:`DAB` is right; otherwise it is not.

*Dem.* Since the diameter :math:`BAE` of the circle is a straight line, :math:`DA` will make with it two angles whose sum is equal to two right angles (:just:`[I.13] <euclid:i.13>`).
Then in the two triangles :math:`DAE, DAB`, which have sides :math:`AE, AB` mutually equal and side :math:`AD` common, if side :math:`DE` be equal to side :math:`DB`, angle :math:`DAE` will also be equal to angle :math:`DAB` (:just:`[I.8] <euclid:i.8>`), and therefore both right angles. If however :math:`DE` be greater or less than :math:`DB`, angle :math:`DAE` will also be greater or less than angle :math:`DAB`; hence one will be acute and the other obtuse (:just:`[I.25] <euclid:i.25>`).

.. enunciation::

   **84.** *Prob.* To examine whether the straight line passing through two given points :math:`D, F` (fig. 33) is perpendicular to the straight line passing through two other given points :math:`A, B`.

.. picture:: 0070.g2.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book IV § 84 (Fig. 33): Perpendicularity Test

*Sol.* By means of point :g:`D <0070.g2:D>`, find the perpendicular :g:`DE <0070.g2:/ D E />` to :g:`AB <0070.g2:/ A B />` (§ 78). Examine whether the three points :math:`D, E, F` lie in a straight line (§ 82). If so, :math:`DF` is perpendicular to :g:`AB <0070.g2:/ A B />`; otherwise not.

*Dem.* Since :g:`DE <0070.g2:/ D E />` is perpendicular by construction, if :math:`DF` is so also, it will be the same straight line; because from a point :g:`D <0070.g2:D>` to a straight line :g:`AB <0070.g2:/ A B />` two perpendiculars cannot be drawn (:just:`[Coroll. I.32] <euclid:i.32>`).

.. enunciation::

   **85.** *Prob.* Given two points :math:`A, B` of one straight line (fig. 34) and two :math:`C, D` of another, to examine whether they are parallel.

*Sol.* Make :math:`AD = AE`, and :math:`BD = BE` (§ 11). Likewise make :math:`AC = AF`, and :math:`BC = BF`. Observe whether :math:`DE = CF`; if so, they will be parallel; if not, they will converge toward the lesser side.

.. picture:: 0071.g1.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book IV § 85 (Fig. 34): Parallelism Test via Equal Perpendiculars

*Dem.* The lines :math:`DE, CF` are perpendicular to :g:`AB <0071.g1:/ A B />`, and are bisected by it at two points :g:`M <0071.g1:M>` and :g:`N <0071.g1:N>` (§ 14). Therefore they are double respectively of the distances :math:`DM, CN` of the points :g:`D <0071.g1:D>` and :g:`C <0071.g1:C>` from the straight line :g:`AB <0071.g1:/ A B />`. If then they are equal, the distances will be equal, and hence :math:`AB, DC` parallel; otherwise they will converge.

.. toctree::
   :hidden:

   it
   summary
   notes
