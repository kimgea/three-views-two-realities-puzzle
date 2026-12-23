# A restricted family with minimum 8k + 58

This is a separate problem with the [same measurements and clearance](../README.md#rules). It requires disjoint detour intervals, a horizontal fixed ring at level k ≥ 2, and nonzero linking number on the linked side. The 56-edge example falls outside this family.

## Example at k = 2

[Coordinates](rings.json) are ordered corners, closing implicitly. Expand every segment in unit steps. Use the same fixed square bounding [-2,2] × [-2,2] at z=2 in both arrangements. Start the moving rectangle [0,9] × [0,4] at (0,0,0), going toward positive x. Replace each indicated base interval by a vertical climb or descent, a traverse at the indicated z, and a return to zero.

| Base side | x from 0 to 4 | x from 5 to 9 |
|---|---:|---:|
| y=0 | +4 | −4 |
| y=4 | −4 | +4 |

Reverse all four signs for the split version. The fixed length is 16 and the moving length is 26 + 32 = 58.

**Counts.** Reflection preserves every (x,y) count. At each x the two sides exchange height profiles, preserving (x,z) counts. At each affected y the equally wide detours exchange profiles, preserving (y,z) counts. Base vertices and the fixed square are unchanged. The independent checker compared sparse tables over the union of keys, with all other entries zero.

| Summed axis | Nonempty lines | Peak count | Mismatches | Mismatches after moving split loop +1 in x |
|---|---:|---:|---:|---:|
| x | 25 | 5 | 0 | 0 |
| y | 52 | 5 | 0 | 46 |
| z | 40 | 5 | 0 | 24 |

The altered pair still passes the geometry checks. Its unchanged x view is expected.

**Unknots.** The square bounds a planar disk. Attach four vertical rectangular disks to the filled base rectangle along the four replaced intervals. These flaps have disjoint footprints and meet the base exactly along their attaching arcs. The result is an embedded disk bounded by the moving loop in either version. This argument considers each component individually.

**Linked.** Orient the fixed disk upward. Slide the square down half a unit to avoid counting at a subdivision vertex. Its swept boundary is clear since the only nearby vertical posts at this height are off the boundary and no horizontal traverse lies in the slab. At z=3/2 the raised posts are over (0,0), (4,0), (5,4), (9,4). Exactly (0,0) is interior and crosses upward. The [signed intersection formula for linking number](https://math.uchicago.edu/~dannyc/notes/knot_theory.pdf#page=27) gives +1, impossible for a split link.

**Split.** Translate the entire square continuously by (0,−t,0) for t from 0 to 3. Even its filled disk stays in x between −2 and 2, y ≤ 2, z=2. Moving-loop posts at this level are at y=4 or x ≥ 5. No horizontal edge lies there. At the end y=−1/2 separates the rings. The integer vertex test for this swept region is exact because its bounds are integral and edges are axial unit segments.

## Family and proof

Take an integer base rectangle at z=0 with both side lengths at least two. Replace any finite set of pairwise vertex-disjoint straight side intervals by rectangular detours as above, with arbitrary nonzero signed integer heights. Reverse all signs together. Allow any simple horizontal lattice polygon as the common fixed ring at integer level k ≥ 2. This keeps the entire base plane clear of the fixed ring's unit-neighbor exclusion zone. Impose the contact rule in both versions, equal tables, nonzero linking number in one and separation in the other. The height condition and straight side intervals delimit the theorem. In particular it does not cover arbitrary nonsplit links with linking number zero.

Write m = k+2 ≥ 4. The claimed minimum is 8m + 42.

1. **A tall, wide detour is necessary.** Every interval has width at least two, since otherwise its base endpoints would be unintended neighbors. Slide the fixed disk slightly down as above, by less than one unit. This is safe by clearance and integrality. Only positive detours reaching level k in the linked version can contribute. Their two posts have opposite intersection signs. Some pair must have exactly one post inside the planar polygon. Its horizontal footprint therefore crosses the boundary at an integer point (including the possibility of overlap). Clearance forces its traverse to reach at least m. Both endpoints of the footprint are at least two steps from that crossing, so the width is at least four. The same argument applies to any pair straddling the boundary in either arrangement. Also the inside post is at least two grid steps from the boundary on each of the four axial rays at level k. Thus the polygon spans at least four in each direction and has perimeter at least 16, by total variation in x and y.
2. **Look only at maximum absolute height H ≥ m.** At z=H the signed difference of moving sets is exactly the traverses of absolute height H, each with its original sign. All row and column sums vanish. Call these the top intervals. A side carrying one must carry at least two. A lone interval contributes at least three points of one sign on its line, while adjacent sides could contribute at most two corner points. Moreover the opposite side must carry a top interval, since an interior coordinate of the first interval requires cancellation across the rectangle. Hence there are at least four.
3. **Five or more cannot win.** At least six top intervals cost ≥12m vertical edges plus a base perimeter ≥14 (two intervals and a gap need five, the other side needs two). With exactly five, only two opposite sides can be occupied, and one holds three intervals, requiring length ≥8. This costs ≥10m vertical plus ≥20 base. Both exceed 8m + 26 moving edges for m ≥4. Base perimeter is counted in full since every removed horizontal edge is replaced at height.
4. **Exactly four.** Rotate coordinates so the two occupied sides are y=0,d. Across each x the two signed rows are negatives. On each row the two intervals have opposite signs and equal widths w by zero row sum. Across rows the footprints coincide with reversed signs, since each sign occurs in a single interval per row. If any lower detour has absolute height ≥m, then H ≥m+1. Moving length is at least 8(m+1) + 2m + 14, strictly above 8m + 26. We can therefore assume all lower detours contribute zero signed intersection in both versions by step 1. The straddling pair must be on a top interval, so w ≥4 and the base length along x is ≥9.
5. **Spacing must be at least four in the remaining case.** Match each raised top interval in the linked arrangement to the raised copy on the opposite side in the split arrangement. If d <4, corresponding posts have identical inside/outside status. Otherwise the segment joining them would cross the fixed boundary at a lattice point with at least two steps needed on each side by clearance. Orient both moving loops by the same traversal of the base. Opposite sides run in opposite directions, so each matched post has opposite intersection sign. Thus the two linking numbers would be negatives of one another. This contradicts nonzero linking in one and separation in the other. Hence d ≥4, giving at least 8m + 2(9+4) moving edges. Adding the fixed perimeter gives 8m + 42 = 8k + 58.

**Attainment and equality.** Put the same square at height k and replace ±4 in the detour heights by ±(k+2), keeping every horizontal coordinate. This inserts equal lengths into the vertical posts, which remain mutually separated except for adjacent footprints whose posts extend in opposite directions. The base and traverses are each at least two levels from the square, and the posts keep their horizontal clearance. The count, disk and escape proofs apply unchanged with the intersection disk at k−1/2. The lengths are 16 and 26 + 8(k+2). Equality in the lower bound forces a 9 by 4 base, precisely four width-four detours of absolute height k+2 with a unit gap on each occupied side, diagonal signs, and fixed perimeter 16. This does not classify every possible fixed polygon.

### Second geometric check

[review.py](../scripts/review.py) reads the saved segments directly and tests k=2 through 12 inclusive, with no imports from the first checker or search. It rasterizes closed segments as boxes and checks every line in the bounding grid. Separately it projects along (1,3,101) and uses integer determinants to solve for each mixed crossing and its depth. Parallel projected lines are checked for coincidence and mixed endpoint hits are rejected. The signed mixed sum is twice the linking number (equivalently count crossings of one component over the other). A small generic perturbation preserves each transverse mixed crossing if needed.

All eleven heights passed. Mixed sums were +2 and 0, and reversing the linked moving orientation gave −2. For separation the script checks every split segment misses the closed box [−2.5,2.5]² × [k−0.5,k+0.5] whose interior contains the fixed square. Its boundary is a separating sphere. This supplies evidence independent of the escape test. The height samples check the construction only. The lower bound and all-height extension are mathematical arguments. Neither has had external peer review.


The [small search](../scripts/search.py) tests 48 parameter triples. It varies width and side spacing from 2 through 5 and absolute height from 3 through 5, keeping a one-edge gap and the indicated square and signs. Eight pass its inter-ring clearance filter. The separate verifier checks the shortest survivor. This search supplies a witness only.
