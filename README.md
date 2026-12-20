# A Rational 128-Gon Near Reinhardt's Perimeter Bound

[Single-column PDF](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Original Hexagon record](https://hexagonmath.org/2612.02975v1)

**Samuil Petkov** · École normale supérieure, Université PSL

[Paper on Hexagon](https://hexagonmath.org/2612.02975v1) · [Integer data](anc/vertices.csv) · [Python verifier](anc/verify.py) · [Lean theorem](lean/Plane.lean) · [Kernel replay](lean/replay.txt)

How close can a polygon of diameter at most one come to Reinhardt's perimeter bound? For 128 vertices, the benchmark is $256\sin(\pi/256)$. The example here has rational coordinates and diameter strictly less than one. Its perimeter $L$ satisfies

$$
256\sin(\pi/256)-L \lt 3.942892261996575\times10^{-44}.
$$

The result gives an example. The exact maximum for 128 vertices remains open. The proof uses the rounded integer coordinates directly, so checking the example requires no numerical search.

## Check the numbers

Run this command from the repository root with Python 3.9 or later. It uses only the standard library.

```sh
python -I -B anc/verify.py
```

The [CSV file](anc/vertices.csv) contains the 65 pairs of integers printed in the appendix. Divide both coordinates by $10^{76}$ to obtain the vertices. Reflection in the horizontal axis supplies the other 63 points in reverse order.

The script checks all 8,128 distances between distinct vertices. It then verifies that each directed edge leaves the other 126 vertices strictly to its left. The perimeter comparison uses an integer lower bound for each of the 128 edge lengths and six successive cosine half-angle bounds. The script also compares those data with the integers in the Lean sources. See the [expected output](anc/verification.txt).

To compare the CSV directly with the printed appendix, download and extract the [version 1 source](https://hexagonmath.org/src/2612.02975v1/files). Pass the path to its main file as an additional argument.

```sh
python -I -B anc/verify.py --tex path/to/main.tex
```

## Check the proof

With [Elan](https://github.com/leanprover/elan) installed, use the commands below from the repository root. The [toolchain](lean/lean-toolchain) selects Lean 4.31.0. The [Lake configuration](lean/lakefile.toml) pins [Mathlib](https://github.com/leanprover-community/mathlib4/tree/fabf563a7c95a166b8d7b6efca11c8b4dc9d911f) and the [manifest](lean/lake-manifest.json) records the dependency revisions.

```sh
cd lean
lake exe cache get
lake build
for m in Witness Sine Gap Plane
do
  lake env leanchecker --verbose "$m" || exit 1
done
printf 'import Plane\n#print axioms SmallPolygon.certified_vertices\n' | lake env lean --stdin
```

| File | Main conclusion |
| --- | --- |
| [Witness.lean](lean/Witness.lean) | The integer points satisfy the distance and orientation tests. The sum of the integer edge bounds gives a lower bound for the perimeter. |
| [Sine.lean](lean/Sine.lean) | Rational upper bound on the trigonometric benchmark using Mathlib's half-angle identities. |
| [Gap.lean](lean/Gap.lean) | The difference between the benchmark and the perimeter satisfies the stated upper bound. |
| [Plane.lean](lean/Plane.lean) | The same conclusions hold for the explicit list in real Cartesian coordinates, including its grid, distinctness and reflection symmetry. |

The main theorem `SmallPolygon.certified_vertices` takes no hypotheses. The [recorded kernel replay](lean/replay.txt) gives the SHA-256 digest of each Lean source and the axiom reports. The theorem uses `propext`, `Classical.choice` and `Quot.sound`. The paper explains how the finite tests give convexity and the diameter bound for the whole polygon.

## Errata and deviations

[Version 1 comparison](docs/ERRATA-AND-DEVIATIONS.md) records zero errata and two differences in formulation. Lean checks the strict supporting-line and distance inequalities at vertices. It stores the coordinates as translated natural numbers.

## Citation and rights

Samuil Petkov, *A Rational 128-Gon Near Reinhardt's Perimeter Bound*, [Hexagon 2612.02975v1](https://hexagonmath.org/2612.02975v1), 16 December 2026. See [citation metadata](CITATION.cff) and [rights and attribution](RIGHTS.md).


## Reading copy

The [reading copy](paper/main.pdf) is a single-column edition by Samuil Petkov of the paper linked above. The layout, navigation and links have been updated, with minor editorial changes for clarity. This edition remains under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the Hexagon version for the original pagination and citation.
