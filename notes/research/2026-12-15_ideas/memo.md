# Ideas, 2026-12-15 (screened against TRIED_LOG and BARRIERS_INDEX before writing)

## 0. Where the difficulty sits (restated)
Polynomial methods over F_p turn *vanishing* into *lower* bounds (Rédei, Blokhuis, Ball, Nullstellensatz). The
#1159 constraint is an *upper* bound on line multiplicities (|S ∩ ℓ| ≤ C), with C < p fixed. Upper multiplicity
constraints are invisible to vanishing arguments; moments see them only through the window (Bhatia–Davis on
support [1, C] gives a ∈ [(C − √(C² − 4C))/2, (C + √(C² − 4C))/2], a single point a = 2 at C = 4). Every idea below
is judged by whether it converts the upper bound into something a vanishing argument can see.

## 1. Near-two-character view of C = 4 — already a dead end (BARRIERS_INDEX row 40, wave 28)
In the C = 4 window at most about 3p lines have load 2 or 3, so S is of type (1,4) up to O(p) exceptional lines.
Since 1 ≡ 4 (mod 3) and the incidence matrix is invertible mod 3 when 3 ∤ p(p+1), one gets
1_S ≡ α + β·E (mod 3), E(P) = weighted number of exceptional lines through P. Rediscovered independently here; the
repository already showed the exact form is the moment identity I1 (automatic), the robust form is false at p = 13
and the absolute form implies A03. Not a route.

## 2. Higher-dimensional siblings — untried here (no occurrence of PG(3,·) in TRIED_LOG / BARRIERS_INDEX)
Define c₃(p) as the least C such that some S ⊂ PG(3,p) meets every **line** of PG(3,p) in 1..C points, and
c₃ᴴ(p) for **planes** instead of lines.
- **Slicing lemma.** If S works for lines in PG(3,p), then S ∩ π works for lines in every plane π. Hence
  c₃(p) ≥ c(PG(2,p)), and a NO answer for PG(2,p) gives NO for lines in PG(3,p). So "c₃(p) → ∞" is a *weaker*
  statement than the target NO, possibly provable first; it would be a partial result in the right direction.
  Extra structure available in 3D: every plane section must itself be a (1..C)-set, |S| ≈ a·p² with the same moment
  window (E X = a, Var X = a), and S is a line-blocking set of PG(3,p) much larger than the Bose–Burton bound
  p² + p + 1 (small minimal line-blocking sets of PG(3,p) are planes; S, of size ≈ 2p² at C = 4, is outside the
  "small" range, as in the plane case).
- **Projection lemma.** If S works for planes in PG(3,p) and V ∉ S, projecting from V gives a *multiset* in
  PG(2,p) meeting every line in 1..C points counted with multiplicity (planes through V ↔ lines of the quotient
  plane). So YES for planes in 3D gives YES for the weighted planar problem.
- Small cases are free from the paper: c(PG(2,13)) = 5 gives c₃(13) ≥ 5.
Risk: the 3D line problem may be exactly as hard (each slice is the planar problem). Cheap first steps: (a) compute
c₃(p) for p = 2, 3 (and 5 if feasible) by SAT; (b) look for a 3D obstruction that uses two plane sections through a
common line (the line's load is shared, a coupling with no planar analogue).

## 3. Complement / t-fold view — known regime, recorded for completeness
P \ S is a (p + 1 − C)-fold blocking set; Ball's (t + ½)(p + 1) bound needs t < p/2, whereas here t ≈ p, which is
the (k, C)-arc regime (W38). No new information.

## 4. Second pass, same evening (each idea screened before writing)
- **Symbolic-power relaxation — killed here.** R_S · R_{P∖S} = Moore determinant M (product of all point forms), so
  R_{P∖S} is a form of degree N − s vanishing to order ≥ p + 1 − C at every rational point of the dual plane. Dropping
  "product of linear forms" gives a commutative-algebra relaxation (initial degree of the symbolic power I^{(m)} of the
  ideal of all F_p-points, m = p + 1 − C). It is useless: products of m generators (x^p y − x y^p, …) already have degree
  (p + 1)m ≤ N − s whenever s ≤ (C − 1)p + C, which holds at s ≈ 2p for C ≥ 3. Do not run it.
- **Discrepancy rounding / Spencer / Lovett–Meka** — already W12-flat, W26-meta-spencer (Θ(log q) barrier).
- **Symmetric (PGL-invariant) Lasserre / flag SDP, uniform in p** — already W5-sdp, W39, W33; blocked by the
  W19 Tarski–Seidenberg barrier (≤ 6-point polynomial-in-q certificates cannot exist, because 3^r planes satisfy every
  counting axiom).
- **Combinatorial Nullstellensatz / permanent lemma on 0/1 vectors** — tautological (multilinear reduction of
  Π_ℓ Π_{v=1..C}(L_ℓ − v) is inclusion–exclusion of the indicator); W13 Th. 2 already gives the mod-p form.
- **Non-classical curves (Stöhr–Voloch, Hefez–Voloch) as the prime/3^r separator** — already W44, W54, W18 area.
- **Cyclotomic field descent (B. Schmidt; the tool behind circulant-Hadamard and Barker nonexistence)** — no
  occurrence in the log. Applies only where a norm equation X·X̄ = n holds, i.e. to Singer-invariant sets (the class
  K_Singer of W60), not to arbitrary S. Close to W60's untried variant "Stickelberger plus Galois structure of the single
  orbit". Low priority; the Singer track is closed as a route to the full problem.

**Compass (from W19, restated):** any proof must use a property that holds at every prime and fails at q = 3^r,
where cap-4 sets exist. Counting, moments, SDP, discrepancy and weight-linear p-adic tools all treat p and 3^r alike.

## 5. First computations for §2 (compute/c3_pg3/README.md)
c₃(2) = 3, c₃(3) = 4 = p + 1 (> c(PG(2,3)) = 3; two exact searches), c₃(5) = 4 (= planar value), 4 ≤ c₃(7) ≤ 6.
So the 3D sibling is strictly harder at p = 3 but not at p = 5. Literature to check first: line-blocking sets of
PG(3,q) that contain no line (they are exactly the C = q case).
