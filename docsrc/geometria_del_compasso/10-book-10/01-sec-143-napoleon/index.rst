:order: 1
:layout: book
:title: §§ 143–145: Center of a Given Circle (Napoleon's Problem)
:nav_title: §§ 143–145: Napoleon's Problem
:breadcrumb_title: §§ 143–145: Napoleon's Problem
:folio: 0107
:folios: 0107, 0108
:page: 82
:tracks: English: index | Italian: it | Summary: summary | Notes: notes
:excerpt: Solves Napoleon's Problem of locating the unknown center of a given circle by compass alone (§§ 143–145), extracting the radius via Mascheroni's third-proportional arc construction.

.. _mascheroni-10-book-10-01-sec-143-napoleon-en:

=========================================================
§§ 143–145: Center of a Given Circle (Napoleon's Problem)
=========================================================

**BOOK TENTH** — *OF CENTERS*

**143.** *To find (fig. 71) the center of a given circle* :math:`MAB`.

*Solution.* Taking as center some point :math:`A` on its circumference, with an arbitrary radius :math:`AB` less than the diameter of the given circle and greater than its fourth part, describe the semicircle :math:`BCDE` making :math:`AB = BC = CD = DE`.
Let :math:`M` be the point where it cuts the circumference of the given circle. With radius :math:`EM` and centers :math:`E` and :math:`A`, mark two arcs intersecting at :math:`L`. With the same radius :math:`LA` and center :math:`L`, cut the circle :math:`BME` at :math:`Q`. With radius :math:`BQ` and centers :math:`B` and :math:`A`, mark two arcs intersecting at :math:`O`. :math:`O` will be the center sought.

*Demonstration.* Since :math:`BAE` is a straight line (:ref:`15, Book IV <euclid:iv.15>`), the exterior angle :math:`LAB` equals the two opposite interior angles :math:`ALE`, :math:`AEL` taken together in triangle :math:`ALE` (:ref:`32, Book I <euclid:i.32>`). Now triangles :math:`LAE`, :math:`LAQ` have all their sides equal to one another; therefore they have equal the angles opposite to equal sides (:ref:`8, Book I <euclid:i.8>`).
Hence angle :math:`AEL = QAL` and :math:`ALE = ALQ`. Thus angle :math:`LAB` equals the two taken together, :math:`QAL` and :math:`QLA`. Removing angle :math:`QAL` from both sides, there remains angle :math:`QAB = QLA`. Thus in triangle :math:`LAQ`, the sum of the other two angles :math:`LAQ`, :math:`LQA` equals the sum of the two angles :math:`AQB`, :math:`ABQ` in triangle :math:`ABQ` (:ref:`32, Book I <euclid:i.32>`).
But these two triangles :math:`LAQ`, :math:`ABQ` are isosceles by construction; hence the angles at their base will be equal to half the sum (:ref:`5, Book I <euclid:i.5>`), and therefore equal to each other in both triangles. Therefore triangles :math:`LAQ`, :math:`ABQ` will be similar (:ref:`4, Book VI <euclid:vi.4>`), and :math:`LA` will be to :math:`AQ` as :math:`AQ` to :math:`QB`. Substituting equal values, :math:`ME` will be to :math:`EA` as :math:`AB` to :math:`OB`.

Therefore the isosceles triangles :math:`MAE`, :math:`AOB`, having proportional sides, are equiangular to each other (:ref:`5, Book VI <euclid:vi.5>`), and angle :math:`OAB = AME = AEM`. But the exterior angle :math:`MAB` equals the two interior angles, equal to each other, taken together, :math:`AME`, :math:`AEM` in triangle :math:`AEM` (:ref:`32, Book I <euclid:i.32>`). Hence it equals twice angle :math:`OAB`; that is, :math:`OAB = OAM`.
Moreover, in the two triangles :math:`OAB`, :math:`OAM`, sides :math:`AB`, :math:`AM` are equal to each other, and side :math:`OA` is common; that is, the two triangles have an equal angle contained between equal sides; hence (:ref:`4, Book I <euclid:i.4>`) the third side :math:`OB` of one triangle will also equal the third side :math:`OM` of the other. Thus the three :math:`OB`, :math:`OA`, :math:`OM` are equal, and therefore :math:`O` is the sought center of circle :math:`MAB` (:ref:`9, Book III <euclid:iii.9>`).

**144.** Once the value of :math:`QB`, the third proportional to :math:`LA`, :math:`AQ`, or to :math:`EM`, :math:`EA`, has been found—which is the value of the radius of the circle whose center is sought—it suffices to take two arbitrary points on the circumference of the circle, and with them as centers, to mark two arcs with this radius that intersect. Their intersection will be the center of the circle.

**145.** It will be useful in practice, in order to obtain intersections at less acute angles, to choose by eye a radius :math:`AB` that approaches the value of the radius of the circle sought.

.. picture:: 0107.g1.svg
   :alt: Calibrated 5-layer vector diagram of Book X § 143 (Fig. 71): Mascheroni's exact third-proportional construction of center O

.. toctree::
   :hidden:

   it
   summary
   notes
