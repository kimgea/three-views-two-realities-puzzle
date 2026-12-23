# How short can the rings be?

Let L be the minimum total number of unit edges in one arrangement under the [puzzle rules](../README.md#rules). The two totals agree because summing any one table gives the number of vertices, and every cycle has as many vertices as edges.

**36 ≤ L ≤ 56.** The upper bound has a direct geometric proof. The lower bound depends on exhaustive enumeration up to specified lengths. Both are open to scrutiny. This AI-assisted work has no external peer review or claim of priority.

## A 56-edge construction

[The coordinates](compact.json) list corners in order. Join the last corner to the first, and subdivide each segment into unit edges.

Start with [0,8] × [0,4] at z=0. Keep the two short ends. Along y=0 go up to z=2 at x=0, across to x=4, **straight down to −2**, across to x=8 and back to zero. On y=4 use opposite heights and traverse in reverse. Reflect only the moving ring in z=0 for the second arrangement. The fixed ring bounds the square at x=2 with y in [−2,2], z in [0,4]. It is oriented with normal +x. The moving perimeter is 24 + 16 = 40. This is a direct construction. The two flaps on each side share a base endpoint, and the fixed ring is perpendicular to the base. Both changes take it outside the [restricted family](detours.md).

- Reflection preserves each (x,y) count. Swapping the long sides preserves the (x,z) counts because the short ends are unchanged. Each long side is invariant under (x,z) → (8−x,−z), preserving (y,z) counts after reflection. Adding the same disjoint square preserves equality.
- The moving ring bounds the rectangle with four vertical rectangular flaps attached. Attach them successively along boundary arcs. Consecutive flaps on a side meet only at their shared base endpoint and lie on opposite sides of z=0. The resulting surface is a disk. The fixed square is planar.
- In the first arrangement the square's disk meets the moving ring only at (2,0,2), on a straight segment directed along +x. Count it once, ignoring subdivision. The linking number is +1. In the second arrangement the entire fixed square lies strictly inside [1.5,2.5] × [−2.5,2.5] × [−0.5,4.5]. The only moving segments in that x slab have z=−2 or y=4. The box boundary separates the components.
- [The checker](../scripts/review.py) reconstructed the disk boundary by edge cancellation, checked unit adjacency, compared dense tables, computed mixed crossing sums (+2,0), and checked the split box segment by segment. The first projection direction for the crossing check had coincident projected lines and was rejected. Using (11,17,101) resolved that degeneracy. This auxiliary calculation is separate from the three measurements. A +1 shift of the moving ring in x changed 0, 26 and 24 entries respectively.

## Computer-assisted lower bound

Let P be a component in a nonsplit arrangement. Every vertex on P or one lattice step away is forbidden to the other ring by clearance. Enlarge that set by adding vertices with fewer than two available neighbors. This is sound inductively because every vertex of the other ring needs two neighbors on its cycle.

Within that forbidden region, replace two consecutive sides of a unit square by the other two when the new corner is unused, or replace three consecutive sides by the fourth. A simple unit grid curve cannot pierce the open face of a unit lattice square. In either move all four corners are unavailable to the other ring, and the rest of P misses the interior of the replacement arc. The arc can thus slide across the face by an isotopy in the complement of the other ring. Intermediate polygons need only be embedded. If a sequence reaches a unit square, the original link is split, since that square bounds a disk disjoint from the other component with a small ball neighborhood. This argument also excludes nonsplit links of linking number zero.

[short.py](../scripts/short.py) enumerates induced cycles through 14 edges. The cubic lattice is bipartite, so lengths are even. Start at any turn, translate to the origin, map the first two steps to +x,+y and choose +z at its first use. Try all subsequent steps, pruning repeats, unintended unit contacts and paths unable to return within the budget by Manhattan distance. The first adjacency to the origin must close the cycle. Identify equivalent descriptions by restarting at every turn, reversing traversal and normalizing signed axis order. Coordinates use balanced base 128, with component magnitudes far below 64 even after the neighborhood expansion.

[margins.py](../scripts/margins.py) applies the same enumeration to 16 and 18 edges for the **moving** ring. The fixed component cancels exactly from the tables. A different moving ring must have a different vertex set because the induced edges are forced. Every possible occupied point projects to three nonempty lines of P. Within this finite support, repeatedly remove possible changes that have no opposite change on some line. A nonempty difference requires at least eight points. A nonempty z slice needs at least four by row and column balance, and each of those points needs a counterpart at another z. For surviving candidates enumerate every choice with the required count on each z line, then test the other margins and degree two. Allowing disconnected degree-two alternatives only retains extra candidates. Any surviving P must then pass the square reduction test to be excluded.

| Length | Shapes after symmetry | Excluded by margins and degree | Reduced to a square |
|---|---:|---:|---:|
| 4, 6, 8, 10, 12, 14 | 1, 1, 3, 11, 77, 606 | skipped | all 699 |
| 16 | 6,465 | 6,463 | 2 |
| 18 | 74,314 | 74,312 | 2 |

The search checks its queue size plus processed states before each expansion, using thresholds of 30,000 visited states per contraction through length 14 and 50,000 for lengths 16 and 18, with no unresolved cases. Every successful path was replayed using coordinate triples and checking that successive edge sets differ by exactly a unit square, with all vertices safe and no repeats. Earlier tests left 15 short shapes unresolved before adding the two-neighbor test and two length-18 shapes unresolved at the smaller cap. An early version decoded negative packed components incorrectly. Those results were discarded, the conversion was corrected and a round-trip assertion ran on every representative in the margin tests. The replay checks successful contractions. It does not independently establish that the enumeration is complete.

Thus **36 ≤ minimum ≤ 56** under the stated contact rule, without any planarity, rectangle or detour restrictions. Either ring needs at least 16 edges in a nonsplit arrangement. The moving one additionally needs at least 20. The bound uses no assumption about a particular fixed ring shape. No search for a matching partner above length 18 is claimed.

## Related work

- [Ghosts in Discrete Tomography](https://doi.org/10.1007/s10851-015-0571-2) discusses generating ambiguous configurations. [Hajdu and Tijdeman, Theorem 1](https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf) characterizes zero-line-sum functions on a planar grid. [A linear time approach to three-dimensional reconstruction by discrete tomography](https://cdm.ucalgary.ca/article/view/74134) studies solution spaces on finite 3D grids under a direction hypothesis. These address the cancellation mechanism. A signed difference alone doesn't supply two induced lattice cycles or determine how they link a common third curve.
- [Hara and Takemura, §3.4](https://arxiv.org/pdf/0908.4461#page=13) explicitly identify the same measurement as the two-dimensional margins of a binary three-way table. Their Latin square example has every line sum one, which precludes even a single axial edge between occupied points. The broader table model permits our counts but does not impose the cycle or link conditions.
- [Bose et al.](https://arxiv.org/abs/1507.02355) study all three coordinate shadows of a simple closed curve. They rule out three path-shaped shadows. Their question concerns projected sets and a single curve.
- [Kobiela, Theorem 3.1](https://reuatcsusb.github.io/papers/2002/mk02.pdf#page=3) gives 16 unit sticks for a cubic lattice Hopf link. That optimizes one link without the common ring, matching partner or induced adjacency requirement here.

For the signed intersection formula used above, see [Introduction to Knot Theory, p. 27](https://math.uchicago.edu/~dannyc/notes/knot_theory.pdf#page=27). The literature comparison is selective and includes abstracts. Earlier examples or stronger bounds are welcome.
