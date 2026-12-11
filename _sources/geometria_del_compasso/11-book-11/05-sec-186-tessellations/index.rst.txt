:order: 5
:layout: book
:title: §§ 186–192
:subtitle: Five-Square Cross & Seven-Hexagon Flower
:nav_title: §§ 186–192
:breadcrumb_title: §§ 186–192
:folio: 0138
:folios: 0138, 0139, 0140, 0141, 0142, 0143, 0144, 0145
:page: 113
:tracks: English: index | Italian: it | Summary: summary | Notes: notes
:excerpt: I assemble five equal squares into a Greek cross and arrange concentric regular polygons and circles into symmetric geometric tessellations.

.. _mascheroni-11-book-11-05-sec-186-tessellations-en:

==========
§§ 186–192
==========

.. rubric:: *Libro Undecimo · Tesselazioni e simmetrie (§§ 186–192)*

.. enunciation::

   **186. Problem.** In a circle (Fig. 96) of given radius :math:`AB`, to inscribe five equal squares, of which one is concentric with the circle and the others touch it, each having one side in common with the central square.

*Solution.* Make chords :math:`BC, CD, DE` equal to radius :math:`AB`; make :math:`BD = Ba = Ea`, and chords :math:`BF, Bf` equal to :math:`Aa`. With radius :math:`AB` and center :math:`a`, cut the circle at :math:`G`, and make chord :math:`Gg` equal to :math:`Aa`.

.. picture:: 0138.g1.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book XI § 186 (Fig. 96): Five-Square Greek Cross Tessellation

With radius :math:`ga` and center :math:`g`, describe arc :math:`aP`, and under it lay chord :math:`aP = aA`. With the same center :math:`g` and radius :math:`gA`, describe arc :math:`Ap` along the direction of arc :math:`aP`, and make :math:`aA = Pp`. Next make chords :math:`Bq, fn, Em, Fl` equal to :math:`Ap`. With the same radius :math:`Ap` and centers :math:`B, q, f, n, E, m, F, l`, describe arcs intersecting inside the circle at :math:`L, Q, N, M`; :math:`LMNQ` will be the central square, and :math:`BLQq, fQNn, ENMm, FMLl` the other required squares.

*Demonstration.* Comparing points :math:`a, A, G, B, q` of this figure with points :math:`Q, p, A, R, S` of Fig. 4, we obtain from § 21 the equation :math:`(ag)^2 = (aB)^2 + Gg \cdot Aa`; setting radius :math:`AB = 1`, :math:`(ag)^2 = 3 + 2 = 5` (§ 27), so :math:`ag = \sqrt{5}`. Also :math:`aP = aA = \sqrt{2}`, and :math:`ga : aP :: gA : Ap` (§ 93), i.e., :math:`\sqrt{5} : \sqrt{2} :: 1 : Ap`; hence :math:`Ap = \sqrt{\frac{2}{5}} = Em`.
Since :math:`BCDE` is a semicircle (§ 64), angle :math:`BmE` is right (:just:`[III.31] <euclid:iii.31>`), so :math:`(BE)^2 = (Bm)^2 + (mE)^2`, i.e., :math:`4 = (Bm)^2 + \frac{2}{5}`; hence :math:`(Bm)^2 = 9 \cdot \frac{2}{5}` and :math:`Bm = 3\sqrt{\frac{2}{5}} = 3mE`. The same value is found for :math:`qE`, and all other angles of quadrilateral :math:`BmEq` are right, lying in semicircles; thus it is a rectangle, and likewise :math:`Flfn` is a rectangle.
Setting chord :math:`Em = k`, :math:`mF` is the chord of the complement to the quadrant :math:`= h` (§ 159), giving :math:`h^2 = 2 - 2k\sqrt{1 - \frac{1}{4}k^2}`. With :math:`k^2 = \frac{2}{5}`, :math:`h^2 = 2 - 2k\sqrt{\frac{9}{10}} = 2 - 2\sqrt{\frac{9}{25}} = 2 - \frac{6}{5} = \frac{4}{5} = 2k^2`, i.e., :math:`(Fm)^2 = (FM)^2 + (Mm)^2`; thus angle :math:`FMm` is right (:just:`[I.48] <euclid:i.48>`), and likewise :math:`BLl, fQq, ENn`.
Next calling :math:`x` the distance from :g:`m <0138.g1:m>` to the foot of the perpendicular from :g:`F <0138.g1:F>` onto :math:`Bm`, we have (:just:`[II.13] <euclid:ii.13>`) :math:`(BF)^2 = (Fm)^2 + (Bm)^2 + 2Bm \cdot x`, i.e., :math:`2 = \frac{4}{5} + \frac{18}{5} - 6x\sqrt{\frac{2}{5}}`, whence :math:`x\sqrt{\frac{2}{5}} = \frac{2}{5}` and :math:`x = \sqrt{\frac{2}{5}} = mM`. Calling :math:`y` the perpendicular from :g:`F <0138.g1:F>` onto :math:`Bm`, :math:`y^2 = (Fm)^2 - x^2 = \frac{2}{5}`, so :math:`y = \sqrt{\frac{2}{5}} = FM`.
Hence point :g:`M <0138.g1:M>` is proved to lie on :math:`Bm`, and likewise point :g:`L <0138.g1:L>` lies on it. Since :math:`Bm = 3Em = Mm + BL + Em`, we also have :math:`LM = Em`, and the other sides :math:`MN, NQ, LQ` are proved equal to the same value. The exterior angles at :math:`L, M, N, Q` of quadrilateral :math:`LMNQ` being right, so too are the interior ones, giving the five required squares.

