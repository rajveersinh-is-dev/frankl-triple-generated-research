# Phase 3/4 — Pivot Decision & EG State of the Art

**Date:** 2026-10-21

## Pivot from Frankl

I invested substantial effort in Frankl's Union-Closed Set Conjecture:
- Built computation verifying Frankl for all union-closed families on universe n ≤ 4 (4960 families, zero violations).
- Verified Frankl for all families with sets of size ≤ 2 on universe ≤ 6 (trivial case).
- Explored the GENERATOR version for 3-element generators: strong computational evidence (16,000+ families, random + structured, zero violations, avg generator-containment ≤ 1/2 always, min ratio ~0.176). Star families achieve exactly 0.5 (tight).
- Reviewed full state of the art (Bruhn–Schaudt survey + West): doubletons case done (Sarvate–Renaud), largest set ≤ 7 done (Poonen), m ≤ 50 done computationally, best general bound Knill/Wójcik ~n/log n.

**Why pivot:** Frankl is heavily saturated (~50 papers); the easy cases are done; I have strong computational evidence for a 3-generator refinement but no clean proof, and it would be a modest special case at best. Per the mission, I should not sink the entire budget into a legendary crowded problem without an identifiable proof route.

## New target: Erdős–Gyárfás Conjecture

**Statement:** Every finite simple graph with minimum degree ≥ 3 contains a simple cycle whose length is a power of 2 (4, 8, 16, ...).

**Status:** OPEN (Erdős Problem #64; posed 1995; Erdős prize $100/$50).
- Verified open: bipartite cubic case explicitly open (Wikipedia, Tranquilli 2026 arXiv:2608.02675).
- Known true for: 3-connected cubic planar graphs (Heckman–Krakovski 2013), planar claw-free (Daniel–Shauger 2001), K_{1,m}-free w/ constraints (Shauger 1998), avg-degree exp(iterated log n) (Sudakov–Verstraëte 2008).
- Computational: verified all graphs ≤ 30 vertices (SAT), cubic bipartite ≤ 58 vertices (Tranquilli 2026, structural reduction + certified search).

**Open frontier:** bipartite cubic graphs (and general graphs > 30 vertices).

**Why EG:** elementary statement, verified open, graph computation feasible (cycle detection), open frontier is the bipartite cubic case, Tranquilli 2026 shows the method (structural reduction + certified search) which I can replicate/extend.

## Plan
1. Build Python computation: enumerate bipartite cubic graphs, detect cycle lengths, check for power-of-2 cycles, find "hardest" graphs (min power-of-2 cycle length).
2. Look for structural patterns; attempt a proof for a subclass or a structural theorem.
3. If no proof: document computation + state of the art honestly.
