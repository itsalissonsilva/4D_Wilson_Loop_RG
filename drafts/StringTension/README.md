# From Wilson lattice gauge theory to a positive string tension

[S08 seam comparison](S08.md) · [Lattice mass gap](../LATTICE_MASS_GAP.md) · [Polymer criterion](Center-flux-summability.md) · [Exact checks](checks.py)

This is a proposed sequence of research blocks for four-dimensional pure $SU(2)$ with the fundamental Wilson action. The IDs belong to this note. They track the two center parities. This is a fork-specific draft developed with Codex. Its estimates are separate from the upstream manuscript claims. The positive physical tension remains open.

**Start with S01–S03, then attack S06 and S08.** S06 asks for a small total excitation weight at a bounded physical size. S08 asks how much the odd electric flux weight increases when the two transverse dimensions grow. These are independent problems. The polymer calculation P01–P03 gives a second way to reach S10.

## How the branches meet

```mermaid
flowchart TD
    A["S01–S03 · Wilson family, twist and electric flux"]
    U["S04 · Block the twist"]
    V["S05 · Compare fixed boxes across cutoffs"]
    S["S06 · Bound the full trace at one size"]
    T["S07 · Double time and winding length"]
    X["S08 · Bound transverse growth"]
    J["S09 · Check the area exponent"]
    P["P01 · Integrate continuous fields"]
    Q["P02 · Bound connected center interactions"]
    M["P03 · Sum winding electric surfaces"]
    F["S10 · Bound the vortex free energy"]
    W["S11 · Lattice tension in physical units"]
    R["S12 · Renormalized continuum rectangles"]
    B["S13 · Static string tension"]
    A --> U --> V --> S
    A -->|Direct lattice test| S
    A --> X
    S --> T --> J
    S --> J
    X --> J
    U --> P --> Q --> M
    J --> F
    M --> F
    F --> W --> R --> B
```

Either incoming branch at S10 suffices. At S09 the seed, both in-plane estimates and the transverse bound must hold on the same family.

## Sequence and dependencies

An **identity** is finite-volume algebra under the stated Wilson conventions. A **conditional** block gives an implication once its inputs hold. **Open** means that the estimate or passage to the limit is still needed for this family. A **choice** fixes the question being asked.

| ID | Task | Inputs | Status | Completion test |
|---|---|---|---|---|
| S01 | Fix the family and the target | None | Choice | One tuning, sequence of spacings, box convention and physical observable |
| S02 | Couple a center background | S01 | Identity | Moving the stack by a coboundary leaves the partition function unchanged |
| S03 | Identify electric flux | S02 | Identity | The same odd weight occurs with either in-plane direction as time |
| S04 | Block the twist | S02 | Open | The full RG step preserves the twist class and the partition-function ratio |
| S05 | Compare cutoffs at fixed volume | S04 | Open | A reference estimate transfers with a quantified margin at the target tuning |
| S06 | Establish the first box bound | S01, directly or via S05 | Open | A uniform bound $u_0\le1/48$ with $na\le T_*$ |
| S07 | Control the two in-plane doublings | S03, S06 | Conditional | The charged fraction is raised to the fourth power with denominator at least $5/6$ |
| S08 | Control transverse growth | S03 | Open | Bound the combined widening factor, or its accumulated logarithmic cost |
| S09 | Close the finite-box criterion | S06–S08 | Conditional | A strictly positive area exponent uniform in the microscopic spacing |
| S10 | Bound the vortex free energy | S09 or P03 | Conditional | Exponential decay in the physical area perpendicular to the stack |
| S11 | Pass to Wilson rectangles | S01, S10 | Conditional | Verify the reflection geometries and bound the bare area coefficient in physical units |
| S12 | Remove the cutoff on renormalized loops | S11, continuum construction | Open | The continuum large-rectangle exponent remains strictly positive |
| S13 | Identify the static string tension | S12, static transfer sector | Open | The bottom of the static-pair spectrum grows at least linearly |

**Which blocks are indispensable?** The lattice route can use the original Wilson transfer throughout. A direct proof of S06 and S08 can bypass S04–S05. The polymer route needs an exact comparison with the original twist ratio and can bypass S06–S09. A separate full-sequence continuum limit of the vortex free energy is valuable but unnecessary if the bounds already hold uniformly at finite cutoff.

## S01–S03. Fix the quantities before estimating them

At spacing $a$ keep the same bare coupling $g_0(a)$ as each side is doubled. Use a periodic torus in lattice units ordered as $(t,x,y,z)$. Set

