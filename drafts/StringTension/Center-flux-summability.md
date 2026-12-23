# From a blocked Yang–Mills density to a vortex free-energy bound

This note gives a sufficient criterion for the four-dimensional $SU(2)$ theory. Sections 2–5 are a conditional argument developed here. The smallness condition in Section 3 is unproved for the blocked Wilson measure. The constants are deliberately conservative.

## 1. Which expansion has to converge?

In [Münster's strong-coupling expansion, p. 2](https://www-library.desy.de/preparch/desy/postpr/1980/desy80-023.pdf#page=2), Haar integration imposes singlet constraints on plaquette representations meeting at a link. For $SU(2)$ an even number of incident half-integer representations is necessary for a singlet. The odd center parities therefore form a closed mod-two surface. Integer representations, multiplicities and the contractions at singular links still enter the weights. A twist selects clusters of odd net intersection with the twist stack. See also [the 1981 paper](https://doi.org/10.1016/0550-3213(81)90153-X).

The [Bałaban core's polymer bound](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/Continuum%20Limit%20Drafts/BALABAN_CORE.tex#L12053-L12069) is for a fluctuation integral at specified background data. Its [geometric estimate](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/Continuum%20Limit%20Drafts/BALABAN_CORE.tex#L592-L622) controls the number of occupied blocks. The [stopping-scale integral](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/Continuum%20Limit%20Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex#L3553-L3576) still averages over the coarse field, the density labels and retained variables. Bounds on the small fluctuation corrections do not bound connected correlations under this last measure.

The construction below asks for smallness only after the neutral contributions have been absorbed. It gives a test of a proposed coarse measure for actions that can involve many plaquettes.

## 2. An exact finite-volume reorganization

Work on a periodic four-dimensional cubical lattice of sides $N_1,\ldots,N_4$ in block units, with no degenerate cells. All chains and cochains below have coefficients in $\mathbb F_2$. Write $d$ for coboundary and $\partial$ for boundary. $B$ is a closed plaquette cochain representing one twist, and $h$ is a link cochain. Write $v=B+dh$.

For the bare Wilson theory choose a measurable representative of each $SU(2)/\mathbb Z_2$ link, for example the lift $q_\ell$ of positive trace outside the null set. Write $U_\ell=(-1)^{h_\ell}q_\ell$. Under Haar measure the signs are independent fair bits, independently of the quotient links. Use all links here, without the internal tree restrictions of the [mass-gap draft](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/drafts/LATTICE_MASS_GAP.md?plain=1#L12801-L12809). Up to a common constant,

$$
Z[B]=\mathbb E_h W(B+dh),\qquad
W(v)=\int d\nu(q)\exp\left[\beta\sum_p(-1)^{v_p}s_p(q)\right],
\quad s_p(q)=\tfrac12\operatorname{Tr}q_{\partial p}.
$$

Equivalently, $Z[B]$ is proportional to the sum of $W(v)$ over all closed $v$ in the class $[B]$. Every fiber of $h\mapsto dh$ has the same size. The dual of $v$ is a magnetic sheet, in coordinates that depend on the choice of lifts. At a coarse scale we assume this representation with a **common strictly positive weight** $W$ for all classes being compared. Any sector-dependent normalization must be included in $W$. Establishing a useful such representation for the RG output is part of the problem.

Take the real logarithm on the finite group of closed cochains. Its characters are

$$
\chi_A(v)=(-1)^{\langle A,v\rangle},\qquad
A\in C_2/\partial C_3 .
$$

Indeed, changing $A$ by the boundary of a three-chain has no effect on a closed $v$. Finite Fourier inversion gives

$$
\log W(v)=J_0+\sum_{A\ne0}J_A\chi_A(v),\qquad
J_A=\mathbb E_{v\ \mathrm{uniform\ on}\ \ker d}
           [\chi_A(v)\log W(v)] .
$$

Fix one plaquette representative of each class, preferably a minimal filling. The estimate below depends on this choice. One can instead keep several representatives with coefficients summing to the same $J_A$. In particular, local closed surfaces bounding three-chains contribute only to $J_0$ and may be arbitrarily large in the logarithm.

Two facts distinguish this representation from a gas of independent plaquettes.

* $A$ may consist of scattered patches induced by integrating the continuous field. Each such interaction must be kept as one object.
* A closed $A$ of nontrivial homology is a direct contribution to the sector free energies. Dropping it by normalizing $W$ separately in each sector would discard the quantity under study.

For $t_A=\tanh J_A$, expand the exponential of each interaction and sum the link signs. Exactly,

$$
\frac{Z[B]}{e^{J_0}\prod_A\cosh J_A}
 =
\sum_{\mathcal F\subset\{A\}}
\mathbf 1_{\partial(\oplus_{A\in\mathcal F}A)=0}
(-1)^{\langle\oplus_{A\in\mathcal F}A,B\rangle}
\prod_{A\in\mathcal F}t_A .
$$

Here $\oplus$ is symmetric difference. The closed chain $\oplus A$ carries electric parity. A dense magnetic ensemble and a dilute expansion in these electric surfaces are compatible. The two statements concern conjugate variables.

## 3. A sufficient summability criterion

Let $L(A)$ be the set of links belonging to any plaquette of the chosen representative of $A$, and put $n_A=|A|$. This counts plaquettes, so $|L(A)|\le4n_A$. For some $m,b>0$ suppose

$$
\boxed{\displaystyle
D=\sup_{\ell}\sum_{A:\ell\in L(A)}
             |\tanh J_A|\,e^{(m+2b)n_A}\le b/4 .}
\tag{1}
$$

This is a sufficient smallness condition. Failure does not establish deconfinement. In particular, taking absolute values at this stage can lose useful cancellations.

**Claim.** For a single $12$ twist supported at fixed $x_1,x_2$ and all $x_3,x_4$ one has

$$
\left|\log\frac{Z[B]}{Z[0]}\right|
\le 2D\,N_3N_4\,e^{-mN_1N_2}.
\tag{2}
$$

**Proof.** Join two interactions when their link sets meet. Each selected family splits uniquely into connected components $\gamma$. Distinct components have disjoint link sets, so the boundary constraint holds separately on each. A polymer is one nonempty connected component satisfying that constraint. Its activity is the product of its $t_A$ times its twist sign. Put $n_\gamma=\sum_{A\in\gamma}n_A$. Two polymers are incompatible when their link sets meet, including self-incompatibility.

First bound the sum of connected families rooted at a specified link, ignoring the boundary constraint. Give an interaction weight $u_A=|t_A|e^{(m+b)n_A}$. The sum over connected sets with a specified root $A$ is bounded by the sum over rooted trees. To see this, choose a spanning tree of each set and relax the restrictions that labels on different branches be distinct. The unordered children of each vertex are bounded by the exponential series. With depth truncated at $r$ a majorant obeys

$$
R_0(A)=u_A,\qquad
R_{r+1}(A)=u_A\exp\left(\sum_{A':L(A')\cap L(A)\ne\varnothing}R_r(A')\right).
$$

If $R_r(A')\le u_{A'}e^{bn_{A'}}$, the exponent is at most $4n_A D\le bn_A$ by (1). Induction and a sum over root labels incident to a specified link give

$$
\sup_\ell\sum_{\gamma:\ell\in L(\gamma)}
   |z_\gamma|e^{(m+b)n_\gamma}\le D .
$$

Thus the incompatible sum for a polymer $\gamma$ is at most $4n_\gamma D\le bn_\gamma$. This is the Kotecký–Preiss criterion for the activities tilted by $e^{mn_\gamma}$, with size function $bn_\gamma$. The absolute sum of tilted log-clusters meeting a given link is at most $D$, by the pinned cluster estimate, or by adding a dummy polymer incompatible precisely with polymers meeting that link. Compare the [weighted cluster bound in the core](https://github.com/MathePhysics/4D_Wilson_Loop_RG/blob/e22d018d8d7766cc4055f491564284408193345a/Continuum%20Limit%20Drafts/BALABAN_CORE.tex#L11677-L11705).

Only log-clusters of odd total twist parity survive the difference of logarithms. Counting multiplicities, the mod-two sum of their plaquettes is closed and pairs oddly with every translated representative of the same twist. The $N_1N_2$ disjoint stacks therefore force total size at least $N_1N_2$. Pin the cluster to one plaquette of the original stack, using one fixed edge of each possible pinning plaquette. Removing the tilt costs $e^{-mN_1N_2}$. There are $N_3N_4$ possible pins, and the difference of signs contributes a factor two. This proves (2).

If the block side is $s$ in physical units, the exponent is $m R_1R_2/s^2$. For an area bound uniform in the microscopic cutoff one needs a uniform positive lower bound on $m/s^2$ and control of the prefactor. With fixed $s,m,b$ the displayed bound has that property. The [Tomboulis–Yaffe inequality](https://arxiv.org/pdf/0808.3442#page=4) can then be applied on admissible original lattices if the blocking has preserved the twist ratio. Passage to a renormalized continuum Wilson-loop functional is a separate limit.

## 4. What the continuous integral has to supply

A way to estimate (1) is to retain a possibly strongly interacting positive reference measure $\nu_0$ for all variables independent of $v$ and write

$$
W(v)=W_0\left\langle
\exp\sum_\alpha f_\alpha(q)\chi_{A_\alpha}(v)
\right\rangle_{\nu_0}.
$$

The index $\alpha$ can include a block, a region label and a choice of Fourier component of its dependence on the signs. If all neutral pieces can be absorbed, each remaining $A_\alpha$ is nonzero. The $f_\alpha$ may be correlated. The reference measure must describe the actual residual variables, including any correlations or constraints summed over in the density.

Introduce a common scalar parameter $z$ multiplying the sum. Taylor expansion of its logarithm at zero has coefficients

$$
\frac{1}{n!}\sum_{\alpha_1,\ldots,\alpha_n}
\kappa_{\nu_0}(f_{\alpha_1},\ldots,f_{\alpha_n})
\,\chi_{A_{\alpha_1}\oplus\cdots\oplus A_{\alpha_n}}(v).
$$

Repeated indices are included. A direct sufficient test, before combining representatives, is

$$
\sup_\ell\sum_{n\ge1}\frac1{n!}
\sum_{\alpha_1,\ldots,\alpha_n:
\ell\in\cup_i L(A_{\alpha_i})}
e^{(m+2b)\sum_i |A_{\alpha_i}|}
\left|\kappa_{\nu_0}(f_{\alpha_1},\ldots,f_{\alpha_n})\right|
\le b/4.
\tag{3}
$$

Assume the finite-volume generating integral is analytic along $0\le z\le1$ and near zero, as for bounded inputs with finitely many labels. Absolute convergence in (3) then identifies the series at one by continuity and analytic continuation. Assign each cumulant to the actual symmetric difference of its representatives, dropping trivial characters. The new size cannot exceed the sum of the constituent sizes, and $|\tanh x|\le |x|$ for real $x$. This gives (1) with the freedom to split representatives. The absolute values in (3) discard cancellations between cumulants that contribute to the same character. The direct Fourier test (1) avoids the Taylor expansion entirely.

### One way to prove (3)

Suppose for every order one can bound the connected cumulant by

$$
|\kappa(f_1,\ldots,f_n)|\le
\prod_i a_{\alpha_i}
\sum_{T\ {\rm tree\ on}\ [n]}
\prod_{ij\in T}K_{\alpha_i\alpha_j}
$$

with a symmetric nonnegative kernel. The tree for $n=1$ has unit weight. Set $u_\alpha=a_\alpha e^{(m+2b)|A_\alpha|}$. It suffices to find nonnegative allowances $r_\alpha$ with

$$
\sum_\gamma K_{\alpha\gamma}u_\gamma e^{r_\gamma}\le r_\alpha,
\qquad
\sup_\ell\sum_{\alpha:\ell\in L(A_\alpha)}
u_\alpha e^{r_\alpha}\le b/4 .
$$

Indeed pinning one index replaces $1/n!$ by at most $1/(n-1)!$. Summing labelled rooted trees gives the recursion of Section 3 with kernel $K$ in place of the overlap indicator. The induction bound is now $u_\alpha e^{r_\alpha}$. This also explains why a separate uncontrolled factor $n!$ in front of the tree sum is dangerous.

For example, if $K_{\alpha\gamma}$ is bounded by a sum of $C e^{-\lambda d(x,y)}$ over blocks $x,y$ in the respective supports, its spatial sum costs a factor of order $\sum_{y\in\mathbb Z^4} C e^{-\lambda|y|}$ per block of the first support, times the weighted activity rooted at the second block. Exponential decay must hold in physical block units with adequate amplitudes. A two-point mass estimate alone supplies neither the higher cumulants nor the activity bound.

### A check that rules out a naive microscopic argument

In the bare representation, factor each plaquette exponential into its even and odd parts. Define

$$
d\nu_{\rm ev}(q)\ \propto\
  \prod_p\cosh(\beta s_p(q))\,d\nu(q),
\qquad t_p(q)=\tanh(\beta s_p(q)).
$$

Then the coefficient of a closed electric surface $S$ before taking the logarithm, relative to the empty surface, is $\langle\prod_{p\in S}t_p\rangle_{\nu_{\rm ev}}$. For two separated elementary cube boundaries $S_1,S_2$, the difference from factorization is the covariance of those two products. It can be nonzero even for disjoint link supports. An expansion treating such supports as automatically independent drops this interaction.

There is an additional obstruction at large bare $\beta$. On a fixed finite lattice the even measure concentrates on configurations with every $|s_p|$ near one. This follows by comparing the maximum of $\sum_p|s_p|$ to its strict deficit off a neighborhood of the maximizers. Haar measure gives every neighborhood of the identity positive weight. At a maximizer each plaquette equals a center element. The cube Bianchi identity makes their product around an elementary cube $+1$, since parallel transports drop out for central plaquettes. Consequently, for $S=\partial c$,

$$
\lim_{\beta\to\infty}\left\langle\prod_{p\in S}t_p\right\rangle_{\nu_{\rm ev}}=1 .
$$

This rules out treating these elementary cube activities as uniformly small on the fine lattice. It does not rule out a reorganization which first sums the homologically trivial sector or blocks to a physical scale.

## 5. A test for a magnetic effective model

For a surface model on a periodic lattice define $M_b$ by summing its weights over magnetic sheets of class $b$, including any color, orientation, contact or monopole labels. The model needs an explicit rule that conserves the net center charge at every junction. For $SU(2)$, define the normalized Fourier coefficients on the group of six twist bits by

$$
\widehat P(e)=\frac{\sum_b(-1)^{\langle e,b\rangle}M_b}{\sum_b M_b}.
$$

For the exact weight in Section 2, $M_b$ is proportional to $Z[b]$. For a model it is a proposed matching observable. Fourier inversion gives

$$
\frac{M_0-M_B}{M_0}=
\frac{2\sum_{e:\langle e,B\rangle=1}\widehat P(e)}
     {\sum_e\widehat P(e)} .
$$

If one sums only over temporal twists at fixed spatial twist, the corresponding three-bit transform is the electric-sector projection. The full six-bit transform is a homology diagnostic and need not have positive coefficients.

For a simple exact example take $M_b=\sum_{dv=0,\,[v]=b}\prod_p e^{K(-1)^{v_p}}$. Expanding in $\tanh K$ and summing the links gives Section 2 with a single-plaquette interaction. In the small-$K$ regime the magnetic plaquette signs fluctuate strongly, while the electric surface expansion is dilute. At $K=0$ all classes have identical weight, with no requirement to assign a small probability to each magnetic sheet.

[Junior and Oxman, Sections IV, VI, VII and Appendix A](https://arxiv.org/abs/2411.04325), give a lattice representation of ensembles of center vortices and chains with matrix weights, contact interactions and junction rules. Those rules suggest observables for fitting $M_b$. Their emergent link fields describe the vortex ensemble. Identifying their plaquette frustration with the original Yang–Mills twist would require checking which source computes which Fourier transform. Their [2025 review](https://arxiv.org/abs/2508.02341) explains the source for an ordinary Wilson loop.

A proposed matching can be tested by placing the model on the same four-torus, summing all magnetic winding classes with consistent boundary conditions, and comparing $\widehat P(e)$ for several aspect ratios. Restricting the generator to the trivial class makes this test impossible. Agreement at finite sizes is evidence for a model. For a proof one needs uniform estimates, for example (1) for the combined effective logarithm with room for the error, or a comparison of sector ratios with an error of the required area order. A small error per unit volume can exceed the entire signal.

The [2026 spatial ’t Hooft-loop calculation](https://arxiv.org/abs/2604.05950) and the [field-strength correlation calculation](https://arxiv.org/abs/2510.19103) probe a three-dimensional equal-time wave functional. They motivate testing the cost of defects and the range of correlations. Neither result estimates (3) for the four-dimensional Wilson measure.

For an explicit stability test, push the proposed model down to the same mod-two plaquettes by summing all labels with fixed net sheet $v$. Suppose the resulting weight $W_{\rm mod}(v)$ is positive and uses the same conventions for the lifts and twists. Expand $\log(W/W_{\rm mod})$ in the same characters with coefficients $\Delta J_A$. With common representatives, $|\tanh(x+y)|\le|\tanh x|+|y|$ for real $x,y$. Thus a sufficient matching condition is

$$
D_{\rm mod}+
\sup_\ell\sum_{A:\ell\in L(A)}
   e^{(m+2b)|A|}|\Delta J_A|\le b/4 .
$$

This asks for a bound per link on the full interaction error. It avoids demanding exponentially precise agreement of two extensive partition functions separately. A model with forbidden configurations needs a different comparison or an explicit treatment of the constraints before taking logarithms.

A related study by [Oxman, Mickley and Leinweber, Section III](https://arxiv.org/abs/2611.09865) uses a three-dimensional Villain approximation to organize Cartan currents by center charge and examines vortex chain geometry in $SU(3)$ and $SU(4)$. Grouping fluxes by their net center charge is useful here. Its measured chain parameters describe magnetic networks and cannot be substituted for the electric surface weights of (1).

## 6. A first calculation on the RG output

Use the unmarked density. Choose a physical block size and retain the same normalization in all twist classes. Integrate the neutral degrees of freedom before estimating the center coefficients. Compute the one-plaquette coefficient and the connected corrections for two adjacent and two separated plaquettes, with a fixed representative convention. Repeat at a second microscopic cutoff for the same physical grid. This can falsify a proposed smallness estimate. Proving it requires control of the tail at all orders and of weights that already wrap the periodic box.

Condition (1) is one possible target. A more economical proof might resum all contributions with trivial electric homology nonperturbatively and bound only the activities that change the global sector. The difficulty then moves to controlling the normalized correlations in that resummed ensemble.