.. enunciation::

   **187. Problem.** Given (Fig. 97) the five extreme points :math:`A, B, C, D, E` of a regular pentagon, to find the five points :math:`a, b, c, d, e` in which the diagonals of that pentagon would intersect.

.. picture:: 0140.g1.svg
   :alt: Calibrated 5-layer vector diagram of Book XI § 187 (Fig. 97): Pentagram diagonal intersections

*Solution.* With the side :math:`AB` of the pentagon taken as radius and centers :math:`A, B, C, D, E`, mark arcs intersecting at :math:`a, b, c, d, e`. It will be done.

.. assertion::

   *Demonstration.* Supposing the diagonals drawn and the sides of pentagon :math:`ABCDE` marked, we have angle :math:`BAC = BDA` (:just:`[III.29] <euclid:iii.29>`) :math:`= CAD`, whence :math:`Ab = bD` (:just:`[I.6] <euclid:i.6>`). Also :math:`BbA = bDA + bAD` (:just:`[I.32] <euclid:i.32>`) :math:`= BAb + bAD = BAD = ABD` (:just:`[I.5] <euclid:i.5>`). Hence triangle :math:`ABb` is isosceles (:just:`[I.6] <euclid:i.6>`), so :math:`AB = Ab = bD`. Q.E.D.

This figure is the pentalpha, or the Hygieia of Pythagoras.

.. enunciation::

   **188. Problem.** In a circle (Fig. 98) of given radius :math:`AB`, to inscribe six regular pentagons.

.. picture:: 0140.g2.svg
   :alt: Calibrated 5-layer vector diagram of Book XI § 188 (Fig. 98): Six regular pentagons in circle

*Solution.* Along the circumference make :math:`AB = BC = CD = DE = Ed`; then :math:`BD = Ba = Ea`; then :math:`Aa = BF = Db = db`. Along the circumference make :math:`bF = BP = PQ = QR = RS`. With the same radius :math:`bF` and centers :math:`B, P, Q, R, S`, mark arcs intersecting at :math:`\beta, p, q, r, s`.
Now with radius :math:`\beta p` and centers :math:`\beta, P`, mark two arcs intersecting at :math:`c`. With the same radius and centers :math:`P, p`, mark two arcs intersecting at :math:`d`. We shall have two of the required pentagons, namely :math:`\beta pqrs`, the pentagon at center :g:`A <0140.g2:A>`, and :math:`\beta pdPc`, touching the given circle at :math:`P`. In the same way the remaining vertices of the other four pentagons :math:`pqfQe, qrhRg, rskSi, s\beta mBl` are found.