$$
B_j=(r,2r,2r,2r),\qquad r=2^j n(a),\qquad 0<na\le T_* .
$$

Take $n$ even and at least six. Write $D_i$ for doubling side $i$. The winding direction is $x$. The twist stack comprises all $tx$ plaquettes at a fixed $t,x$ and extends in $y,z$. Its sheet area is $N_yN_z$, while the area in the desired exponent is $N_tN_x$. Keep those areas distinct, including on intermediate shapes.

For closed background $b$ reverse the plaquette trace where $b_p=1$. Changing links by $U_\ell\mapsto(-1)^{h_\ell}U_\ell$ carries $b$ to $b+dh$ and preserves Haar measure. Denote the ordinary and single-twist partition functions by $Z$ and $Z^-$, evaluated on the same box. Set

$$
z=Z^-/Z,\qquad q=(1-z)/2,\qquad F_v=-\log z.
$$

For time transfer $T_t$, insert the center flip $\Omega_x$ when closing the trace. Moving the spatial cut between slices is a site gauge change. The flip commutes with the transfer and squares to one. Thus

$$
q(B)=\frac{\operatorname{Tr}[(1-\Omega_x)T_t^{N_t}/2]}
{\operatorname{Tr}T_t^{N_t}}.
$$

Exchanging $t,x$ gives the same stack and the same fraction. Positivity of the twisted integral and the projector give $0\le q<1/2$. This concerns the full thermal trace. Projecting to zero flux at the start would remove the observable. See [the draft's sector identities](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/drafts/LATTICE_MASS_GAP.md?plain=1#L14152-L14166).

## S04–S05. What the ultraviolet calculation has to deliver

**S04.** Sum the fine background bits across each coarse plaquette. On a contractible block dress a comparison loop $\ell=\partial S$ by $(-1)^{\langle b,S\rangle}$ before taking the logarithm in the [block average](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/Continuum%20Limit%20Drafts/BALABAN_CORE.tex#L1015-L1037). The two signs from a change of representative cancel. The test field with two anticommuting seam holonomies $i\sigma_1,i\sigma_2$ has trivial dressed plaquettes for the matching twist. A blocking prescription that charges a large-field penalty on this sheet fails that test.

The open work is to extend the constrained minimizers, changes of variables, fluctuation bounds and large-field operations across the patches. Track every scalar factor, including global flat-sector multiplicities. A common bulk counterterm cancels. A relative constant survives in $F_v$.

**S05.** At fixed physical periods bound the changes of $\log Z^{-} - \log Z$ and of $\log[Z(B)^2/Z(D_tB)]$ under cutoff comparison on the same trajectory. For a reference calculation, require an explicit error smaller than the slack in the desired inequalities. Summability of successive errors would also give a finite limit at that geometry. A bound depending arbitrarily on the physical size cannot pay for S08. For the untwisted comparison, audit [the draft's one-reference-coupling reduction (68an.266)](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/drafts/LATTICE_MASS_GAP.md?plain=1#L8819-L8826). This is a manuscript input, and it does not supply the successful reference box.

## S06–S07. Reduce the initial condition to one ordinary ratio

Use the local convention

$$
P_i(B)=Z(D_iB)/Z(B)^2=\sum_\alpha w_\alpha^2,\qquad
h_i=1-P_i,\qquad u_j=h_t(B_j),
$$

where $w_\alpha$ are the normalized thermal weights along $i$. The draft uses $x_i=P_i^{-1}-1$. Thus $h_i=x_i/(1+x_i)$ and its [test (60)](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/drafts/LATTICE_MASS_GAP.md?plain=1#L1186-L1202) with $x_t\le1/48$ implies $u_0\le1/49$. The slightly weaker local test $u_0\le1/48$ suffices here.

**S06.** Find such a box at every sufficiently fine cutoff with a common $T_*$. Record the spacing, bare coupling, $n$, both partition functions in a common normalization and an upper error bound on $u_0$. The largest thermal weight is at least $P_t$. It must be even or the twisted trace would be negative. Hence $q(B_0)\le u_0$. A lightest-state energy alone cannot bound the sum over all excited states.

**S07.** Use the neutral rectangle calculation below. Put $f(w)=w^2/[2(1-w)^2]$. Doubling time costs at most $f(h_t)$ in the new defect. Doubling a spatial side of length twice the time costs at most $2h_t$ by computing the doubly enlarged partition function in both orders. Indeed, for the spatial side $i$,

$$
P_t(D_iB)P_i(B)^2=P_t(B)^2P_i(D_tB).
$$

Since $P_i(B)\le1$ and $P_i(D_tB)=P_t(D_tB)$ by symmetry, $P_t(D_iB)\ge (1-h_t)^2[1-f(h_t)]\ge 1-2h_t$. The same-axis estimate follows from bounding the sum of squared pair products of thermal weights by the square of their sum. Consequently

$$
u_{j+1}\le f(8u_j)\le C_0u_j^2,\qquad
C_0=1152/25,\qquad u_j\le C_0^{-1}(24/25)^{2^j}.
$$

The order for the charged calculation is $y,z,t,x$. Write $H_j=D_zD_y B_j$. Then $w=h_t(H_j)\le4u_j$. After doubling time, the time and winding periods agree. Isotropy and the same-axis bound give

$$
P_t(H_j)^2P_x(D_tH_j)\ge (1-w)^2[1-f(w)]
=1-2w+w^2/2\ge5/6 .
$$

Doubling either in-plane side squares the thermal weights and divides by their purity. The sum of squares in the odd sector is at most the square of its sum. Therefore

$$
q(B_{j+1})\le\frac{q(H_j)^4}{P_t(H_j)^2P_x(D_tH_j)}
\le\frac65 q(H_j)^4 .
$$

## S08–S09. The transverse problem and the margin it has to leave

**S08 is the first charged estimate to tackle.** Work on $B_j$ and $D_y B_j$, always at the same cutoff. For $k=y,z$ respectively set $1+x_k^-=Z^-(B)^2/Z^-(D_kB)$ and use $x_k$ for the ordinary ratio. Direct substitution gives

$$
q(D_k B)=2q(B)(1-q(B))
+\frac{z(B)^2}{2}\frac{x_k^-(B)-x_k(B)}{1+x_k^-(B)} .
$$

A concrete first target is the one-sided inequality

$$
\frac{x_k^-(B)-x_k(B)}{1+x_k^-(B)}\le 4q(B).
\tag{T}
$$

It gives a factor at most four per direction and sixteen in total. Study the signed numerator with common normalization and one compulsory odd intersection. The [positive-trace counterexample](S08.md#checks-and-limitations) rules out deducing this from unrelated positive spectra. The [seam interpolation](S08.md) retains the Wilson couplings across the cut and identifies a sufficient signed response bound. A bound with additive error $e^{-cr}$ can overwhelm a signal of order $e^{-c'r^2}$.

**S09.** More generally suppose $q(H_j)\le A_j q(B_j)$ with $A_j\ge1$. Write $q_j=q(B_j)$ and $K_j=6A_j^4/5$. The constant-factor version takes $A_j=17$, which works since $(6/5)17^4<48^3$. The following variant allows scale-dependent costs.

Start at dyadic level $J$ and take logarithms of $q_{j+1}\le K_jq_j^4$. For $l\ge1$,

$$
-\frac{\log q_{J+l}}{4^l}
\ge -\log q_J-\sum_{h=0}^{l-1}4^{-h-1}\log K_{J+h}.
$$

It suffices to bound the right side below by a common $\eta>0$ at every cutoff, with $2^Jna$ uniformly bounded. A zero weight propagates as zero under the assumed widening inequality. For constant $A$ the total loss is $\log K/3$. Any finite uniform $A$ works after a fixed delay because $q_J\le u_J$.

**A weaker research target.** It even suffices to prove $\log A_j\le C2^{\alpha j}$ for fixed $C$ and $0\le\alpha<1$, uniformly in the cutoff. The entire loss from level $J$ is at most

$$
\frac{\log(6/5)}{3}+\frac{C\,2^{\alpha J}}{1-2^\alpha/4}.
$$

The lower bound $-\log q_J\ge\log C_0+2^J\log(25/24)$ eventually dominates this. Polynomial growth of $A_j$ in the dyadic scale factor $2^j$ is therefore admissible. A polynomial in the site count $2^jn(a)$ may introduce an uncontrolled dependence on $a$. At $\alpha=1$ the coefficients matter. This relaxation follows from the recursion and supplies no estimate of $A_j$ for Yang–Mills.

## P01–P03. An alternative route from the blocked measure to S10

| ID | Task and inputs | Completion test | Status |
|---|---|---|---|
| P01 | Use S02 and S04 to integrate continuous fields and density labels on a fixed physical grid | Obtain one positive weight $W(v)$ for the magnetic sheets $v=b+dh$, retaining all relative sector constants | Open for the RG output |
| P02 | Expand $\log W$ in sign characters, absorb constant characters and bound the rest | Prove (1) of the [summability note](Center-flux-summability.md) or a substitute with the same uniform conclusion | Open |
| P03 | Sum the link signs, group connected electric surfaces and pin a twist-sensitive cluster | Use the weighted cluster bound to obtain (2) of the note | Conditional |

P02 is the point to test a Junior–Oxman magnetic reference ensemble. Sum the color, junction and orientation labels at fixed net flux, then bound the weighted interaction error of $\log(W/W_{\rm mod})$. Include the cost of distant connected patches. The first calculations are one plaquette, two adjacent plaquettes and two separated plaquettes at two microscopic cutoffs. They can disprove a candidate smallness estimate. A proof also needs the tail at all orders. The [Münster expansion](https://doi.org/10.1016/0550-3213(81)90153-X) explains the electric surface calculation at strong coupling. Neither the observed percolation of magnetic sheets nor the locality of conditional RG corrections establishes P02.

## S10–S13. What counts as a physical string tension?

**S10 · Vortex free energy.** From S09 one has $q_{J+l}\le e^{-\eta4^l}$. For $q\le1/4$, $F_v=-\log(1-2q)\le4q$. The physical area is $2(2^Jna)^2 4^l$, so a common lower bound on the exponent per unit area is

$$
\sigma_*=\frac{\eta}{2(2^J T_*)^2}>0
$$

for a fixed delay $J$. P03 gives the same form up to a polynomial prefactor, which permits any strictly smaller positive exponent at sufficiently large area with bounded aspect ratios. This is the free-energy meaning of vortex condensation. No geometric percolation theorem follows from it alone.

**S11 · Lattice area coefficient in physical units.** On the original reflection-positive Wilson lattices use [Tomboulis–Yaffe as stated by Kanazawa, Theorem 1](https://arxiv.org/pdf/0808.3442#page=4). For a fundamental rectangle $C$ of area $A_C$ in lattice units in the $tx$ plane,

$$
0\le\langle W(C)\rangle\le2q(B)^{A_C/(N_tN_x)} .
$$

Verify positivity, placements, tilings and divisibility for the chosen rectangles. If only a subsequence of shapes is covered, supply an interpolation or state the restriction. At each fixed spacing first pass to a compatible thermodynamic limit, then enlarge the rectangles. S10 gives the upper bound $2e^{-\sigma_* a^2 A_C}$ in this limit. Thus the lower area coefficient $\sigma_{\rm lat}(a)$, defined by the large-rectangle lower limit of $-\log\langle W\rangle/A_C$ at fixed aspect ratio, satisfies $\liminf_{a\to0}\sigma_{\rm lat}(a)/a^2\ge\sigma_*$. This is the first physical bound. It takes large loops before removing the cutoff.

**S12 · Continuum rectangles.** Choose the same tuning, infinite-volume state and loop normalization as the proposed continuum construction. Prove a bound surviving cutoff removal at fixed physical $R,T$ and then large $R,T$ of bounded aspect ratio. A sufficient output is

$$
-\log|\mathcal W_{\rm ren}(R,T)|\ge cRT-C(R+T)-C',\qquad c>0.
$$

A bound on the prelimit renormalized loops with common constants would suffice. Dividing the bare estimate by a divergent perimeter renormalization can make it vacuous. Another route is to estimate mixed rectangle differences where line and corner terms cancel, then sum them with uniform boundary control. For a finite limiting tension also establish existence and finiteness of the slope.

**S13 · Static potential.** Hold $R$ fixed, take long Euclidean time and remove the common static self-energy in a specified scheme. Prove that the rectangle detects the bottom of the static-pair spectrum or obtain estimates for a family spanning that sector. Bounded-aspect estimates in S12 alone do not cover $T/R\to\infty$. Require control in this order of limits and conclude $\liminf_{R\to\infty}V(R)/R>0$. An additive constant in $V$ drops out. This final implication is distinct from a vacuum mass gap.

## First work session

1. **S03**. Check one stack in both transfer directions and keep its sign convention in every later calculation.
2. **S08**. Derive the two transverse comparisons on the actual Wilson measure using a common cut. Record a bound on $\log A_j$ with every dependence on $j$ and $a$. Test the weaker S09 target before demanding (T).
3. **S06**. Audit the reference-coupling transfer and identify the one finite partition-function estimate still required. This work can begin independently of S08.
4. **P02**. If using the surface expansion, check the normalization and the first connected weights before attempting a general convergence proof.

Run `python drafts/StringTension/checks.py` from the repository root. It checks algebra, constants and a factorized center model. It does not test a tuned interacting Wilson measure.
