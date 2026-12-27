# Week 12 Homework: Theory of Computation

## AI Usage Disclosure
This `README.md` was written and structured with assistance from **Gemini (AI)**.

## Overview
This note summarizes the key ideas from the course materials on **Theory of Computation** (*Mathematics, Languages, Machines, and Programs*), tracing the historical progression from the foundations of mathematics to modern computers.

---

## Stage 1: Foundations of Mathematics & Defining Computability (Chapters 01–04)

| Chapter | Key Figure & Concept | Significance in Theory of Computation |
| :--- | :--- | :--- |
| **01 – Hilbert's Problem** | **David Hilbert**<br>Formalism & the *Entscheidungsproblem* | In 1900, Hilbert proposed formalizing all of mathematics and asked whether a mechanical procedure exists to decide the truth of any mathematical statement—the foundational question of computer science. |
| **02 – Gödel's Theorem** | **Kurt Gödel**<br>Incompleteness Theorems & Gödel Numbering | In 1931, Gödel proved that any consistent axiomatic system powerful enough for basic arithmetic contains true statements that can neither be proved nor disproved within the system, showing Hilbert's dream of complete formalization is impossible. |
| **03 – Church's Functions** | **Alonzo Church**<br>Lambda Calculus ($\lambda$-calculus) | Defined computability through pure function abstraction and substitution, laying the theoretical foundation for modern functional programming (Lisp, Haskell, and Python `lambda`). |
| **04 – Turing's Machine** | **Alan Turing**<br>Turing Machine & the Halting Problem | Modeled computation abstractly using an infinite tape, a read/write head, and state transitions. Introduced the **Universal Turing Machine** (the stored-program concept) and proved the **Halting Problem** is undecidable. |

---

## Stage 2: Formal Languages, Complexity & Real Computers (Chapters 05–08)

* **05 – Chomsky's Grammar:** Noam Chomsky introduced the **Chomsky Hierarchy**, classifying formal grammars into four levels from weakest to strongest, each corresponding to a specific abstract machine:
  1. **Regular Grammar** ↔ **Finite State Machine (FSM)** — simplest to parse efficiently, lowest expressive power.
  2. **Context-Free Grammar** ↔ **Pushdown Automaton (PDA)** — the basis for modern programming language parsers.
  3. **Context-Sensitive Grammar** ↔ **Linear Bounded Automaton (LBA)**.
  4. **Recursively Enumerable Grammar** ↔ **Turing Machine** — recognizes all languages computable by a Turing machine, linking Chapter 04's machine model to Chapter 05's grammar theory.
* **06 – Cook's Proof:** Stephen Cook (and Leonid Levin) established the **Cook–Levin Theorem**, proving that the **Boolean Satisfiability Problem (SAT)** is the first **NP-Complete** problem. This shifted the focus of computation theory from *"what can be computed?"* (**computability**) to *"how fast can it be computed?"* (**complexity: P vs. NP**).
* **07 – Von Neumann's Report:** John von Neumann wrote the *First Draft of a Report on the EDVAC*, translating Turing's Universal Machine and Boolean logic into a practical hardware blueprint (ALU, control unit, memory, and I/O) based on the **stored-program architecture**.
* **08 – From Language to Machine:** Ties the whole course together by showing how high-level source code written by humans is transformed—via lexical analysis, parsing, and compilation/interpretation—into machine instructions executed by von Neumann hardware.
* **A1 – References:** Classic papers, biographies, and textbooks on the theory of computation.