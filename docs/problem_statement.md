# Problem Statement — Frankl's Union-Closed Set Conjecture

## Conjecture (Frankl, 1979)

Let $\mathcal F$ be a finite family of finite subsets of a finite
universe $U$. Suppose:

1. **Union-closed:** $\forall A, B \in \mathcal F:\; A \cup B \in \mathcal F$.
2. **Non-degenerate:** $\mathcal F \neq \{\emptyset\}$ (i.e., $\bigcup
   \mathcal F \neq \emptyset$).

Then:
\[
  \exists x \in U \;\; \text{such that}\;\;
  |\{A \in \mathcal F : x \in A\}| \geq \frac{|\mathcal F|}{2}.
\]

## Quantifiers (explicit)

$\forall$ finite universes $U$;
$\forall$ finite families $\mathcal F \subseteq \mathcal P(U)$;
IF ($\mathcal F$ union-closed) AND ($\mathcal F \neq \{\emptyset\}$)
THEN $\exists x \in U$ with $\deg(x) \geq |\mathcal F|/2$.

## Definitions

- **Frequency / degree:** $\deg(x) = |\{A \in \mathcal F : x \in A\}|$.
- **Abundant element:** $\deg(x) \geq |\mathcal F|/2$.
- **Generator (basis set):** member not expressible as a union of two strictly smaller members.
- **Triple-generated family:** every member is a union of 3-element sets.

## Status

OPEN (verified via Wikipedia, Bruhn–Schaudt arXiv:1309.3297, Doug West's
open problems page, UnsolvedMath). Known partial results cover doubletons,
largest set $\leq 7$, $|\mathcal F| \leq 50$ (computation), and various
lattice/graph classes.

## Target of this work

Proved: Frankl holds for triple-generated union-closed families
(see proofs/main_proof.md). Original conjecture remains open.
