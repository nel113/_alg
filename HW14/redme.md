# Week 14 Homework: Untyped Lambda Calculus in Lean 4

## Overview
This project formalizes the **Untyped Lambda Calculus** in **Lean 4** using De Bruijn indices, implements capture-avoiding substitution and normal-order $\beta$-reduction, and proves reduction properties for classic combinators and Church Booleans.

## Features Implemented
- **Syntax (`Term`):** Inductive representation of variables (`var`), lambda abstractions (`abs`), and function applications (`app`) using De Bruijn indices.
- **Evaluation (`shift`, `subst`, `betaReduce`, `step`, `eval`):** Index shifting, variable substitution, single-step normal-order reduction, and fuel-bounded evaluation.
- **Combinators & Church Booleans:** Definitions for `I`, `K`, `KI`, and `churchIf`.
- **Machine-Checked Proofs (`theorem`):** Formal proofs verified by Lean's kernel (`id_reduces`, `k_reduces`, `ki_reduces`, `church_if_true`, `church_if_false`).

## How to Run
```bash
lean --run HW14/lambda_calculus.lean