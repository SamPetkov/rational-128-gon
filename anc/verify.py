"""Verify the appendix data and compare them with the Lean certificate.

Adapted from Samuil Petkov, Hexagon 2612.02975v1, anc/verify.py (CC BY 4.0).
This version accepts a CSV extract and checks Lean data. An optional --tex
argument compares the extract with the paper. All calculations use integers.
"""

import argparse
import csv
from math import isqrt
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
D = 10**76
C = 394289226199657417658528934874590


def require(test, error):
    if not test:
        raise ArithmeticError(error)


def vertices(tex):
    with (ROOT / "anc" / "vertices.csv").open(newline="", encoding="utf-8") as data:
        reader = csv.reader(data)
        require(next(reader) == ["j", "X", "Y"], "CSV header")
        rows = [tuple(row) for row in reader]
    require([int(i) for i, _, _ in rows] == list(range(65)), "appendix indices")
    if tex is not None:
        source = tex.read_text(encoding="utf-8")
        printed = re.findall(r"\\vertexpair\{(\d+)\}\{(-?\d+)\}\{(-?\d+)\}", source)
        require(rows == printed, "CSV differs from the TeX appendix")
        require("C=" + str(C) in source, "printed constant")
    points = [(int(x), int(y)) for _, x, y in rows]
    points += [(x, -y) for x, y in points[63:0:-1]]
    require(len(points) == len(set(points)) == 128, "vertex count or duplication")
    require(all((x, -y) == points[-i] for i, (x, y) in enumerate(points)), "reflection")
    return points


def geometry(points):
    sides = pairs = 0
    floors = []
    for j, (x, y) in enumerate(points):
        k = (j + 1) % 128
        dx, dy = points[k][0] - x, points[k][1] - y
        floors.append(isqrt(dx * dx + dy * dy))
        for i, (u, v) in enumerate(points):
            if i > j:
                require((x - u)**2 + (y - v)**2 < D * D, ("distance", j, i))
                pairs += 1
            if i != j and i != k:
                require(dx * (v - y) > dy * (u - x), ("orientation", j, k, i))
                sides += 1
    require((pairs, sides) == (8128, 16128), "incomplete enumeration")
    print("128 distinct vertices with reflection,", pairs, "distances and", sides, "orientations verified.")
    return floors


def compare_data(points, floors, B, cosines):
    # This compares literal integers. The Lean kernel checks their use in the proof.
    witness = (ROOT / "lean" / "Witness.lean").read_text(encoding="utf-8")
    trig = (ROOT / "lean" / "Sine.lean").read_text(encoding="utf-8")
    pairs = re.search(r"def vertices : List Pt := \[([^\]]*)\]", witness)
    require(pairs is not None, "vertex list missing in Witness.lean")
    encoded = re.findall(r"\((\d+),\s*(\d+)\)", pairs[1])
    require([(int(x) - D, int(y) - D) for x, y in encoded] == points, "Lean coordinates")
    lengths = re.search(r"def floors : List ℕ := \[([^\]]*)\]", witness)
    require(lengths is not None, "floor list missing in Witness.lean")
    require([int(x) for x in lengths[1].split(",")] == floors, "Lean edge lengths")
    require("def D : ℕ := 10^76\n" in witness, "Lean denominator")
    require(f"def L : ℕ := {sum(floors)}\n" in witness, "Lean perimeter numerator")
    require(f"def B : ℕ := {B}\n" in trig, "Lean upper numerator")
    half_angles = re.findall(r"\((\d+) : ℝ\)\s*/ 10\^80 ≤ cos", trig)
    require([int(v) for v in half_angles] == cosines, "Lean half-angle numerators")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tex", type=Path, help="also check the appendix of main.tex")
    points = vertices(parser.parse_args().tex)
    floors = geometry(points)
    N = sum(floors)
    A = 10**80
    b = 0
    cosines = []
    for _ in range(6):
        b = isqrt(A * (A + b) // 2)
        cosines.append(b)
    B, rem = divmod(N + C, 10**6)
    require(rem == 0 and B > 0, "upper numerator")
    require(256**2 * (A - b) * 10**140 <= 2 * A * B**2, "half-angle bound")
    require(C * 10**59 < 3942892261996575 * D, "perimeter bound")
    compare_data(points, floors, B, cosines)
    print("N =", N)
    print("B =", B)
    print("PASS 256 sin(pi/256) - L <= C / 10^76 < 3.942892261996575e-44")


if __name__ == "__main__":
    main()