.. assertion::

   *Demonstration.* Points :math:`B, P, Q, R, S` will be the vertices of a regular pentagon inscribed in the given circle (§§ 40, 128). Hence points :math:`\beta, p` lie on diagonal :math:`BQ`, and :math:`p, q` on diagonal :math:`PR` (§ 187); since :math:`Bp = \beta Q`, :math:`B\beta = pQ`. Likewise :math:`Pp = qR`, and since :math:`BQ = PR` (:just:`[III.27] <euclid:iii.27>`), :math:`B\beta = Pp` and :math:`\beta p = pq`.
   Likewise all sides of pentagon :math:`\beta pqrs` are proved equal. Also angle :math:`\beta pq`, i.e., :math:`BpR = BPR + PBp` (:just:`[I.32] <euclid:i.32>`); but :math:`PBp`, i.e., :math:`PBQ = QPR`, so :math:`\beta pq = BPQ`, and similarly the remaining angles of :math:`\beta pqrs` equal those of :math:`BPQRS`; hence both are regular. Moreover angle :math:`QBR`, i.e., :math:`\beta Bs`, equals :math:`\beta qs` (:just:`[VI.20] <euclid:vi.20>`).
   Hence triangles :math:`\beta Bs, \beta qs`, both being isosceles, have equal base angles on :math:`\beta s` (:just:`[I.5] <euclid:i.5>`, :just:`[32] <euclid:i.32>`) and are wholly congruent (:just:`[I.26] <euclid:i.26>`). Thus triangles :math:`Bm\beta, \beta pq` (having all sides equal) have equal angles (:just:`[I.8] <euclid:i.8>`), as do :math:`Bls, srq`; hence pentagon :math:`Bm\beta sl` is regular, equal to :math:`\beta pqrs`, and likewise :math:`\beta cPdp, peQfq, qgRhr, riSks`. Q.E.D.

**189.** Point :math:`b` will be the center of pentagon :math:`\beta mBls`, and distance :math:`bB` the radius of the circle circumscribed about that pentagon and the other equal ones, as I shall immediately prove; which adds a fine new property to point :math:`b`, already remarked so many times in this Geometry. For besides the divisions in extreme and mean ratio arising through it on diameter :math:`BAE` (§§ 45, 46),
and the determination made by it of :math:`bF`, the side of the pentagon inscribed in the circle of radius :math:`AB` (§ 40), and of :math:`bA`, the side of the decagon inscribed in the same circle (§ 41), we also have :math:`Bb` as the radius of the circle circumscribed about the six pentagons that can be inscribed in the greater circle of radius :math:`AB`, as in the present Problem.
Indeed, setting radius :math:`AB = 1`, we have :math:`Ab = \frac{1}{2}(\sqrt{5} - 1)` (§ 181); and since :math:`(BE)^2 = (BQ)^2 + (QE)^2` (:just:`[III.31] <euclid:iii.31>`) :math:`= (BQ)^2 + (Ab)^2`, we obtain :math:`BQ = \sqrt{\frac{5 + \sqrt{5}}{2}}`. Also :math:`\beta Q = BP = bF = \sqrt{\frac{5 - \sqrt{5}}{2}}` (§ 182).
Hence :math:`BQ : \beta Q :: BQ \cdot \beta Q : (\beta Q)^2 :: \sqrt{5} : \frac{5 - \sqrt{5}}{2} :: 1 : \frac{1}{2}(\sqrt{5} - 1) :: BA : bA`. Therefore :math:`BQ : BQ - \beta Q :: BA : BA - bA`, i.e., :math:`BQ : B\beta :: BA : Bb`. Thus the two diagonals of pentagons :math:`BPQRS, Bm\beta sl` are to each other as :math:`BA : bA`; hence since :math:`BA` is the radius of the first pentagon, :math:`Bb` will be the radius of the second (:just:`[VI.20] <euclid:vi.20>`).

