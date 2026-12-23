# Three Views, Two Realities

**Can three exact X-rays tell you whether two rings are linked?**

Keep the red square fixed. For every grid line parallel to the x, y or z axis, count how many vertices of either ring lie on that line. You get the same three tables for both arrangements below. In A the teal ring threads the square once. In B you can put a closed box around the square without touching the teal ring.

![The teal ring passes through the red square in A and clears it in B. The three shared grids below show the exact counts along x, y and z.](docs/puzzle.png)

Each grid uses the first coordinate horizontally and the second vertically. Blank cells are zeros. For example, along x at (y, z) = (0, 2), A has five teal vertices from x = 0 to 4. B has five from x = 4 to 8. The measurement loses their positions.

## The challenge

**Can you do it with fewer than 56 unit edges?** Count both rings in one arrangement. The [example](docs/compact.json) uses 16 for the square and 40 for the moving ring. A [computer-assisted lower bound](docs/bounds.md) gives 36. Every cycle has even length, so the next target is 54 or fewer.

## Rules

1. Use two simple closed paths of axis-aligned unit edges with integer vertices. Each component must be an unknot by itself.
2. The rings are disjoint. Any two occupied vertices one grid step apart must be consecutive on the same ring. Diagonal proximity is allowed.
3. Keep one ring, the origin and all three axes fixed. Count every occupied vertex once, including intermediate points on straight runs. Omit the repeated closing vertex.
4. Match every line sum in all three directions. One arrangement must be nonsplit and the other split, meaning a sphere can separate the two components. Zero linking number alone does not establish separation.

These are discrete vertex counts. The illustration uses thick lines for readability.

## Check the result

Run from the repository root with Python 3.10 or newer. The checks use only the standard library.

```sh
python3 -B scripts/review.py
python3 -B scripts/verify.py
```

The first command checks both constructions. Look for the final line reporting 56 edges, zero mismatches in all three tables, signed crossing sums of 2 and 0, and a clear separating box. The shifted negative control should produce 0, 26 and 24 mismatches. The second command independently checks the 74-edge example. Its [optimality proof](docs/detours.md) applies only to a restricted family.

To rerun the slower enumeration for the lower bound, use

```sh
python3 -B scripts/short.py
python3 -B scripts/margins.py
```

Compare the totals with the [enumeration table](docs/bounds.md#computer-assisted-lower-bound). The scripts raise an error if any case remains unresolved. The checks are specific to the supplied constructions and bounds.

To regenerate the coordinate files, run `python3 scripts/compact.py` and `python3 scripts/search.py`. The optional `python3 scripts/figures.py` rebuilds the illustration with Pillow and the Liberation Sans fonts.

## Contribute

Open an issue or pull request with a shorter pair, a stronger bound, a counterexample, a correction or a reference to prior work. For a construction, include ordered coordinates for the fixed ring and both moving rings, the total length, all three count comparisons and evidence for both topology claims. For an enumeration, include the search limits, symmetry reductions and reproducible commands.

The constructions, proofs, code and presentation were developed with substantial AI assistance. The work has not been externally peer reviewed or formally verified. Originality and the exact minimum remain unsettled.

[MIT license](LICENSE)
