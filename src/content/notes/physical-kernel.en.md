---
translationKey: physical-kernel
lang: en
englishOnly: true
title: "Which periods survive a physical measurement?"
description: "The observable, the two bounds on its kernel and the shared six-line contribution in an eight-column test."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/physical-kernel.pdf
draft: false
---

Version 0.1 · Part 1 of 11 · 6 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=2)

**Abstract.** Two graphs can contribute the same non-polylogarithmic function. A list of curves counts that contribution twice, while a measurement may cancel it altogether. We formulate the question for a specified coefficient and a specified physical chain. We then work out the smallest mixed cancellations in the eight original numerator slots of two non-planar families. The argument distinguishes the analytic input that identifies a detector from the linear algebra that makes its consequences reproducible.

## A function and its allowed coefficients

Consider first a two-dimensional example. Two polarizations give $F_1=E+P$ and $F_2=-E+Q$, where $P,Q$ are ordinary multiple polylogarithms (MPLs) and $E$ lies outside their span. The sum is ordinary even though both projections separately require $E$. If the second projection were instead $-aE+Q$, cancellation would require weights in the ratio $a:1$. Whether those weights are allowed has become part of the question.

Fix external labels, masses, a kinematic open set, the powers of propagators, dimension, causal prescription, subtraction scheme and Laurent coefficient. A numerator determines a differential form. Positive energy, external states and the prescription specify a relative integration chain, including its orientation and boundary. Contracting, integrating and subtracting in the stated order gives the **uncut** germ $F(v)$ for an allowed input $v$. The input can include weights on several diagrams. If the weights depend on the regulator, expand the product before selecting the coefficient.

Choose a field $k$ of allowed weights. We use rational functions regular on a smaller open set with equal values on the two lips of each measured cut. Poles away from that set are harmless. A weight with its own discontinuity requires a new product rule. Work with a finite-dimensional $k$-space $V$ of inputs and a $k$-space $\mathcal M$ of finite MPL expressions with algebraic arguments and prefactors, including fixed complex constants. In particular, the question concerns variable dependence. It does not classify the arithmetic of a particular value.

The composite of $F$ and the quotient by $\mathcal M$ has kernel

$$
K=\{v\in V:F(v)\in\mathcal M\}.
$$

Its rank is the number of independent directions needed beyond the chosen background. A change of basis preserves that rank. It can change the minimum number of nonzero entries in a relation. Whenever we count terms below, the basis is fixed.

## Two bounds that meet

A physical discontinuity is a signed sum over all open chains separating the prescribed external states. A test on an individual residue only defines a test on the sum after one controls the other chains. Suppose a linear operation on that sum kills the discontinuity of every allowed MPL. It may, for instance, isolate a nonzero holomorphic Abelian primitive after continuation and reduction. Stack such operations in a linear map $L$. The same-lip assumption on weights makes the construction $k$-linear. Closure under common analytic continuation gives $K\subseteq\ker L$.

For the reverse inclusion construct ordinary **uncut** combinations. A graph reflection, a contact reduction or a rational integration sequence can supply such a combination, provided all endpoint terms, contracted integrals and counterterms are restored. Let $C$ be their span. We have

$$
 C\subseteq K\subseteq\ker L,\qquad
 \operatorname{rank}L\leq\dim(V/K)\leq\dim V-\dim C.
$$

**Completion criterion.** If $\dim C+\operatorname{rank}L=\dim V$, then $C=K=\ker L$.

Indeed the rightmost space has dimension $\dim V-\operatorname{rank}L$. Both inclusions are then equalities. Without equality, $\ker L/C$ measures the ambiguity. The zero reading of a cut places an input in the larger space only. A threshold exponent can locate the opening of a chain while leaving this ambiguity intact.

For an elementary failure of completeness, take $V=k^3$, $L(v)=v_1$ and $C=k e_3$. Both $K=C$ and $K=k e_2+k e_3$ fit those data. The second coordinate needs a separate detector or an uncut construction. Increasing numerical precision on the first coordinate cannot decide it.

## A crossed channel with eight original inputs

Use the unpermuted labels of Becchetti et al., Appendix B. Four external legs are lightlike, $s+t+u=0$ and $D=4-2\epsilon$. Keep the original loop normalization and unit propagator powers. Use fixed-scale UV minimal subtraction. The measured coefficient is

$$
 [\epsilon \sum_j a_j\mathcal J_j]_{\epsilon^0}
 =\sum_j a_j[\mathcal J_j]_{\epsilon^{-1}}
$$

for regulator-independent weights. In particular it is the simple pole of the unweighted Laurent expansion. The bare finite coefficient presents a different problem.

Assign squared masses $0,A,B$ to edge groups $(1,4,6),(2,8),(3,7)$ in NPA. Interchange the first two assignments in NPB. Take $A,B>0$, $d=A-B\ne0$. In either crossed window use $T=t$ for cut $247$ or $T=u$ for cut $348$ and require

$$
 T>(\sqrt A+\sqrt B)^2,\qquad 0<-s/T<1.
$$

The measured object is an energy germ even on a fixed-angle ray. These split masses define a deformation of the single-mass benchmark. No conclusion about a degenerate equal-mass fibre follows by dividing by $d$ and then setting $d=0$.

Order the NPA columns by $1,X,X^2$ with original labels $146,143,145$. Order NPB by $1,U,V,U^2,UV$ with labels $147,148,149,150,151$. The symbols denote the numerator slots in that order. In particular $V$ here is a numerator label, independent of the abstract input space. Formula (1320) of the manuscript gives the following compact form, with $v=B-t$:

