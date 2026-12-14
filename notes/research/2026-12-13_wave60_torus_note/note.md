# Split-torus-invariant $(1..C)$-sets in $\mathrm{PG}(2,p)$ with unbounded index

Status: research memo (restricted-class note), reviewed (review.md; required edits E1–E3 applied in place); correct restricted-class result for split-torus (near-)invariant sets; superseded as the deliverable by `paper/torus_note.tex` (see deepen.md, review_deepen.md). Not a route to proof. Cites AGY (arXiv:2510.15332, DCC 94 (2026) 217).

*Internal note, Paris, 13 December 2026. Not a submission.*

**Status.** Restricted-class results only. Nothing here bounds $c(\mathrm{PG}(2,p))$ for general point sets.
The case "index $e$ and width $t$ both bounded" is due to Asgarli–Ghioca–Yip [AGY] and is **not claimed**.
Every statement carries one of the labels **solid** (complete proof here; outside inputs are quoted with a
reference), **solid (exact certificate)** (complete proof except a finite exact computation, reproducible with the
scripts listed in §12), **sketch**, **data**.

---

## Abstract

Let $p$ be a prime and let $H$ be a subgroup of the diagonal torus of $\mathrm{PGL}(3,p)$. Every cyclic such $H$
is, after a coordinate permutation, the index-$e$ subgroup $H^{(e)}_{s,t}$ of
$H_{s,t}=\{\mathrm{diag}(a^s,a^t,1)\}$ with $\gcd(s,t)=1$. Its orbits on points off the coordinate triangle are
$1/e$-fractions of the curves $y^s=\kappa x^t$. We show that the factorial moments of the line loads of an
$H$-invariant set, averaged over lines missing the three vertices, agree with those of a Poisson variable up to
order $t$, with an explicit error $5(j+4)\,t^j e^{j-1}\mu^j p^{-1/2}$ (Theorem B), improved to
$5(j+4)\,t^j(1+\Phi_j)\mu^jp^{-1/2}$ for spread-out profiles (Theorem B$^\flat$). Combined with an exact
certificate that a law on $\{1,\dots,C\}$ cannot have $j_0(C)$ Poisson factorial moments
($j_0=4,6,8$ for $C\le 7,\ \le 11,\ \le 14$), this gives: for $4\le C\le 14$, $t\ge j_0(C)$ and
$t^{j_0}e^{j_0-1}\le \kappa(C)\sqrt p$ (explicit $\kappa(C)$), no $H$-invariant set meets every line in between
$1$ and $C$ points (Corollary C), and no $(1..C)$-set is within Hamming distance $\delta(C)p$ of such a set,
with explicit $\delta(C)$ (Theorem R$^*$). A Bonferroni argument gives
$C\ge\min\{(t-1)/\mathrm{e}^2,\ \tfrac1{25}\log p/\log(te\log p),\ (p-1)/(et)\}$ for every invariant $(1..C)$-set,
$p\ge \mathrm e^{80}$ (Theorem D). Primality enters only through the characteristic condition $p\nmid st(t-s)$ (in prime fields implied by
$p>t$), used in the monodromy Lemmas M1, M2 and for tameness in Lemma W, hence in the hypotheses of B, C and D; over $\mathbb F_{3^r}$ the $H_{1,3}$-invariant two-curve sets are $(1..4)$-sets for every odd $r$,
which shows that this hypothesis cannot be dropped.

---

## 1. Setting and notation

- $p$ prime, $n=p-1$, $g$ a generator of $\mathbb F_p^*$, $D_e=(\mathbb F_p^*)^e$ for $e\mid n$ (index $e$).
- $T=\{\mathrm{diag}(x,y,1)\}\cong(\mathbb F_p^*)^2$ the diagonal torus of $\mathrm{PGL}(3,p)$.
  $V=\{(1{:}0{:}0),(0{:}1{:}0),(0{:}0{:}1)\}$ the vertices; the *sides* are the three lines joining them;
  *torus points* are the $n^2$ points $(x{:}y{:}1)$ with $xy\ne0$.
- A line is *generic* if it contains no vertex, i.e. $y=\alpha x+\beta$ with $\alpha\beta\ne0$; there are $n^2$
  generic lines.
- For $1\le s<t$ with $\gcd(s,t)=1$: $H_{s,t}=\{h_a=\mathrm{diag}(a^s,a^t,1):a\in\mathbb F_p^*\}$ (cyclic of
  order $n$, since $a\mapsto h_a$ is injective when $\gcd(s,t)=1$), and $H=H^{(e)}_{s,t}=\{h_a:a\in D_e\}$, of
  index $e$ in $H_{s,t}$ and order $n/e$. We call $t$ the *width* and $e$ the *index*.
- **Curves.** The map $\tilde\kappa:T\to\mathbb F_p^*$, $(x,y)\mapsto y^sx^{-t}$ is a surjective homomorphism
  (surjective because $\gcd(s,t)=1$) with kernel $H_{s,t}$. So the $H_{s,t}$-orbits on torus points are the $n$
  curves $C_\kappa=\{y^s=\kappa x^t\}$, $\kappa\in\mathbb F_p^*$. Fix integers $u,v$ with $sv-tu=1$; then
  $a\mapsto(\kappa^ua^s,\kappa^va^t)$ is a bijection $\mathbb F_p^*\to C_\kappa$ (*canonical base point*
  $(\kappa^u,\kappa^v)$). The $H$-orbits on $C_\kappa$ are the $e$ classes of the parameter $a$ in
  $\mathbb Z_e:=\mathbb F_p^*/D_e$.
- **Profile.** For an $H$-invariant set $S_0$ of torus points let $B_\kappa\subset\mathbb Z_e$ be the set of classes
  $[a]$ with $(\kappa^ua^s,\kappa^va^t)\in S_0$, $\beta_\kappa=|B_\kappa|/e\in[0,1]$, and
  $\mu=\sum_\kappa\beta_\kappa=|S_0|/n$.
- **Moments.** $(x)_j=x(x-1)\cdots(x-j+1)$ and $M_j(S)=n^{-2}\sum_{\ell\text{ generic}}(|\ell\cap S|)_j$.
- A *$(1..C)$-set* is a point set $S$ with $1\le|\ell\cap S|\le C$ for every line $\ell$.
- $\mathrm e=2.718\ldots$ is Euler's number; the letter $e$ always denotes the index.

**Lines in torus coordinates.** For $\lambda\in\mathbb F_p^*$, $h_\lambda$ maps the line $y=\alpha x+\beta$ to
$y=\lambda^{t-s}\alpha x+\lambda^t\beta$; this action on generic lines is free ($\lambda^{t-s}=\lambda^t=1$
forces $\lambda=1$). The map $(\alpha,\beta)\mapsto\beta^{t-s}\alpha^{-t}$ is a surjective homomorphism
$(\mathbb F_p^*)^2\to\mathbb F_p^*$ whose kernel has $n$ elements and contains the $n$-element orbit
$\{(\lambda^{t-s},\lambda^t)\}$, so its fibres are exactly the $H_{s,t}$-orbits. Fix integers $u',v'$ with
$u'(t-s)-v't=1$ and put $\ell_0(\gamma)=(\gamma^{v'},\gamma^{u'})$; then
$\beta^{t-s}\alpha^{-t}=\gamma$ on $\ell_0(\gamma)$. Hence **every generic line is $h_\lambda\ell_0(\gamma)$ for a
unique $(\lambda,\gamma)\in(\mathbb F_p^*)^2$**. Since $C_\kappa$ is $h_\lambda$-stable,
$C_\kappa\cap h_\lambda\ell_0(\gamma)=h_\lambda(C_\kappa\cap\ell_0(\gamma))$, and $h_\lambda$ multiplies the
parameter $a$ by $\lambda$. The parameters of $C_\kappa\cap\ell_0(\gamma)$ are the roots in $\mathbb F_p^*$ of

$$P_\kappa(a)=\kappa^va^t-\kappa^u\gamma^{v'}a^s-\gamma^{u'}. \tag{1.1}$$

---

## 2. Comparison with Asgarli–Ghioca–Yip and with earlier internal work

[AGY] = S. Asgarli, D. Ghioca, C. H. Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2,
30 Sep 2026), Des. Codes Cryptogr. 94 (2026), Paper 217. Statements, with their hypotheses:

- **AGY Thm 1.2.** $q$ odd: there is an absolute $c_0>0$ such that no blocking set of $\mathrm{PG}(2,q)$ is a union
  of fewer than $c_0\log q$ geometrically irreducible conics.
