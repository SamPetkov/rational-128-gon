# Rights and attribution

Samuil Petkov's [Hexagon article, version 1](https://hexagonmath.org/2612.02975v1), is distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The [public source archive](https://hexagonmath.org/src/2612.02975v1/files) includes the original appendix and verifier.

- [vertices.csv](anc/vertices.csv) transcribes the appendix's signed integer pairs into three columns without rounding.
- [verify.py](anc/verify.py) adapts the deposited verifier. It reads the CSV, optionally checks it against the TeX appendix and compares the numerical certificate with the Lean data.

The [article's provenance statement](https://hexagonmath.org/2612.02975v1) credits OpenAI Codex and Gemini 4 Neon for assistance with calculations, drafting, review and Lean proof development.

This repository grants no additional license for separately supplied code or documentation. Lean, Mathlib and their dependencies retain their respective licenses.
