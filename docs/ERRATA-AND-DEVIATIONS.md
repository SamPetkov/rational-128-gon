# Errata and deviations

The reference is [Hexagon 2612.02975v1](https://hexagonmath.org/2612.02975v1). Locations use the printed headings and the equation label in the [version 1 source](https://hexagonmath.org/src/2612.02975v1/files). We count a correction to a mathematical claim as an erratum and a change of representation or scope as a deviation. Each distinct change is counted once. We found no erratum affecting the perimeter estimate. The main theorem `SmallPolygon.certified_vertices` uses `propext`, `Classical.choice` and `Quot.sound` as recorded in the [axiom report](../lean/replay.txt).

| Source | Errata | Deviations |
| --- | ---: | ---: |
| Hexagon 2612.02975v1 | 0 | 2 |

## A Rational 128-Gon Near Reinhardt's Perimeter Bound

### Errata

None.

### Deviations

1. **Theorem, equation `eq:claim`, and Proof of the theorem.** The paper states the result for a convex polygon. In [Plane.lean](../lean/Plane.lean), `SmallPolygon.certified_vertices` proves that every vertex other than the two endpoints lies strictly to the left of each directed edge, and that all pairwise vertex distances are less than one. The paper explains why each edge is exposed on the convex hull and why the vertex distance bound also holds for convex combinations. Those two geometric implications are outside the Lean statement. The same theorem includes the perimeter estimate for the cyclic list.
2. **Appendix, Integer Coordinates of the 128-Gon, and Formal verification.** The paper prints 65 signed integer pairs and obtains the remaining 63 by reflection. The list `SmallPolygon.vertices` in [Witness.lean](../lean/Witness.lean) stores all 128 pairs after adding $D=10^{76}$ to each coordinate. The map `SmallPolygon.coord` in [Plane.lean](../lean/Plane.lean) divides by $D$ and subtracts one. This changes the storage convention and leaves the points unchanged.

### Proof route

The [integer verifier](../anc/verify.py) recomputes each edge's rounded length. In [Witness.lean](../lean/Witness.lean), `SmallPolygon.length_floor` needs only the one-sided inequalities obtained by squaring the supplied lower bounds. The [half-angle proof](../lean/Sine.lean) similarly checks rational inequalities. The verifier compares the actual integer data used by both routes.

### Outside scope

The search for the coordinates, Reinhardt's universal inequality, the historical comparison with a previously reported perimeter and global optimality are outside this certificate.