.. enunciation::

   **190. Problem.** Given (Fig. 99) the vertices of a regular hexagon :math:`BCDEdc`, to find the points :math:`l, m, n, g, p, q` in which its diagonals not passing through the center intersect.

.. picture:: 0142.g1.svg
   :alt: Calibrated 5-layer vector diagram of Book XI § 190 (Fig. 99): Hexagram diagonal intersections

*Solution.* Make :math:`BD = Ba = Ea`; then :math:`BC = BA = CA = B\alpha`, :math:`aA = a\alpha`, and :math:`\alpha B = \alpha P = AP`. Now with radius :math:`aP` and centers :math:`B, C`, mark two arcs intersecting at :g:`l <0142.g1:l>`; with centers :math:`C, D`, two others intersecting at :g:`m <0142.g1:m>`, and so on; these will be the required points.

*Demonstration.* Suppose the indicated diagonals intersect at :math:`l, m, n, g, p, q`. Since angle :math:`BDc = DcE` (:just:`[III.29] <euclid:iii.29>`), :math:`BD` is parallel to :math:`cE` (:just:`[I.29] <euclid:i.29>`); hence triangle :math:`Clm` is similar to triangle :math:`CcE` (:just:`[VI.2] <euclid:vi.2>`, :just:`[5] <euclid:vi.5>`) and therefore equilateral.

Likewise triangle :math:`Blq` is similar to triangle :math:`BDd`.
Since triangle :math:`CcE` is congruent to triangle :math:`BdD`, having its sides equal to those of the latter (§ 2) (:just:`[I.8] <euclid:i.8>`, :just:`[4] <euclid:i.4>`), and since side :math:`BD` (and hence :math:`lm`) is at the same distance from side :math:`cE` as side :math:`Cc` (and hence :math:`ql`) is from side :math:`dD` (:just:`[III.14] <euclid:iii.14>`), if triangle :math:`BdD` be superposed upon :math:`CcE`, line :math:`ql` will fall upon :math:`lm` and equal it; since :math:`Bl = lq`, :math:`Bl = lm`.
Likewise :math:`Dm = ml`, so :math:`Bl = \frac{1}{3}BD = \frac{1}{3}\sqrt{3}` (setting radius :math:`BC = AB = 1`) (§ 2), and likewise :math:`Cl = \frac{1}{3}\sqrt{3}`. But we took :math:`Bl = Cl = aP = \frac{1}{3}\sqrt{3}` (§ 185); hence :g:`l <0142.g1:l>` is one of the required points, and the same is proved for :math:`m, n, g, p, q`. Q.E.D.

.. enunciation::

   **191. Problem.** In the circle (Fig. 100) of given radius :math:`AB`, to inscribe seven regular hexagons, one concentric with the circle and the others arranged around it.

*Solution.* Along the circumference of the given circle make :math:`AB = BC = CD = DE = Ed`; then :math:`DB = DV = dV`. With radius :math:`CV` and centers :math:`C, A`, mark two arcs intersecting at :math:`P`; with the same radius :math:`PC` and center :math:`P`, cut the given circumference at :math:`\delta`.
Then :math:`d\delta` will be the side of the hexagons to be inscribed, which are easily placed one beside another: with this same side :math:`d\delta` as radius and centers :math:`d, \delta`, mark two arcs intersecting at :math:`\alpha`; with the same radius and center :math:`\alpha`, describe a circle in which inscribe a regular hexagon (:just:`[IV.15] <euclid:iv.15>`) :math:`d\delta mnpq`. With the same radius and center :g:`A <0142.g1:A>`, describe a circle, which