- **AGY Thm 1.3.** $d\ge3$ fixed; the least number $\ell(q)$ of curves of degrees in $\{2,\dots,d\}$ whose union is
  blocking tends to $\infty$ as $q\to\infty$ over prime powers of characteristic $>d$ (no rate).
- **AGY Thm 3.1.** A plane curve of total degree $\tilde d$ over $\mathbb F_q$ all of whose geometrically
  irreducible components have degree $\ge2$ and are reflexive has non-blocking $\mathbb F_q$-points for $q$ large in
  terms of $\tilde d$ (no parity hypothesis in the statement; "$q$ odd" is the standing assumption of their §3). The
  proof (Entin's Chebotarev count, their Thm 3.2 and eqs. (3.1)–(3.2)) gives a positive proportion
  $\prod_i1/d_i$ of skew lines, with a non-explicit error depending on $\tilde d$.
- **AGY Thm 1.4.** About $c_d\log q$ curves of degree $d$ do block. Their explicit family (§5) is a pencil of
  vertical translates $y=x^d-\alpha$ (unipotent symmetry), not torus orbits.
- The v2 text contains no torus, Singer, subgroup, invariance, cyclic-group or moment statement.

**How the present class sits relative to AGY.** An $H^{(e)}_{s,t}$-invariant set $S$ with $C<(p-1)/(et)$ lies in
$V\cup W$, where $W$ is the union of the curves $C_\kappa$ that $S$ meets (§8, step 1). These curves are rational,
geometrically irreducible, of degree $t$, reflexive for $p>t$. The number of curves met is at most $e\mu$, with $\mu\le Cn/(n-1)$,
and at most $\mu/\theta$ if every curve met carries a fraction $\ge\theta$ of its points.

| case | status |
|---|---|
| $e$ and $t$ bounded | $W$ has bounded total degree: **AGY's class** (Thm 3.1 applied to $W$, then subsets of non-blocking sets are non-blocking; to keep the vertices one uses the positive proportion of skew lines from the *proof* of Thm 3.1, or Lemmas M2 + W below). **Not claimed.** The effective form is the internal W28 Cor. K\*e. |
| $t$ bounded, $e$ unbounded, every curve met filled to a fraction $\ge\theta>0$ ($\theta$ fixed) | at most $C/\theta$ curves: again **AGY's class**. **Not claimed** (the corresponding case of Corollary C$^\flat$ is only an effective form). |
| $e\to\infty$ and the number of curves met unbounded, or $t\to\infty$ | total degree unbounded; AGY's statements do not apply, and the proportion $\prod 1/d_i$ in their proof tends to $0$. **This is the only regime claimed**, asymptotically (and with explicit constants) for $p$ prime. |

Two further differences: (i) AGY's conclusion is "not blocking"; ours is "no $(1..C)$-set", and the upper cap
$C$ is used essentially: AGY Thm 1.4 shows that, for bounded degree, unboundedly many curves can block in general
(for torus orbits $y^s=\kappa x^t$ this is not known from AGY). (ii) All our constants are explicit.

**Internal antecedents** (repository): W28 Theorem K\*/Cor. K\*e (effective bounded-index case, needs
$et=o(\log p)$); the moment-LP + Bonferroni scheme of W28 §4 Prop. S (for Singer subgroups, conditional on a
Jacobi-phase conjecture J); Theorem B below is the unconditional split-torus analogue of W28 Conjecture $J_j$, and
the exact certificate of §7 replaces the floating-point scan of W28. Lemma M1 is classical in substance
(S. D. Cohen 1980, Galois groups of trinomials; recalled, not re-read). The present note collects and corrects the
wave-59 torus memos (W59-S1-torus, deepen, deepen2) and their three reviews.

---

## 3. Which subgroups occur (Proposition A) — solid

**Proposition A.** Let $S$ be a $(1..C)$-set of $\mathrm{PG}(2,p)$, $C\le p$, invariant under $H\le T$.
1. (A1) Each of the three homology subgroups $H\cap\{\mathrm{diag}(1,y,1)\}$, $H\cap\{\mathrm{diag}(x,1,1)\}$,
   $H\cap\{\mathrm{diag}(x,x,1)\}$ has order $\le C$.
2. (A2) $|H|\le Cn$, and $H\cong\mathbb Z_a\times\mathbb Z_b$ with $b\mid a$, $b\le C$; so $H$ has a cyclic
   subgroup of index $\le C$, and $S$ is invariant under it.
3. (A3) A cyclic $H\le T$ of order $n/e$ is, after a permutation of coordinates, $H^{(e)}_{s,t}$ for some
   $0\le s<t$ with $\gcd(s,t)=1$; $s=0$ gives a homology group, excluded by (A1) when $n/e>C$.

*Proof.* (A1) Take $G=H\cap\{\mathrm{diag}(1,y,1)\}$, a group of homologies with centre $Z=(0{:}1{:}0)$ and axis
$y=0$; the other two cases follow by permuting coordinates. On a line through $Z$, the points other than $Z$ and
the axis point form free $G$-orbits. If some such point lies in $S$, that line meets $S$ in $\ge|G|$ points, so
$|G|\le C$. Otherwise $S\subset\{Z\}\cup\{y=0\}$; the axis carries $\le C<p+1$ points of $S$, so it has a point
$Q\notin S$, and any line through $Q$ other than the axis and $QZ$ misses $S$, a contradiction.
(A2) The kernel of the projection $H\to\mathbb F_p^*$, $\mathrm{diag}(x,y,1)\mapsto x$, is the first homology
group, of order $\le C$; so $|H|\le Cn$. As a subgroup of $\mathbb Z_n^2$, $H\cong\mathbb Z_a\times\mathbb Z_b$
with $b\mid a$. Its $b$-torsion has order $b^2$ and lies in the $b$-torsion $\mu_b\times\mu_b$ of $T$, also of
order $b^2$; so $H\supseteq\mu_b\times\mu_b\supseteq\{\mathrm{diag}(1,y,1):y\in\mu_b\}$ and $b\le C$ by (A1).
(A3) Let $H=\langle\mathrm{diag}(g^x,g^y,1)\rangle$ have order $m=n/e$. Its entries lie in the subgroup of order
$m$ of $\mathbb F_p^*$, which is $D_e$, so $e\mid x,y$. Write $x_0=x/e$, $y_0=y/e$; $\gcd(x_0,y_0,n/e)=1$ because
the order is $n/e$. For each prime $\ell\mid n$ with $\ell\nmid n/e$ choose $k\bmod\ell$ with
$x_0+k\,n/e\not\equiv0$; by the Chinese remainder theorem there is $k$ with $\gcd(x_0+kn/e,\ y_0,\ n)=1$, and
$h_0=\mathrm{diag}(g^{x_0+kn/e},g^{y_0},1)$ has order $n$ and $h_0^e$ generates $H$. An order-$n$ cyclic subgroup of
$T$ is described by its exponent triple $(x',y',0)$ modulo $n$, up to adding a constant (scalars), permuting and
multiplying by a unit; translating so that one entry is $0$ and ordering, it is $\{(a^s,a^t,1)\}$ with
$0\le s<t<n$ and $\gcd(s,t,n)=1$; replacing $t$ by $t+kn$ (Chinese remainder theorem over the primes dividing $s$)
makes $\gcd(s,t)=1$. ∎

The **width** $t(H)$ is the least $t$ over all such representations. All results below are stated for
$H=H^{(e)}_{s,t}$; by (A2) they apply to any $H\le T$ through its cyclic part, with $e$ multiplied by at most $C$.

---

## 4. Monodromy (Lemmas M1, M2) — solid

Throughout §4–§6, $p>t$ (so $p\nmid s,t,t-s$), $L=\overline{\mathbb F}_p(\gamma)$, and $N_\kappa$ is the
splitting field of $P_\kappa$ (1.1) over $L$. Put

$$w^*=(-1)^{t-s}\,s^s(t-s)^{t-s}/t^t\ne0,\qquad \gamma^*_\kappa=w^*/\kappa .$$

**Lemma M1 (one curve).** $\mathrm{Gal}(N_\kappa/L)=S_t$, acting on the $t$ roots of $P_\kappa$. $N_\kappa/L$ is
unramified outside $\{0,\infty,\gamma^*_\kappa\}$, and tamely ramified; the inertia groups are generated by a
transposition over $\gamma^*_\kappa$, an element of cycle type $(s)(t-s)$ over $0$, and a $t$-cycle over $\infty$.

*Proof.*
1. *Normal form.* Let $\sigma_0$ be a root of $\sigma_0^s=\kappa\gamma$, $L_\sigma=L(\sigma_0)$ (a Kummer
   extension of degree $s$, ramified only over $\gamma\in\{0,\infty\}$). Put $\rho=c\,\sigma_0^{u'-v'}$ with
   $c^s=\kappa^{-u-u'+v'}$; then $\rho^s=\kappa^{-u}\gamma^{u'-v'}$ and $\rho\in L_\sigma$. Substituting
   $a=\rho Y$ gives $P_\kappa(\rho Y)=\gamma^{u'}(\sigma Y^t-Y^s-1)$ with $\sigma:=\kappa^v\rho^t\gamma^{-u'}$,
   and $\sigma^s=\kappa^{sv-tu}\gamma^{t(u'-v')-su'}=\kappa\gamma$; so $\sigma$ is $\sigma_0$ times an $s$-th root
   of unity and $L(\sigma)=L_\sigma$. With $Z=1/Y$ the roots of $P_\kappa$ are $a_i=\rho/Z_i$, where
   $Z_1,\dots,Z_t$ are the roots of
   $$f(Z):=Z^t+Z^{t-s}=\sigma .$$
2. *The cover $f:\mathbb P^1_Z\to\mathbb P^1_\sigma$.* $f'(Z)=Z^{t-s-1}(tZ^s+(t-s))$. Since $p\nmid s,t,t-s$ the
   $s$ roots $Z'_i$ of $tZ^s+(t-s)$ are simple and distinct; the critical values
   $f(Z'_i)=Z_i'^{t-s}(1+Z_i'^s)=(s/t)Z_i'^{t-s}$ are pairwise distinct ($Z'_i=\zeta^iZ'_1$ with $\zeta$ a primitive
   $s$-th root of unity and $\gcd(t-s,s)=1$), nonzero ($Z_i'^s=-(t-s)/t\ne-1$), and satisfy
   $f(Z'_i)^s=(s/t)^s(-(t-s)/t)^{t-s}=w^*$. The only other finite critical point is $Z=0$ (value $0$). Over
   $\sigma'_i:=f(Z'_i)$ the fibre has one point of index $2$ and $t-2$ unramified points; over $0$ one point of index
   $t-s$ and $s$ unramified points; over $\infty$ one point of index $t$. All indices are prime to $p$, so the cover and its
   Galois closure $M$ are tame (Abhyankar's lemma), and the inertia generator acts on the fibre with cycle lengths equal
   to the ramification indices: a transposition over $\sigma'_i$.
3. *Primitivity.* Suppose $\overline{\mathbb F}_p(Z)\supsetneq E\supsetneq L_\sigma$. By Lüroth $E=\overline{\mathbb F}_p(h)$;
   only one place of $\overline{\mathbb F}_p(Z)$ lies over $\sigma=\infty$, so after a Möbius change $h$ is a polynomial and
   $f=g\circ h$ with $g$ a polynomial, $1<b:=\deg h<t$. As $p\nmid\deg g$ ($\deg g\mid t$), $g'$ has a root $c_0$; every
   root $Z_0$ of $h-c_0$ is a critical point of $f$ with value $g(c_0)$. Distinct critical points have distinct values,
   so $h-c_0=c(Z-Z_0)^b$ and $\mathrm{ord}_{Z_0}f'\ge 2b-1\ge3$; only $Z_0=0$ qualifies, so $h=cZ^b+c_0$ and $b$ divides
   both exponents $t,t-s$ of $f$: $b\mid\gcd(t,t-s)=1$, a contradiction. A primitive group containing a transposition
   is $S_t$ (Jordan), so $\mathrm{Gal}(M/L_\sigma)=S_t$.
4. *Descent to $L$.* Since $\rho\in L_\sigma$, $a_i=\rho/Z_i\in M$ and $N_\kappa(\sigma)=M$. Restriction
   $\mathrm{Gal}(M/L_\sigma)\to\mathrm{Gal}(N_\kappa/L)$ is injective (an element fixing $\sigma$ and all $a_i$ fixes all
   $Z_i$) and acts on the $a_i$ as on the $Z_i$. Hence $\mathrm{Gal}(N_\kappa/L)=S_t$.
5. *Branch points.* $M/L$ is unramified outside the images in the $\gamma$-line of $\{0,\infty,\sigma'_i\}$, i.e.
   outside $\{0,\infty,w^*/\kappa\}$; so is $N_\kappa\subset M$. Over $\gamma^*_\kappa$ the extension $L_\sigma/L$ is
   unramified, so the inertia of $N_\kappa/L$ there is the image of the inertia of $M/L_\sigma$ at $\sigma'_i$: a
   transposition of the $a_i$.
6. *Over $0$ and $\infty$ (Newton polygon).* At $\gamma=0$ the coefficients of $a^t,a^s,a^0$ in $P_\kappa$ have
   valuations $0,v',u'$. The point $(s,v')$ lies strictly below the segment from $(0,u')$ to $(t,0)$ (height
   difference $u'(t-s)/t-v'=1/t$), so there are $s$ roots of valuation $\nu_A=(u'-v')/s$ ("$A$-roots") and $t-s$ roots
   of valuation $\nu_B=v'/(t-s)$ ("$B$-roots"), with $\nu_A-\nu_B=1/(s(t-s))$. Both fractions are in lowest terms
   ($t(u'-v')\equiv1\bmod s$, $-sv'\equiv1\bmod t-s$), and the residual polynomials are binomials with distinct roots
   ($p\nmid s(t-s)$); by Puiseux, inertia permutes the $A$-roots in one $s$-cycle and the $B$-roots in one
   $(t-s)$-cycle. At $\gamma=\infty$ one edge, all roots of valuation $-u'/t$ with $\gcd(u',t)=1$: one $t$-cycle. ∎

**Lemma M2 ($k$ curves).** For distinct $\kappa_1,\dots,\kappa_k\in\mathbb F_p^*$ the compositum
$N=N_{\kappa_1}\cdots N_{\kappa_k}$ has $\mathrm{Gal}(N/L)=S_t^k$, $N/L$ is tame, unramified outside
$\{0,\infty,\gamma^*_{\kappa_1},\dots,\gamma^*_{\kappa_k}\}$, and its ramification index over $\gamma=0$ is exactly
$s(t-s)$. The arithmetic monodromy group over $\mathbb F_p(\gamma)$ is also $S_t^k$.

*Proof.* Induction on $k$. Let $A=N_{\kappa_1}\cdots N_{\kappa_{k-1}}$, $B=N_{\kappa_k}$, $E=A\cap B$. If $E\ne L$,
$\mathrm{Gal}(E/L)$ is a non-trivial quotient of $S_t$ by a proper normal subgroup ($1$, $A_t$, or $V_4$ when $t=4$),
none of which contains a transposition; so the image of the transposition inertia of $B$ over $\gamma^*_{\kappa_k}$ is
non-trivial and $E$ ramifies over $\gamma^*_{\kappa_k}$. But $A$ is unramified there (the $\gamma^*_{\kappa_i}$ are
distinct because the $\kappa_i$ are), hence so is $E\subset A$: contradiction. By Goursat
$\mathrm{Gal}(AB/L)=S_t^{k-1}\times S_t$. Compositum of tame extensions is tame. Over $0$ the inertia is cyclic and
projects onto each factor's inertia, of order $\mathrm{lcm}(s,t-s)=s(t-s)$; so its order is $s(t-s)$. All $P_\kappa$
are defined over $\mathbb F_p(\gamma)$; the arithmetic group lies between the geometric group and $S_t^k$, so it equals
$S_t^k$, and $\mathbb F_p$ is algebraically closed in the splitting field over $\mathbb F_p(\gamma)$. ∎

*Independent checks.* M1/M2 were re-derived in the review of the wave-59 deepen memo and, with an independent proof
and Chebotarev statistics at $p$ up to $30011$, in W60-monodromy-check. Exact symbolic facts (discriminant of
$P_\kappa$ linear in $\gamma$ with root $w^*/\kappa$; Newton-polygon gaps) are in that check.

**Remark (where $p$ prime is used; sketch).** Steps 2–6 use only $p\nmid st(t-s)$ (which forces $p$ odd). So M1,
M2 and everything in §5–§6 hold verbatim over $\mathbb F_q$, $q=p^r$, when $p\nmid st(t-s)$, with $q$ in place of $p$
in the bounds. If $p\mid t$, then $t^t=0$ and the discriminant of $P_\kappa$ becomes a monomial in $\gamma$: the
finite branch point disappears, all curves share the quadratic resolvent, and M2 fails (§10). We label this
extension *sketch* because it was checked line by line but not reviewed separately; nothing in the theorems below
depends on it.

---

## 5. The curves $X$, Lemma W and Lemma N — solid

For a curve sequence $\vec\kappa=(\kappa_1,\dots,\kappa_j)$ (curve $\kappa$ used $j_\kappa$ times; $k$ distinct
curves) consider ordered tuples $\vec a=(a_1,\dots,a_j)$ with $a_l$ a root of $P_{\kappa_l}$ and the pairs
$(\kappa_l,a_l)$ pairwise distinct. If some $j_\kappa>t$ there are none. Otherwise let $G_X\le S_t^k$ be the
stabiliser of one such tuple and $X=X_{\vec\kappa}$ the smooth projective curve over $\mathbb F_p$ with function field
$N^{G_X}$ (equivalently $\mathbb F_p(\gamma,a_1,\dots,a_j)$); $\pi:X\to\mathbb P^1_\gamma$ has degree
$D=\prod_\kappa(t)_{j_\kappa}\le t^j$. $S_t^k$ is transitive on such tuples, so $X$ is geometrically irreducible
(Lemma M2).

**Lemma W.** Assume $p>t$, all $j_\kappa\le t$, $p\ge(2j+3)^2$. Let
$T_0(\vec\kappa)=\#\{(\gamma,\vec a):\gamma\in\mathbb F_p^*,\ a_l\in\mathbb F_p^*\}$, and for a character $\chi$ of
order $e$ of $\mathbb F_p^*$ and $\vec m\in\mathbb Z^j$ let
$$T(\vec\kappa,\vec m)=\sum_{\gamma\in\mathbb F_p^*}\ \sum_{\vec a}\ \chi\Big(\prod_la_l^{m_l}\Big).$$
1. (W1) $2g_X-2\le kD-k-2<jD$.
2. (W2) The zeros and poles of every $a_l$ lie over $\gamma\in\{0,\infty\}$; with
   $N_F:=\#\mathrm{supp}\,\mathrm{div}(\prod a_l^{m_l})\le2D$ one has $2g_X-2+N_F\le(j+2)D$.
3. (W3) $|T_0-p|\le(j+4)D\sqrt p$.
4. (W4) If $F=\prod_la_l^{m_l}$ is not of the form $c\,G^e$ ($c$ constant, $G\in\overline{\mathbb F}_p(X)$), then
   $|T(\vec\kappa,\vec m)|\le(j+4)D\sqrt p$.

*Proof.* (W1) Riemann–Hurwitz for the tame cover $\pi$ (inertia groups cyclic of orders $2$, $s(t-s)$ and $t$ (M1, M2), prime to $p$): at most
$k+2$ branch points, each contributing $\sum_{P\mid b}(e_P-1)\le D-1$; so $2g-2\le-2D+(k+2)(D-1)$.
(W2) For $\gamma\in\overline{\mathbb F}_p^*$ the leading and constant coefficients of $P_\kappa$ are nonzero, so its
roots are finite and nonzero. $X$ has at most $D$ points over each of $0,\infty$.
(W3) Over $\gamma\in\mathbb F_p^*\setminus\{\gamma^*_\kappa\}$ the fibre of $\pi$ is étale and, Frobenius-equivariantly,
in bijection with the tuples $\vec a$; so the $\mathbb F_p$-points of $X$ there are exactly the tuples with all
$a_l\in\mathbb F_p$ (automatically nonzero). Over the $k+2$ special values of $\gamma$, $X$ has at most $(k+2)D$
points and there are at most $kD$ tuples. Hence $|T_0-\#X(\mathbb F_p)|\le(k+2)D$, and by Weil
$|\#X(\mathbb F_p)-p-1|\le2g\sqrt p\le jD\sqrt p$. So $|T_0-p|\le jD\sqrt p+(j+2)D+1\le(j+4)D\sqrt p$, using
$\sqrt p\ge2j+3$.
(W4) Weil's bound for multiplicative character sums on a curve (Riemann hypothesis for the Kummer cover
$z^e=F$, whose $\chi$-part of the $L$-function has degree $2g-2+N'$, $N'$ the number of geometric points with
$\mathrm{ord}_P F\not\equiv0\bmod e$; the remaining $N_F-N'$ points of $\mathrm{supp}\,\mathrm{div}F$ change the sum by at
most $1$ each) gives $|\sum_{P\in X(\mathbb F_p)\setminus\mathrm{supp}}\chi(F(P))|\le(2g-2+N_F)\sqrt p\le(j+2)D\sqrt p$.
By (W2) and (W3), the tuples over $\gamma\in\mathbb F_p^*\setminus\{\gamma^*_\kappa\}$ are exactly the points of
$X(\mathbb F_p)\setminus\mathrm{supp}$ that do not lie over $0,\infty,\gamma^*_\kappa$; the sum therefore differs from $T$
by at most $(k+2)D$ (points over the special values) plus $kD$ (tuples over the $\gamma^*_\kappa$). So
$|T|\le(j+2)D\sqrt p+(2k+2)D\le(j+4)D\sqrt p$, as $2k+2\le2\sqrt p$. ∎

**Lemma N (non-degeneracy).** Let $j\le2t$, all $j_\kappa\le t$, $\sum_lm_l\equiv0\pmod e$, and suppose
$F=\prod_la_l^{m_l}=c\,G^e$ in $\overline{\mathbb F}_p(X)$. Then either all $m_l\equiv0\pmod e$, or $j=2t$ and exactly
two curves $\kappa\ne\kappa'$ are full ($j_\kappa=j_{\kappa'}=t$), $m_l\equiv a$ on the roots of $\kappa$ and
$m_l\equiv-a$ on the roots of $\kappa'$; in that case $F$ is the constant $(\kappa'/\kappa)^{va}$. In particular for
$j\le2t-1$ only $\vec m\equiv0$ is degenerate.

*Proof.* Pass to $N\supseteq\overline{\mathbb F}_p(X)$. Let $P$ be a place of $N$ over $\gamma=0$, normalised by
$\mathrm{ord}_P\gamma=s(t-s)$ (Lemma M2). By M1 step 6, $\mathrm{ord}_P(a)=(t-s)(u'-v')$ for the $s$ $A$-roots of each
curve and $sv'$ for the $t-s$ $B$-roots; the difference is $u'(t-s)-v't=1$. So
$\mathrm{ord}_PF=sv'\sum_lm_l+\sum_{l:\,a_l\in A(P)}m_l\equiv\sum_{l\in A(P)}m_l\pmod e$, and this must be
$\equiv0$. Replacing $P$ by $\sigma P$ ($\sigma\in S_t^k$) replaces the $A$-sets by their images, so the condition
holds for every $k$-tuple of $s$-subsets of the roots of the curves. Let $m(x)=m_l$ if $x=a_l$ is marked and
$m(x)=0$ for an unmarked root. Exchanging one element ($A_0\cup\{x\}$ versus $A_0\cup\{y\}$, $|A_0|=s-1$, possible since
$s+1\le t$) gives $m(x)\equiv m(y)$: $m$ is constant on the roots of each curve, hence $0$ on curves that are not
full. With full curves carrying $a_1,\dots,a_f$: $\sum m_l\equiv t\sum a_i\equiv0$ and the $A$-condition gives
$s\sum a_i\equiv0$, so $\sum a_i\equiv0$ ($\gcd(s,t)=1$). If $j\le2t-1$ then $f\le1$ and all $m\equiv0$; if $j=2t$,
$f=2$ forces $a_2\equiv-a_1$. The product of the roots of $P_\kappa$ is $(-1)^{t+1}\gamma^{u'}/\kappa^v$, so
$F=(\kappa'/\kappa)^{va}$ is constant. ∎

The degenerate case at $j=2t$ is real: numerically $|T|/p\approx0.93$–$0.99$ there and $\le0.07$ elsewhere (§11).
Only $j\le t$ is used below.

---

## 6. Theorem B and Theorem B$^\flat$ — solid

**Reduction.** For a generic line $h_\lambda\ell_0(\gamma)$, $(|\ell\cap S_0|)_j$ counts tuples $(\vec\kappa,\vec a)$
as in §5 with $[\lambda a_l]\in B_{\kappa_l}$. With the characters $\psi$ of $\mathbb Z_e$ (lifted to
$\mathbb F_p^*$), $\mathbf 1[[a]\in B]=\sum_\psi\hat B(\psi)\psi(a)$, $\hat B(\psi)=e^{-1}\sum_{b\in B}\bar\psi(b)$.
Summing over $\lambda$ kills every $\vec\psi$ with $\prod\psi_l\ne1$, so

$$M_j(S_0)=\frac1n\sum_{\vec\kappa}\ \sum_{\vec\psi:\ \prod\psi_l=1}\ \prod_l\hat B_{\kappa_l}(\psi_l)\ T(\vec\kappa,\vec\psi),
\tag{6.1}$$

where $T(\vec\kappa,\vec\psi)=\sum_\gamma\sum_{\vec a}\prod_l\psi_l(a_l)$ is $T(\vec\kappa,\vec m)$ of Lemma W for
$\psi_l=\chi^{m_l}$.

**Theorem B.** Let $p>t$ be prime, $e\mid p-1$, $1\le j\le t$, $p\ge(2j+3)^2$, and $S_0$ an
$H^{(e)}_{s,t}$-invariant set of torus points with $\mu=|S_0|/(p-1)$. Then

$$|M_j(S_0)-\mu^j|\le5(j+4)\,t^j\,e^{j-1}\,\mu^j\,p^{-1/2}.$$

*Proof.* *Trivial $\vec\psi$.* $\hat B_\kappa(1)=\beta_\kappa$, $T=T_0$, and $\sum_{\vec\kappa}\prod\beta_{\kappa_l}=\mu^j$
(every sequence has $j_\kappa\le j\le t$). By (W3) this part is $\mu^jp/n+O^*(\mu^j(j+4)t^j\sqrt p/n)$, and
$\mu^jp/n=\mu^j+\mu^j/n$.
*Non-trivial $\vec\psi$.* By Lemma N ($j\le t\le2t-1$) and (W4), $|T|\le(j+4)t^j\sqrt p$. Put
$\nu(\psi)=\sum_\kappa|\hat B_\kappa(\psi)|\le\mu$. Parseval gives $\sum_\psi|\hat B_\kappa(\psi)|^2=\beta_\kappa$, so
by Cauchy–Schwarz and $\#\{\kappa:\beta_\kappa>0\}\le e\mu$:
$\sum_\psi\nu(\psi)\le\sum_\kappa\sqrt{e\beta_\kappa}\le e\mu$. Summing over $\vec\kappa$ and
$\psi_1,\dots,\psi_{j-1}$ ($\psi_j$ is determined):
$\sum\prod_l|\hat B_{\kappa_l}(\psi_l)|\le(\sum_\psi\nu)^{j-1}\max\nu\le e^{j-1}\mu^j$.
*Total.* $|M_j-\mu^j|\le\mu^j[(j+4)t^j(1+e^{j-1})\sqrt p+1]/(p-1)\le5(j+4)t^je^{j-1}\mu^jp^{-1/2}$, using
$\sqrt p/(p-1)\le2/\sqrt p$ and $1+e^{j-1}\le2e^{j-1}$. ∎

**Lemma C (orthogonality over the coset characters).** For each $\vec\kappa$ ($j\ge2$), with
$\sigma_\kappa=(\beta_\kappa(1-\beta_\kappa))^{1/2}$,
$$\sum_{\vec\psi\ne1,\ \prod\psi_l=1}\prod_l|\hat B_{\kappa_l}(\psi_l)|\le\sum_{Q\subset[j],\,|Q|\ge2}e^{(|Q|-2)/2}\prod_{l\notin Q}\beta_{\kappa_l}\prod_{l\in Q}\sigma_{\kappa_l}.$$

*Proof.* Let $Q$ be the set of $l$ with $\psi_l\ne1$; $|Q|\ge2$. Positions outside $Q$ contribute $\beta$. On $Q$ let
$\hat B'$ be $\hat B$ restricted to non-trivial characters: $\|\hat B'_\kappa\|_2^2=\beta_\kappa-\beta_\kappa^2=\sigma_\kappa^2$
and $\|\hat B'_\kappa\|_1\le\sqrt e\,\sigma_\kappa$. Sum the first $|Q|-2$ positions of $Q$ in $\ell^1$; for the last
two (the last one determined by $\prod\psi=1$) Cauchy–Schwarz gives
$\sum_\psi|\hat B'_a(\psi)||\hat B'_b(\bar\psi\eta)|\le\sigma_a\sigma_b$ for every $\eta$. ∎

Summing over $\vec\kappa$, with the **spread** $\tau:=\sum_\kappa\sigma_\kappa/\mu\in[0,\sqrt e]$ ($\tau=0$ iff
every curve met is whole):

**Theorem B$^\flat$.** Under the hypotheses of Theorem B,
$$|M_j(S_0)-\mu^j|\le5(j+4)\,t^j\,(1+\Phi_j)\,\mu^j\,p^{-1/2},\qquad
\Phi_j=\sum_{q=2}^{j}\binom jq e^{(q-2)/2}\tau^q\le e^{-1}(1+\sqrt e\,\tau)^j .$$
*Proof.* As Theorem B, with $e^{j-1}\mu^j$ replaced by $\mu^j\Phi_j$ (Lemma C). ∎

*Remarks.* (i) $\Phi_j$ is increasing in $j$. (ii) For profiles with one class per curve ($\beta_\kappa=1/e$)
$\tau=\sqrt{e-1}$ and the triangle-inequality quantity equals $(e^{j-1}-1)\mu^j$ exactly (W59 deepen2, Prop. L), so no
method bounding each $T$ separately gains there; $\min(e^{j-1},1+\Phi_j)$ is the right quantity. (iii) Numerically the
bound $\mu^j\Phi_j$ is within a factor $1.0$–$2.2$ of the exact triangle-inequality sum on the tested profiles (W59
deepen2, corrected after review). (iv) If every curve met has $\beta_\kappa\ge e^{-a}$, then $\tau\le e^{a/2}$ and
$1+\Phi_4\le12e^{1+2a}$; $a=1/4$ gives the window $|H|\ge p^{2/3+\varepsilon}t^{8/3}$ at $C\le7$ (Corollary C$^\flat$).

---

## 7. The exact $j_0(C)$ certificate — solid (exact certificate)

For a polynomial $F$ write $F(x)=\sum_ic_i(x)_i$ and $g_F(\mu)=\sum_ic_i\mu^i=\mathbb E_{\mathrm{Poisson}(\mu)}F(X)$.
$F$ is **valid for $C$** if $F(x)\ge0$ for $x=1,\dots,C$; then every law $\pi$ on $\{1,\dots,C\}$ with factorial
moments $M_i$ satisfies $\sum_ic_iM_i=\mathbb E_\pi F\ge0$.

**Definition.** $j_0(C)$ is the least $j$ such that for every $\mu\in[1,C]$ no law on $\{1,\dots,C\}$ has factorial
moments $\mu,\mu^2,\dots,\mu^j$ (monotone in $j$).

**Proposition J (exact values).**

| $C$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $j_0(C)$ | 4 | 4 | 4 | 4 | 6 | 6 | 6 | 6 | 8 | 8 | 8 |
| witness $\mu$ at $j_0-1$ | 2 | 2 | 3 | 3 | 10/3 | 4 | 4 | 4 | 9/2 | 5 | 5 |
| $\kappa(C)$ | $1.20\cdot10^{-3}$ | $6.62\cdot10^{-4}$ | $2.34\cdot10^{-4}$ | $6.87\cdot10^{-5}$ | $9.76\cdot10^{-5}$ | $3.68\cdot10^{-5}$ | $1.10\cdot10^{-5}$ | $4.73\cdot10^{-7}$ | $5.99\cdot10^{-6}$ | $2.08\cdot10^{-6}$ | $6.24\cdot10^{-7}$ |
| $P_1(C)$ | 69 | 125 | 348 | 1157 | 943 | 2506 | 8191 | $1.92\cdot10^5$ | $1.71\cdot10^4$ | $4.93\cdot10^4$ | $1.61\cdot10^5$ |
| $\xi(C)$ | $3.09\cdot10^{-2}$ | $3.87\cdot10^{-2}$ | $3.48\cdot10^{-2}$ | $1.60\cdot10^{-2}$ | $3.59\cdot10^{-2}$ | $2.01\cdot10^{-2}$ | $8.84\cdot10^{-3}$ | $5.00\cdot10^{-4}$ | $9.54\cdot10^{-3}$ | $4.49\cdot10^{-3}$ | $1.81\cdot10^{-3}$ |

(The values of $\kappa,P_1,\xi$ are rounded *down*, resp. up for $P_1$, from the exact rationals (the $\kappa$ row was corrected after review.md E1 and review_deepen.md: eight entries of the first version were rounded up); $P_1$ is the larger
of the two passes.)

*Proof (certificate).* **Upper bound $j_0\le j$.** `scripts/j0_certificate.py` produces a partition of $[1,C]$ (and,
for §9, of $[1/2,C]$) into 1264 closed rational cells, each with a valid $F$ of degree $\le j$ from the family
$\{x-1\}\cup\{\pm\prod_{r\in R}(x-r):R\subset\{1..C\},|R|\le j\}$ and an **exact** bound
$\max_{\mathrm{cell}}g_F\le-m_{\mathrm{cell}}<0$ (exact Taylor expansion at the cell midpoint, rational arithmetic).
If a law on $\{1..C\}$ had factorial moments $\mu^i$ ($i\le j$) with $\mu$ in a cell, then
$0\le\sum c_i\mu^i=g_F(\mu)<0$. **Lower bound $j_0>j-1$.** The script exhibits a rational $\mu\in[1,C]$ and an exact
rational law on $\{1..C\}$ with factorial moments $\mu^i$, $i\le j-1$; e.g. $C=4,5$: $\mu=2$, law
$\tfrac23\delta_1+\tfrac13\delta_4$; $C=6,7$: $\mu=3$, law $\tfrac3{10}\delta_1+\tfrac12\delta_3+\tfrac15\delta_6$;
$C=8$: $\mu=10/3$, law on $\{1,\dots,5,8\}$ (all witnesses in `out/j0_certificate.txt`).
**Independent re-check.** `scripts/verify_j0_certificate.py` recomputes $g_F$ by Newton forward differences (not
Stirling numbers), checks validity of each $F$, contiguity of the cells, $g_F<0$ at both ends and the absence of real
roots in each cell by Sturm counting (sympy), and the witness moments exactly: all eleven values VERIFIED
(`out/verify_j0_certificate.txt`). The values agree with the earlier independent certificates of W59 (exact
real-root isolation) and its review (HiGHS grid + sympy). ∎

The constants $\kappa(C),P_1(C)$ (pass K, cells on $[1,C]$) and $\xi(C)$ (pass R, cells on $[1/2,C]$) are defined
cellwise by
$$\Psi_{\rm cell}=\sum_{i=2}^{j_0}|c_i|\,5(i+4)(1.001b)^i,\quad\Psi'_{\rm cell}=\sum_{i=2}^{j_0}|c_i|\,i(1.001b)^i,$$
$$\kappa(C)=\min\frac{m}{2\Psi},\qquad P_1(C)=\max\Big(\frac{2\Psi'}m+1\Big),\qquad \xi(C)=\min\frac m{2.02\,|F(0)|},$$
$b$ the right end of the cell; the script prints them from exact rationals.

---

## 8. Corollary C (explicit) — solid

**Corollary C.** Let $4\le C\le14$, $j_0=j_0(C)$, and let $\kappa(C),P_1(C)$ be as in §7. Let $p$ be a prime with
$p\ge\max(1009,(2j_0+3)^2)$ and $p>P_1(C)$, let $s<t$ be coprime with $t\ge j_0$, $e\mid p-1$, $C<(p-1)/(et)$, and assume
$$t^{j_0}\cdot\min\big(e^{j_0-1},\,1+\Phi_{j_0}(\tau,e)\big)\ \le\ \kappa(C)\sqrt p ,$$
where $\tau$ is the spread of $S\cap\{\text{torus}\}$ (put $\Phi=\infty$ if not wanted). Then no
$H^{(e)}_{s,t}$-invariant set $S$ is a $(1..C)$-set.

*Proof.* 1. *Sides.* An $H$-orbit of a non-vertex point on a side has
$\ge n/(e\max(s,t,t-s))=n/(et)$ points (e.g. on $z=0$ it is $\{(x{:}a^{t-s}y{:}0):a\in D_e\}$). By hypothesis
$n/(et)>C$ (with the first form of the window this is automatic: $et\le t^{j_0}e^{j_0-1}\le\kappa\sqrt p<n/C$); since a side carries $\le C$ points of $S$, $S\cap\text{sides}\subset V$.
Vertices lie on no generic line, so generic loads of $S$ are those of $S_0=S\cap\text{torus}$ and lie in $[1,C]$.
2. Let $\pi$ be the law of the generic loads, $M_i$ its factorial moments, $M_1\in[1,C]$, and pick the cell of §7
containing $M_1$, with its $F$, $m$, $\Psi$, $\Psi'$. Then
$0\le\mathbb E_\pi F=g_F(M_1)+\sum_{i\ge2}c_i(M_i-M_1^i)\le-m+\sum_{i\ge2}|c_i||M_i-M_1^i|$.
3. $M_1=\mu(n-1)/n$ (a torus point is on $n-1$ generic lines), so $\mu\le b\,n/(n-1)\le1.001b$ (as $p\ge1009$) and
$|\mu^i-M_1^i|\le i\mu^i/n$. By Theorem B or B$^\flat$ ($i\le j_0\le t$), and since $t^ie^{i-1}\le t^{j_0}e^{j_0-1}$,
$\Phi_i\le\Phi_{j_0}$:
$\sum_{i\ge2}|c_i||M_i-M_1^i|\le t^{j_0}\min(e^{j_0-1},1+\Phi_{j_0})\,\Psi/\sqrt p+\Psi'/(p-1)<m/2+m/2$ (the second
term is $<m/2$ because $p-1>2\Psi'/m$).
Contradiction. ∎

**Corollary C ($\varepsilon$-form).** For fixed $C\le14$ and $\varepsilon>0$ the hypotheses hold for all
$p\ge p_0(C,\varepsilon)$ whenever $t^{j_0}e^{j_0-1}\le p^{1/2-\varepsilon}$; e.g. $t$ bounded and
$e\le p^{1/(2j_0-2)-\varepsilon}$ ($|H|\ge p^{5/6+\varepsilon}$ at $C\le7$, with $t^4e^3\le p^{1/2-\varepsilon}$), or $e$
bounded and $j_0\le t\le p^{1/(2j_0)-\varepsilon}$.

**Corollary C$^\flat$ (profile form).** At $C\le7$: if every curve met carries $\ge e^{-a}$ of its classes, no
invariant $(1..C)$-set exists when $12\,t^4e^{1+2a}\le\kappa(C)\sqrt p$; $a=1/4$ gives
$|H|\ge p^{2/3}\cdot(12t^4/\kappa(C))^{2/3}$.

*Size of the explicit threshold.* $C=4$, $t=4$, $e=1$: $256\le1.20\cdot10^{-3}\sqrt p$ needs $p\ge4.552\cdot10^{10}$ ($p\ge4.56\cdot10^{10}$ suffices; the exact $\kappa$ gives $4.487\cdot10^{10}$).
Far beyond any exhaustive computation; the small-prime data of §11 test Theorem B, not Corollary C.

**Where AGY stops and Corollary C starts.** For $t$ bounded and $e$ bounded, Corollary C is an effective form of a
case of AGY Thm 3.1 (not claimed). The new content is $e\to\infty$ with unboundedly many curves met (e.g.
$e=p^{1/6-\varepsilon}$, $t=4$, $C\le7$: the set may meet $\asymp Ce$ curves), or $t\to\infty$.

---

## 9. Theorem D (growth) — solid

**Theorem D.** For primes $p\ge\mathrm e^{80}$, coprime $1\le s<t<p$ and $e\mid p-1$, every $H^{(e)}_{s,t}$-invariant
$(1..C)$-set of $\mathrm{PG}(2,p)$ satisfies
$$C\ \ge\ \min\Big\{\frac{t-1}{\mathrm e^2},\ \frac1{25}\,\frac{\log p}{\log(t\,e\log p)},\ \frac{p-1}{et}\Big\}.$$
The same holds with $e$ replaced by $1+\sqrt e\,\tau$ inside the logarithm (Theorem D$^\flat$; the constant $5$ of
Theorem B becomes $10$, which only changes the $O(\log\log p)$ term below).

*Proof.* Suppose $C$ is below all three terms; write $\mathcal L=\log p$. As in Corollary C step 1, generic loads come
from $S_0$, lie in $[1,C]$, and $\mu=M_1n/(n-1)\le C(1+\theta)$ with $\theta=1/(n-1)$, so $C\theta\le\mathcal L/p$ is negligible. Let $J$ be the least odd integer with $J+1\ge\mathrm e^2C$;
then $J\le\mathrm e^2C+1\le t$ (first term) and $J\le9C$.
*Bonferroni.* For an integer $X\ge0$ and odd $J$, $\sum_{i=0}^J(-1)^i\binom Xi=(-1)^J\binom{X-1}J\le0$ if $X\ge1$, and
$=1$ if $X=0$. Averaging over generic lines: $0=\Pr(\text{load}=0)\ge\sum_{i=0}^J(-1)^iM_i/i!$.
*Main term.* $\sum_{i\le J}(-\mu)^i/i!\ge\mathrm e^{-\mu}-\mu^{J+1}/(J+1)!\ge0.99\,\mathrm e^{-C}-(\mathrm e\mu/(J+1))^{J+1}
\ge0.99\,\mathrm e^{-C}-1.01\,\mathrm e^{-\mathrm e^2C}\ge\mathrm e^{-C}/2$ (using $k!\ge(k/\mathrm e)^k$,
$\mathrm e\mu/(J+1)\le(1+\theta)/\mathrm e$ and $(1+\theta)^{J+1}\le1.01$).
*Error.* By Theorem B ($i\le J\le t$, $p\ge(2J+3)^2$):
$\sum_{i=1}^J|M_i-\mu^i|/i!\le5(J+4)\,\mathrm e\,(te\mu)^Jp^{-1/2}\le5.05(J+4)\,\mathrm e\,(teC)^Jp^{-1/2}$.
*Contradiction* unless $\tfrac12\mathcal L\le\log(10.1\,\mathrm e(9C+4))+C+9C\log(teC)$. Now
$C\le\mathcal L/(25\log(te\mathcal L))\le\mathcal L/25$ (as $te\mathcal L\ge\mathrm e$) and $\log(teC)\le\log(te\mathcal L)$,
so $C+9C\log(teC)\le\mathcal L/25+9\mathcal L/25=0.4\mathcal L$, and
$\log(10.1\,\mathrm e(9\mathcal L/25+4))<0.099\mathcal L$ for $\mathcal L\ge80$ (at $\mathcal L=80$: $6.80<7.92$; the left side
grows like $\log\mathcal L$). Also $p\ge(2J+3)^2$ since $J\le0.36\mathcal L$. Hence the right side is $<\tfrac12\mathcal L$. ∎

**Comparison.** W28 Cor. K\*e gives growth when $et=o(\log p)$; Theorem D when $t\to\infty$ and
$\log(te)=o(\log p)$, tolerating $e=p^{o(1)}$. Neither covers bounded $t$ with $e\ge p^\delta$; Corollary C does for
fixed $C$.

---

## 10. Robust form (Theorem R$^*$) — solid

For a finite group $H$ of collineations and a point set $S$ let
$\eta_H(S)=1-(|H||S|)^{-1}\sum_{h\in H}|S\cap hS|$.

**Lemma H.** If $A'$ is $H$-invariant then $\eta_H(S)\le|S\triangle A'|/|S|$.
*Proof.* $|S\setminus hS|\le|S\setminus A'|+|A'\setminus hS|=|S\setminus A'|+|h(A'\setminus S)|=|S\triangle A'|$. ∎

**Lemma R (rounding; field-free).** Let $S$ be a $(1..C)$-set in a projective plane of order $q$ with
$N=q^2+q+1$ lines, $H$ a finite group of collineations, $\eta=\eta_H(S)$, $m(P)=\#\{h\in H:h^{-1}P\in S\}$ and
$A=\{P:m(P)>C|H|/(C+1)\}$. Then $A$ is $H$-invariant, every line meets $A$ in at most $C$ points, and at most
$C(C+1)\eta N$ lines miss $A$.
*Proof.* $m$ is $H$-invariant. For a line $\ell$, $\sum_{P\in\ell}m(P)=\sum_h|hS\cap\ell|\in[|H|,C|H|]$; $C+1$ points of
$A$ on $\ell$ would give more than $C|H|$. Next $\sum_Pm=|H||S|$ and $\sum_Pm^2=|H|^2|S|(1-\eta)$, so
$\sum_Pm(|H|-m)=\eta|H|^2|S|$; for $P\notin A$, $|H|-m\ge|H|/(C+1)$, so $\sum_{P\notin A}m\le(C+1)\eta|H||S|$. A line
missing $A$ has $\sum_{P\in\ell}m\ge|H|$; each point is on $q+1$ lines; so
$\#\{\text{missed}\}\le(q+1)(C+1)\eta|S|\le C(C+1)\eta N$, using $|S|(q+1)=\sum_\ell|\ell\cap S|\le CN$. ∎

(Majority rounding is folklore; the exact-cap bound and the missed-line bound in this form were not found in the
repo / literature read. Lemma R is from the internal S2-conjecture memo, §5.1.)

**Theorem R$^*$.** Let $4\le C\le14$, $j_0=j_0(C)$, $\xi(C),\kappa(C),P_1(C)$ as in §7, and
$\delta(C)=\xi(C)/(C(C+1))$. Let $p\ge\max(1009,(2j_0+3)^2,2P_1(C))$ be prime and $H$ conjugate to
$H^{(e)}_{s,t}$ with $t\ge j_0$ and $t^{j_0}e^{j_0-1}\le\tfrac12\kappa(C)\sqrt p$. Then no $(1..C)$-set $S$ of
$\mathrm{PG}(2,p)$ satisfies $|S\triangle A'|\le\delta(C)p$ for an $H$-invariant set $A'$.

| $C$ | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|---|
| $\delta(C)$ | $1.5\cdot10^{-3}$ | $1.2\cdot10^{-3}$ | $8.2\cdot10^{-4}$ | $2.8\cdot10^{-4}$ | $4.9\cdot10^{-4}$ | $8.0\cdot10^{-5}$ | $6.1\cdot10^{-5}$ | $8.6\cdot10^{-6}$ |

*Proof.* Choose coordinates with $H$ diagonal. $|S|\ge p+1$, so Lemma H gives $\eta_H(S)\le\delta p/(p+1)<\delta$.
Lemma R gives an $H$-invariant $A$ with loads $\le C$ missing fewer than $\xi(C)N$ lines. As in Corollary C step 1,
$A\cap\text{sides}\subset V$, so the generic-load law $\nu$ of $A_0=A\cap\text{torus}$ lives on $\{0,\dots,C\}$ with
$\nu(0)<\xi N/(p-1)^2\le1.01\xi$; its mean $M_1\in[1-1.01\xi,C]\subset[1/2,C]$. Take the pass-R cell containing $M_1$,
with valid $F$ (so $F(x)\ge0$ for $x\ge1$): $\mathbb E_\nu F\ge\nu(0)F(0)>-1.01\xi|F(0)|\ge-m/2$. On the other hand, as
in Corollary C with the halved window and $p\ge2P_1$: $\mathbb E_\nu F\le-m+m/4+m/4=-m/2$. Contradiction. ∎

Theorem R$^*$ is the robust S1 statement that the chain theorem CH (S2-conjecture memo §5.4) needs; it now has an
explicit tolerance (the earlier $\delta(C)$ came from compactness). The same proof with Theorem B$^\flat$ allows the
window $t^{j_0}(1+\Phi_{j_0}(\tau(A),e))\le\tfrac12\kappa\sqrt p$, where the spread must be read on the rounding $A$,
not on $A'$ ($\tau$ is not Hamming-stable).

---

## 11. Characteristic 3: why $p\nmid st(t-s)$ is needed — solid (exact counts)

$c(\mathrm{PG}(2,3^r))=4$ for $r\ge2$ (upper bound: Bruen–Fisher 1974, Thm 12; lower bound $c\ge4$ for $q\ge5$:
Béres–Illés 1993, Állítás 2.1, and AGY arXiv:2208.13299, Rem. 3.7; as recorded in PRIOR_ART.md), so any argument giving NO must fail at $q=3^r$. Here it fails at Lemma M1.
Sets (with $V$ added), exact counts over all lines (`scripts/q3r_examples.py`):

| $q$ | $H_{1,3}$: $\{y=\pm x^3\}\cup V$ | $H_{1,5}$: $\{y=\pm x^5\}\cup V$ | $H_{2,5}$: $\{y^2=\pm x^5\}\cup V$ |
|---|---|---|---|
| 9 | 19 pts, 16 empty lines | 19 pts, blocking, max load 9 | 19 pts, 16 empty lines |
| 27 | **(1..4)-set**, 55 pts, generic loads $\{1{:}468,4{:}208\}$ | **(1..4)-set**, same law | **(1..4)-set**, same law |
| 31 | 120 empty lines | 180 empty lines | 60 empty lines |
| 37 | 144 empty lines | 144 empty lines | 72 empty lines |
| 243 | **(1..4)-set**, 487 pts, $\{1{:}39204,4{:}19360\}$ | 9680 empty lines | 9680 empty lines |

**Proposition 11.1 ($r$ odd) — solid.** For $r$ odd, $S_r=\{y=\pm x^3\}\cup V$ is a $(1..4)$-set of
$\mathrm{PG}(2,3^r)$. *Proof* (added after review.md E2). Generic lines $y=\alpha x+\beta$, $\alpha\beta\ne0$: the map
$x\mapsto cx^3-\alpha x$ is $\mathbb F_3$-linear, with nontrivial kernel iff $\alpha/c$ is a square; so $cx^3-\alpha x=\beta$
has $0$ or $3$ roots when $\alpha/c$ is a square and exactly $1$ root otherwise. For $r$ odd, $-1$ is a non-square, so
exactly one of $\alpha,-\alpha$ is a square, and the generic load is $1$ or $4$. Lines through a vertex ($y=\alpha x$,
$x=x_0$, $y=\beta$) have load $3$, since cubing is bijective; the sides have load $2$. $\square$ (The construction is
very likely Bruen–Fisher's; with a non-square $\nu$ in place of $-1$, $\{y=x^3\}\cup\{y=\nu x^3\}\cup V$ is a
$(1..4)$-set for every $r$, review_deepen.md §2.)

Generic factorial moments at $q=27$: $M_1..M_4=1.923,3.692,7.385,7.385$ for all three, against $\mu^j=2,4,8,16$.
The generic-load law is $\tfrac{9}{13}\delta_1+\tfrac4{13}\delta_4$, close to the law $\tfrac23\delta_1+\tfrac13\delta_4$
which is the *unique* law on $\{1..4\}$ with three Poisson factorial moments (§7, $\mu=2$).

**Mechanism.**
- **$H_{1,3}$ ($t=3=p$).** Lemma M1 fails at step 2: $p\mid t$, $w^*$ has $t^t=0$ in its denominator, the finite
  branch point goes to $\infty$, and the discriminant of $cx^3-\alpha x-\beta$ is a monomial. The geometric monodromy of
  one curve is $\mathrm{AGL}(1,3)\cong S_3$ (roots differ by roots of the additive polynomial $cx^3-\alpha x$), and the
  two curves $c=\pm1$ have the same geometric quadratic resolvent $\sqrt{\alpha/c}$ up to the constant $\sqrt{-1}$, so
  the pair has monodromy of index 2 in $S_3\times S_3$: Lemma M2 fails. For $r$ odd, $-1$ is a non-square and the two
  Frobenius signs are opposite, so a generic line meets the two curves in $(0,1),(1,0),(1,3)$ or $(3,1)$ points (exact
  joint law at $q=27$: $234,234,104,104$; at $q=243$: $19602,19602,9680,9680$): loads in $\{1,4\}$ only. At primes the
  same pair has group $S_3\times S_3$ and leaves lines empty ($q=31,37$). Moreover every other representation of this
  group as $H_{s',t'}$ that is tame ($3\nmid s't'(t'-s')$) has $t'\ge11$ at $q=27$ and $t'\ge83$ at $q=243$
  (`scripts/representations.py`), so Theorem B over $\mathbb F_q$ would be vacuous ($t'^j\gg\sqrt q$).
- **$H_{2,5}$** ($t-s=3=p$): wild as well; the least tame representation has $t'=8$ at $q=27$ and $t'=56$ at $q=243$.
  It is a $(1..4)$-set at $q=27$ but not at $q=243$.
- **$H_{1,5}$** ($3\nmid1\cdot5\cdot4$): tame. Here Lemmas M1, M2, W, N and Theorem B hold over $\mathbb F_{3^r}$
  (Remark in §4, sketch), but the relative error bound $5(j+4)t^j/\sqrt q$ is $842$ at $t=5$, $j=3$, $q=27$: nothing is
  claimed at $q=27$. At
  $q=243$ the set is no longer blocking. So $H_{1,5}$ at $q=27$ is a small-$q$ coincidence, not a char-3 family
  (at $n=26$, $27\equiv1\bmod 26$, the exponent classes of $H_{1,5}$ and $H_{2,5}$ contain Frobenius twists of other
  representations, as noted in the W59 review).

**Conclusion.** The argument uses primality exactly through "$p\nmid st(t-s)$ for the minimal tame width $t$" in
Lemma M1 (in prime fields, $p>t$). The $q=3^r$ family that realises $c=4$ ($H_{1,3}$) violates it for every $r$. All
theorems of this note are asymptotic statements for $p$ prime; they say nothing at $q=27$, consistent with
$c(\mathrm{PG}(2,27))=4$.

---

## 12. Numerical checks — data

All scripts are in `scripts/`, run from that directory; outputs in `out/`. One core, nice 19, about 8 minutes in total.

1. **Theorem B / B$^\flat$** (`moments_test.py`, `out/moments_test.txt`, summary `out/moments_summary.txt`).
   Exact moments over all $(p-1)^2$ generic lines, $p\in\{211,1009,2017,4001\}$,
   $(s,t)\in\{(1,3),(1,4),(2,5),(1,6)\}$, $e\in\{1,2,3,4,6,8,16\}\cap\{e\mid p-1\}$ (five per prime), profiles whole
   ($\tau=0$), thick ($\tau\approx1$), thin ($\tau=\sqrt{e-1}$); 136 runs. For $j\le t$: $\max|M_j/\mu^j-1|$ over all runs is
   $0.021$ ($j=3$), $0.059$ ($j=4$) at $p=2017$ and $0.015$, $0.042$ at $p=4001$; medians $0.004$, $0.013$ at $p=4001$.
   The normalised error $\sqrt p\,|M_j/\mu^j-1|/t^j$ never exceeds $0.034$, against the proved constant
   $5(j+4)e^{j-1}\ge35$. The bounds are vacuous at these $p$ ($t^j\gg\sqrt p$); the test is qualitative.
   Zero-load frequency within $0.015$ of $\mathrm e^{-\mu}$ at $p\ge1009$.
2. **Lemmas W, N** (`charsum_lemmaN.py`, `out/charsum_lemmaN.txt`, $p=1009$, ten configurations, $t\le4$, $e\in\{3,4\}$).
   Non-degenerate sums: $|T|/(D\sqrt p)\le0.18$ (bound $j+4$). The three degenerate configurations of Lemma N
   ($j=2t$, two full curves, exponents $a,-a$) give $|T|/p=0.991,0.963,0.928$; the same curves with other exponents
   give $|T|/p\le0.07$.
3. **$j_0$ certificate** (`j0_certificate.py`, `verify_j0_certificate.py`; §7).
4. **$q=9,27,243$ and $p=31,37$** (`q3r_examples.py`, `representations.py`; §11). The numbers reproduce the wave-59
   memos and their reviews exactly.

---

## 13. Summary of labels; what is open

| statement | label |
|---|---|
| Prop. A (A1–A3) | solid |
| Lemmas M1, M2, W, N | solid (full proofs here; independently re-derived twice in the repo) |
| Remark: extension to $\mathbb F_q$ with $p\nmid st(t-s)$ | sketch |
| Theorem B ($5(j+4)t^je^{j-1}$), Lemma C, Theorem B$^\flat$ | solid |
| Proposition J ($j_0(C)$, $C=4..14$), constants $\kappa,P_1,\xi$ | solid (exact certificate, two independent checkers) |
| Corollary C (explicit), C$^\flat$ | solid |
| Theorem D ($p\ge\mathrm e^{80}$), D$^\flat$ | solid |
| Lemma H, Lemma R, Theorem R$^*$ (explicit $\delta(C)$) | solid |
| §11 counts | solid (exact counts); mechanism for $H_{1,3}$: solid (M1 step 2 fails), index-2 monodromy: data + exact joint laws |
| §12 | data |

Quoted, not re-proved: Weil's bounds (points and multiplicative character sums on curves), Riemann–Hurwitz, Lüroth,
Jordan's theorem, Abhyankar's lemma, Puiseux/Newton polygons, Goursat's lemma.

**Open (not touched here).** $|H|\le p^{5/6}$ for single-class profiles (one $H$-orbit per curve), where the index
loss $e^{j-1}$ is sharp for the method and only an unproved square-root cancellation hypothesis (SR, W59 deepen2)
would help; widths $t\le3$ beyond the W59 LP results; widths $t\ge p^{1/8}$; Singer subgroups; and, above all, any
statement reducing a general $(1..C)$-set to this class.

---

## References

- [AGY] S. Asgarli, D. Ghioca, C. H. Yip, *Blocking sets from a union of plane curves*, arXiv:2510.15332 (v2, 2026),
  Des. Codes Cryptogr. 94 (2026), Paper 217.
- S. D. Cohen, *The Galois group of a polynomial with two indeterminate coefficients*, Pacific J. Math. 90 (1980)
  (trinomial monodromy; recalled, not re-read).
- A. Weil, *Sur les courbes algébriques et les variétés qui s'en déduisent* (1948); multiplicative character sums on
  curves via the Kummer cover (standard; e.g. W. M. Schmidt, *Equations over finite fields*, 1976).
- Internal: W28-p5-torusK (Theorem K\*, Cor. K\*e, §4 Prop. S); W15 Lemma P; W59-S1-torus memo, deepen, deepen2 and
  reviews; W59-S2-conjecture §5 (Lemmas R, R2, Theorem CH); W60-monodromy-check.
