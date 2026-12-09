/-- Untyped Lambda Calculus using De Bruijn indices -/
inductive Term where
  | var : Nat → Term          -- Variable by De Bruijn index
  | abs : Term → Term         -- Lambda abstraction (λ. body)
  | app : Term → Term → Term  -- Function application (t1 t2)
  deriving Repr, BEq

open Term

/-- Shift free variables with index >= cutoff by d -/
def shift (d : Int) (cutoff : Nat) : Term → Term
  | var k =>
    if k >= cutoff then
      var (Int.toNat (Int.ofNat k + d))
    else
      var k
  | abs t => abs (shift d (cutoff + 1) t)
  | app t1 t2 => app (shift d cutoff t1) (shift d cutoff t2)

/-- Substitute term `s` for variable index `j` in `t` -/
def subst (j : Nat) (s : Term) : Term → Term
  | var k => if k == j then s else var k
  | abs t => abs (subst (j + 1) (shift 1 0 s) t)
  | app t1 t2 => app (subst j s t1) (subst j s t2)

/-- Beta-reduction helper: (λ. t1) t2 -> t1[0 := t2] -/
def betaReduce (body arg : Term) : Term :=
  shift (-1) 0 (subst 0 (shift 1 0 arg) body)

/-- Single-step normal-order reduction -/
def step : Term → Option Term
  | app (abs t1) t2 => some (betaReduce t1 t2)
  | app t1 t2 =>
    match step t1 with
    | some t1' => some (app t1' t2)
    | none =>
      match step t2 with
      | some t2' => some (app t1 t2')
      | none => none
  | abs t =>
    match step t with
    | some t' => some (abs t')
    | none => none
  | var _ => none

/-- Multi-step evaluator with a fuel limit to guarantee termination -/
def eval : Nat → Term → Term
  | 0, t => t
  | fuel + 1, t =>
    match step t with
    | some t' => eval fuel t'
    | none => t

-- ==========================================
-- Classic Combinators & Church Booleans
-- ==========================================

/-- Identity combinator: I = λx. x -/
def combI : Term := abs (var 0)

/-- Constant combinator (Church True): K = λx. λy. x -/
def combK : Term := abs (abs (var 1))

/-- Second-projection combinator (Church False): KI = λx. λy. y -/
def combKI : Term := abs (abs (var 0))

/-- Church If-Then-Else: λp. λa. λb. p a b -/
def churchIf : Term := abs (abs (abs (app (app (var 2) (var 1)) (var 0))))

-- ==========================================
-- Formal Proofs (Theorems)
-- ==========================================

/-- Theorem 1: Applying Identity to a variable reduces to that variable -/
theorem id_reduces : eval 10 (app combI (var 5)) = var 5 := by
  rfl

/-- Theorem 2: K x y reduces to x -/
theorem k_reduces : eval 10 (app (app combK (var 1)) (var 2)) = var 1 := by
  rfl

/-- Theorem 3: KI x y reduces to y -/
theorem ki_reduces : eval 10 (app (app combKI (var 1)) (var 2)) = var 2 := by
  rfl

/-- Theorem 4: Church If with True selects the first branch -/
theorem church_if_true :
    eval 20 (app (app (app churchIf combK) (var 7)) (var 8)) = var 7 := by
  rfl

/-- Theorem 5: Church If with False selects the second branch -/
theorem church_if_false :
    eval 20 (app (app (app churchIf combKI) (var 7)) (var 8)) = var 8 := by
  rfl

-- ==========================================
-- Main Executable Entry Point
-- ==========================================

def main : IO Unit := do
  IO.println "=== Untyped Lambda Calculus in Lean 4 ==="
  IO.println s!"I (var 5)           => {repr (eval 10 (app combI (var 5)))}"
  IO.println s!"K (var 1) (var 2)   => {repr (eval 10 (app (app combK (var 1)) (var 2)))}"
  IO.println s!"KI (var 1) (var 2)  => {repr (eval 10 (app (app combKI (var 1)) (var 2)))}"
  IO.println s!"If True 7 8         => {repr (eval 20 (app (app (app churchIf combK) (var 7)) (var 8)))}"
  IO.println s!"If False 7 8        => {repr (eval 20 (app (app (app churchIf combKI) (var 7)) (var 8)))}"
