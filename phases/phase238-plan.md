# Phase 238 | Constrained winding response

Use the Phase 237 O(4) action conditioned on zero boundary degree in every
cell. Each Markov proposal is a block of unconstrained sweeps or its adjoint
with equal probability. Reject the entire proposal on any defect. Check
conservation again at measurement. Track acceptance, starts and mixing.

Match L^2 times the helicity modulus (normalized to beta for perfect alignment)
on L=6,8,10 using independent pilots anchored at L=10 near beta=1.2.
Require production means within 5% of the anchor. This is a finite-volume
scale choice. No alpha input. Check modes 1 and 2, both transverse and
longitudinal. Average the current over the invariant target measure using
independent random poles per configuration. Use distinct-pole cross power
to remove finite orientation noise and compare to single-pole power.
Require a resolved positive response stable under refinement and current
choice before considering any electromagnetic interpretation. Report
chain-level uncertainty and failures, including poor acceptance or mixing.