.. picture:: 0143.g1.svg
   :alt: Calibrated 5-layer vector diagram of Mascheroni Book XI § 188 (Fig. 100): Seven-Hexagon Honeycomb Tessellation

will pass through :math:`np`.
In it describe the hexagon having :math:`pn` as one of its sides. Upon the sides of this hexagon describe the remaining hexagons just as was first done on side :math:`d\delta`, and what was desired will be done.

*Demonstration.* Setting for brevity :math:`AB = 1`, we have :math:`CP = CV = \sqrt{7}` (§ 100) :math:`= AP`; then :math:`AP : A\delta :: A\delta : \delta d` (§ 86), i.e., :math:`\sqrt{7} : 1 :: 1 : \delta d`, so :math:`\delta d = \sqrt{\frac{1}{7}}`.

Suppose for a moment the required hexagons inscribed, and let the unknown side :math:`d\delta` of them be :math:`= x`; bisect it at :math:`v`, and draw :math:`Av`, which will be perpendicular to it (§ 83) and pass through :math:`\alpha`, center of the hexagon whose side is :math:`d\delta`, also bisecting side :math:`pn` of the central hexagon at :math:`\mu`.
In equilateral triangle :math:`Apn`, :math:`pn : A\mu :: 1 : \frac{1}{2}\sqrt{3}` (§ 104), so :math:`x : A\mu :: 1 : \frac{1}{2}\sqrt{3}`, hence :math:`A\mu = \frac{1}{2}x\sqrt{3}` and :math:`Av = 3A\mu = \frac{3}{2}x\sqrt{3}`, while :math:`dv = \frac{1}{2}x`. Thus :math:`1 = (Ad)^2 = (Av)^2 + (dv)^2 = \frac{27}{4}x^2 + \frac{1}{4}x^2 = 7x^2`, so :math:`x^2 = \frac{1}{7}` and :math:`x = \sqrt{\frac{1}{7}}`, the exact length determined for :math:`d\delta` in the Solution. Q.E.D.

This Problem is found in *Pappus*, Book VIII, Prob. 15, Prop. 19, solved with ruler and compass no more simply than this. He also added to it a mechanical construction.

**192.** I believe I have now fulfilled what I promised in §§ 6 and 7. And as to the first point, I have already given all the elements of the *Geometry of the Compass*;
namely all those Problems which suffice for finding by the compass alone, without the ruler, every point that can be found by compass and ruler together. To prove this (§ 71), observe: first, that in Elementary Geometry the points of a Problem are found either by the intersection of arcs with one another—
and this belongs wholly to the Geometry of the Compass—or by the intersections of arcs and straight lines, or of straight lines with one another; and this whole topic is comprehended in Book Seven, § 110 and following. Next, any straight line necessary to the Solution of a Problem is determined by magnitude and position.
With respect to magnitude, I have taught how to enlarge, diminish, and divide any finite magnitude into any number of parts in Book Three, § 64 and following, and in Book Four, §§ 72, 73, and 74; and likewise to find third, fourth, and mean proportionals, as well as to divide a straight line in any given ratio, in Book V, § 86 and following.
With respect to the position of straight lines, it is determined by the position of two points for each line; here Book Four, § 76 and following, will serve to find the points for every case of perpendiculars and parallels. To place straight lines at any other given angle to one another by means of two points, Book VIII, § 113 and following, will supply what is needed.
The division of the circumference of the circle and of every arc in every manner possible to Elementary Geometry is exhausted in Book II, § 27 and following. After all this, I do not see what other element could be desired. As for the choice of Problems I have gathered here, I shall leave it to Mathematicians to judge whether,
in a great number of useful or delightful cases, it is not worth the trouble—not only for precision of result, but also for swiftness of construction—to lay aside the ruler and use the compass alone up to that limit where, all points needed for the Problem having been found, one must, if required, draw one or more straight lines from one point to another, which certainly cannot be marked by compass alone and require the ruler.

.. toctree::
   :hidden:

   it
   summary
   notes