$$
D_A=\begin{pmatrix}
0&0&0\\0&0&0\\1&v&v^2\\
1&B+s/2&B^2+s(2B+s)/2
\end{pmatrix},
$$

$$
D_B=\begin{pmatrix}
1&B&0&B^2-sd&-ud\\
0&s&u&s(2B+s)&u(B+s)\\
0&0&0&0&0\\
0&0&0&0&-su/2
\end{pmatrix}.
$$

Set $D=(D_A\ D_B)$. The first two rows read the two marked-point contributions of NPB, the third reads a soft endpoint of NPA, and the last compares a shared six-line contraction.

**Analytic input.** The manuscript identifies these rows after cut reduction and supplies uncut ordinary constructions for the kernel through its earlier equations (1310)–(1313). We use that identification as an input. In particular one needs the common deleted-line integral in the original dimension and the contact terms of the collinear reductions. The rank computation below proves neither the identification of the measured cut nor the absence of further uncut terms. All physical classifications below depend on that input.

## Why one direction is shared

Write $e_i$ for the four output coordinates. The first two NPA columns span $e_3,e_4$ because their determinant in these rows is $t+s/2$. On the $t$ window this is positive. On the $u$ window it is $-u-s/2<0$. The first and third NPB columns span $e_1,e_2$ since $u\ne0$. Its mixed column adds a nonzero multiple of $e_4$. Thus

$$
 \dim \operatorname{im}D_A=2,\quad
 \dim \operatorname{im}D_B=3,\quad
 \operatorname{im}D_A\cap\operatorname{im}D_B=k e_4 .
$$

The total rank is four and the kernel has dimension four. Deleting the mixed slot removes precisely the intersection. Two topologies with five separate readings have only four joint readings.

Put $P=X+t-B$ and $H=UV-(B+s)V+ud$. The first is in NPA, the second in NPB. Multiplication by the displayed blocks gives

$$
 D_A P=(t+s/2)e_4,\qquad D_B H=-su\,e_4/2.
$$

The first two rows of the second identity cancel separately, including the $ud$ in the constant slot. The combination $su\,P+(2t+s)H$ therefore gives zero in all four rows. In original labels this is

$$
\begin{aligned}
 &su\,[\mathcal J_{143}+(t-B)\mathcal J_{146}]\\
 &+(2t+s)[\mathcal J_{151}-(B+s)\mathcal J_{149}
             +ud\,\mathcal J_{147}].
\end{aligned}
$$

The conclusion under the analytic input is an ordinary simple-pole coefficient. The coefficient need not vanish. In particular, this relation cannot be substituted as a zero integral into a reduction table.

## Why five terms are necessary

A genuine mixed cancellation has nonzero images from both families. Each must lie in $ke_4$. Every individual NPA column has nonzero third component as a function on the window. At least two are required. An NPB combination must use $UV$ and kill both marked-point rows. No other single column will do. To verify the last assertion, the minors of columns $1,2,3,4$ against column $5$ in the first two rows are, respectively,

$$
 u(B+s),\quad u(B^2+As),\quad du^2,\quad uB(B^2+As).
$$

All are nonzero as germs. Thus the lower bound is $2+3=5$, attained above.

One can also enumerate every inclusion-minimal dependent set. The three NPA minors in rows three and four are

$$
 t+s/2,\quad B(2t+s)-t^2+s^2/2,\quad
 v[B(t+s/2)+s(t+s)/2].
$$

Each is a nonzero function along any allowed ray. The other six NPB minors, among its first four columns in lexicographic order, are

$$
 s,\quad u,\quad s(2B+s),\quad Bu,\quad
 s(B^2+As),\quad -u(B^2-sd).
$$

Consequently all three NPA columns give one minimal dependence. Any three of the first four NPB columns give another, for four choices. A dependence confined to NPB cannot use $UV$, as only that column reaches $e_4$. For a mixed dependence select two NPA columns and two of the first four NPB columns together with $UV$. Both pairs can meet their respective cancellation constraints, uniquely up to the common scale. The nonzero minors exclude a smaller dependence. Any larger set contains a smaller one, since the full rank is four. This gives

$$
 1+\binom43+\binom32\binom42=23
$$

minimal supports, eighteen of them mixed. Rank is invariant under reparametrizing the inputs, while this count is attached to the published slots.

## A reproducible check and a limit of the test

Take $A=4,B=1,s=-7,t=16,u=-9$. The threshold is $9$ and $-s/t=7/16$. Here $d=3$, $t+s/2=25/2$ and $-su/2=-63/2$. The eight coefficients of the displayed cancellation become

$$
(945,63,0,-675,0,150,0,25).
$$

The NPA contribution to the fourth row is $1575/2$. NPB supplies its negative. The remaining three rows vanish independently. The accompanying check enumerates subsets exactly at this point. The polynomial minors above explain why an isolated exceptional energy should never decide a germ-level classification.

Replacing the required simple pole by the finite term, removing a labelled cut from the sum, or moving to equal masses changes the problem. So does evaluating the energy before testing a rational identity. The useful invariant throughout is the quotient for the specified physical operation.

## Sources and scope

- M. Becchetti et al., [heavy-quark diphoton amplitudes, §§4.1–4.2 and Appendix B](https://arxiv.org/abs/2502.00118v1), with [the benchmark data](https://zenodo.org/records/15039069). These fix the reference slots. The split-mass detector is a claim of the present research manuscript.
- Yu Zhehao, *Physical periods of Feynman graphs*, general introduction and equations (1310)–(1321). The algebra in this article is checkable from the displayed matrix. The upstream cut and uncut certificates require separate review. No independence from every possible integral identity is asserted.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Next · A five-line integral on its causal sheet](/en/notes/five-lines/)
