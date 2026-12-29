---
translationKey: sunrise
lang: en
englishOnly: true
title: "From a measured three-body cut to the uncut sunrise"
description: "Exact forms, the extra equal-mass relation, the height input and a dispersion proof for the uncut function."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/sunrise.pdf
draft: false
---

Version 0.1 · Part 9 of 11 · 6 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=48)

**Abstract.** A cut can prove an obstruction to a proposed function class. Its vanishing generally leaves a reconstruction problem. For the four-dimensional sunrise with a polynomial numerator in one pair invariant, the complete spectrum and local power counting solve that problem. We derive the reduction of the measured moments, exhibit an equal-mass zero relation that is not an exact differential, and show how a common subtraction transfers the cut criterion to the uncut function. The input from the height calculation for the unequal-mass elliptic surfaces is isolated.

## The real oval

Write $a=m_1^2,b=m_2^2,c=m_3^2$ for three fixed positive squared masses. Let $s>(m_1+m_2+m_3)^2=\tau$ and $t=(p_1+p_2)^2$. In the two-equal case choose the equal pair for $t$. Set

$$
 \lambda(x,u,v)=(x-u-v)^2-4uv,\quad
 Q(t)=\lambda(t,a,b)\lambda(s,t,c),\quad y^2=Q(t).
$$

The measured moment and the labelled three-particle phase space are

$$
 J_s[P]=\int_{(m_1+m_2)^2}^{(\sqrt s-m_3)^2}
             P(s,t)\,\frac{\sqrt{Q(t)}}t\,dt,\qquad
 \Phi_3=\frac{J_s[1]}{128\pi^3s}.
$$

The two-body factors in the sequential phase-space decomposition are $\sqrt{\lambda(s,t,c)}/(8\pi s)$ and $\sqrt{\lambda(t,a,b)}/(8\pi t)$, with $dt/(2\pi)$ between them. This fixes the constant and the positive root. There is no identical-particle factorial for labelled fields.

The four ordered branch points are $(m_1-m_2)^2$, $(m_1+m_2)^2$, $(\sqrt s-m_3)^2$, $(\sqrt s+m_3)^2$. The middle interval on the positive sheet and its return on the negative sheet form a real oval $\gamma$. Thus $\oint_\gamma P\eta=2J_s[P]$ for $\eta=y\,dt/t$. Work on the smooth generic fibre over $K=\mathbb C(s)$ with $P\in K[t]$. All assertions of vanishing refer to functions of $s$.

## Exact forms give a finite algorithm

Differentiation on the curve gives

$$
\begin{aligned}
 \mathcal T_{\ne}h&=t(Qh'+3Q'h/2),&
 (\mathcal T_{\ne}h)\eta&=d(hy^3),\\
 \mathcal T_=h&=Qh'+(3Q'/2-Q/t)h,&
 (\mathcal T_=h)\eta&=d(hy^3/t).
\end{aligned}
$$

Use the second operator when $a=b$, so $Q/t$ is polynomial. Both primitives vanish at the physical endpoints. The second primitive is regular over $t=0$ in the equal-pair case, since $t$ is then the square of a local parameter up to a unit.

Conversely suppose $P\eta$ has a rational primitive on the curve. Project to the odd part under $y\mapsto-y$ and write it as $f(t)y$. A derivative cannot have a nonzero simple residue. For $a\ne b$ the possible simple poles over $0$ therefore require $P(0)=0$. A finite pole of the primitive would give a higher pole in its differential, which is impossible. A pole of $f$ at a branch point also gives a pole of $fy$, since locally $t-t_0$ has order two and $y$ order one. Hence $f$ is polynomial.

At any nonzero branch point $t_0$ the form $P\eta$ vanishes at least quadratically in a square-root coordinate. The constant term of $d(fy)$ forces $f(t_0)=0$. Thus $Q$ divides $f$ for $a\ne b$. When $a=b$ the zero branch point imposes no such condition and $Q/t$ divides $f$. This proves completeness of the displayed **exact** relations.

On $h=t^n$ the leading terms are $(n+6)t^{n+4}$ and $(n+5)t^{n+3}$, respectively. Removing the current highest term therefore terminates and leaves a unique representative through degree three or two. If $Q=\sum_{j=0}^4 q_jt^j$ and $I_j=J_s[t^j]$, the recurrences are

$$
 \sum_{j=0}^4(n+3j/2)q_j I_{n+j}=0 \quad(a\ne b),
$$

$$
 \sum_{j=1}^4(n-1+3j/2)q_j I_{n+j-1}=0 \quad(a=b).
$$

Each step touches at most five coefficients. For a dense polynomial of degree $d$ this gives $O(d+1)$ operations in $K$, without any bound on the bit lengths of those rational functions.

## When the physical chain adds a relation

Take $a=b=c$. The three pair invariants sum pointwise to $s+3a$ and permutation symmetry gives equal moments. Thus

$$
 3J_s[t]=(s+3a)J_s[1].
$$

Put $S=s+3a$. Now $Q=t^4-2St^3+S^2t^2-4a(s-a)^2t$. Expanding the branch with $y\sim t^2$ at infinity gives $y=t^2-St-2a(s-a)^2/t+O(t^{-2})$. The residue of $(3t-S)\eta$ there is $6a(s-a)^2$. It is nonzero as a rational function of $s$, ruling out an exact differential. The physical symmetry kills a class left visible by the integration-by-parts reduction.

To see why this completes the list, let $M^-$ be odd de Rham cohomology with the two infinities removed and, when $a\ne b$, also the two points over zero. The compact submodule $V=H^1(E_s)$ has rank two. The residue quotient has one dimension per removed exchanged pair. The preceding remainders have dimensions four and three, respectively, and span $M^-$ by the exactness calculation.

The collision of the middle roots at the normal threshold, while the other roots remain separate, gives nonconstant $j$. The compact monodromy is Zariski dense in $\mathrm{SL}_2$ and the oval has nonzero compact projection. Hence the kernel of the physical period map intersects $V$ trivially. For equal masses it has dimension at most one, since it injects into the residue quotient. The permutation relation supplies precisely that dimension. Eliminate the linear term to leave $1,t^2$.

For the other two mass patterns we use the manuscript's elliptic-surface calculation as input. In the order of the zero and infinite point differences, where present, the height matrices are

$$
 G_{\rm distinct}=\begin{pmatrix}4&0\\0&4/3\end{pmatrix},
 \qquad G_{\rm pair}=(4/3).
$$

These are heights of the actual point differences. The computation includes the special mass triangle equalities. This edition does not reproduce the blow-ups and fibre corrections.

Here is the role of that input. A horizontal class gives an invariant Betti section. On the affine smooth base the low-degree Leray sequence lifts it to the first cohomology of the total open surface because the base has vanishing second cohomology. The residue sequence then forces the indicated combination of horizontal boundary divisors to be equivalent in cohomology to a vertical combination. Projecting away the zero section and fibre components makes its height pairing zero. Nonsingularity of $G$ excludes any such nonzero residue vector. The compact submodule has no invariants either.

The period kernel injects into the trivial residue module. A nonzero differential submodule of a trivial module has a constant basis, as differentiation of a reduced echelon basis shows. The lift of a constant vector into the kernel would then be horizontal, since its derivative belongs both to the kernel and to $V$. The preceding exclusion rules this out. The physical kernel therefore adds no further relations for distinct masses or a single equal pair, subject to the height input.

## Why a surviving moment is not an ordinary MPL

All punctures in the above problem are real points of the curve, including the sheets over zero when these occur. This fact strengthens a nonzero period into a function-class obstruction.

Suppose a period of the oval admits a finite ordinary multiple-polylogarithmic expression with algebraic prefactors and arguments. Pass to a finite cover making these data single valued. Replace the corresponding subgroup by a finite-index normal subgroup stable under geometric complex conjugation, by intersecting the normal core with its conjugate. Let $W$ be the rational span of the orbit of $\gamma$ and $T$ the peripheral homology generated by small puncture loops.

The compact quotient $W/(W\cap T)$ has no trivial quotient by the dense compact monodromy. The coinvariants of $W$, obtained by imposing $\rho(g)v=v$, must consequently be generated by the image of $W\cap T$. Complex conjugation reverses the peripheral loops around real points, so it acts by minus one there. On the other hand it fixes the real oval pointwise. The class of $\gamma$ is therefore equal to its own negative in the coinvariants, and vanishes. It generates those coinvariants, so they are zero.

A finite MPL and its continued branches on the cover lie in a finite unipotent representation, by the filtration by word length. Integrating against the transported cycles gives an equivariant map from the complexification of $W$ to this branch space. A nonzero unipotent image would have a nonzero trivial quotient, contradicting the vanishing of coinvariants. Thus the purported ordinary period must vanish identically. This argument uses geometric conjugation on cycles, independent of complex conjugation of the value of the integral.

## A mass triangle as a check

For masses $(1,2,3)$ and $s>36$, one has

$$
 Q=(t^2-10t+9)[t^2-2(s+9)t+(s-9)^2].
$$

The $n=0$ recurrence gives

$$
 I_4=\frac{10s^2-162s+972}{4} I_1
 -\frac{s^2+2s+270}{2} I_2
 +\frac{3s+42}{2} I_3.
$$

At $s=49$ the interval is $[9,16]$. The companion script integrates all four moments on that interval and compares both sides. The general identity follows from the primitive $2y^3/3$ for $tQ'\eta$. A check at a single energy alone would not determine the kernel over $K$.

## Recovering the uncut graph

Take three independent free massive scalar fields and the normal-ordered local product $O_n$ obtained by applying $(-\Box)^n$ to the first two fields together before multiplication by the third. Use the normalization

$$
 F_n(s)=256\pi^4 i\int d^4x\,e^{ipx}
 \langle0|T^* O_n(x) O_0(0)|0\rangle_R,\qquad p^2=s .
$$

At separated points the Wick contraction is the differentiated product of the first two Feynman propagators times the third. In momentum space this inserts $t^n$ in the sunrise. The complete Wightman spectrum has just the three labelled particles. With $\widehat W=2\pi\theta(p^0)\rho(p^2)$ its density before the overall factor is $\Phi_3[t^n]/(2\pi)$. Therefore

$$
 \frac{\operatorname{Disc} F_n}{2\pi i}=\frac{J_s[t^n]}s .
$$

There is an important locality qualification. The scaling degree of three four-dimensional scalar propagators with $2n$ derivatives is at most $6+2n$. Two power-counting extensions can differ by delta derivatives through order $2n+2$, hence by a Lorentz-scalar polynomial of degree at most $n+1$ in $s$. Contracting a divergent two-line subgraph identifies both vertices and leaves a tadpole. It supplies no further spectrum. This reasoning is specific to the two-vertex graph.

Fix a total polynomial degree bound $B$, a spacelike point $s_0<0$ and $N=B+2$. Form $F_P=\sum_n p_n(s)F_n$ for $P=\sum_n p_n(s)t^n$ before subtracting the Taylor polynomial of order $N-1$ at $s_0$. Denote the operation by $\mathcal R_N$. Every permitted local ambiguity has degree at most $B+1$. The subtracted dispersion formula is

$$
 \mathcal R_N F_P(s)=(s-s_0)^N
 \int_\tau^\infty\frac{J_x[P(x,t)]}{x(x-s_0)^N(x-s)}\,dx .
$$

Indeed the spectral time ordering agrees with the Wick product away from the origin. The difference of the extensions is local and is removed by the same Taylor conditions. On the physical interval $\sqrt{\lambda(t,a,b)}\le t$ and $\sqrt{\lambda(x,t,c)}\le x-t$, so $J_x[P]=O(x^{B+2})$. The integrand decays as $O(x^{-2})$ and the shrinking threshold interval is locally integrable. The boundary value uses $x-s-i0$.

## What the algorithm returns

Let $r(P)$ denote the physical remainder. Its basis is $1,t,t^2,t^3$ for three distinct masses, $1,t,t^2$ for the equal pair and $1,t^2$ for three equal masses. If $r(P)=0$, the entire spectrum in the last formula vanishes. Conversely, if the subtracted function were an ordinary MPL its discontinuity would be ordinary, which forces the measured moment to vanish. Thus under the stated hypotheses

$$
 r(P)=0\quad\Longleftrightarrow\quad
 \mathcal R_N F_P=0\quad\Longleftrightarrow\quad
 \mathcal R_N F_P\in\mathcal M .
$$

Since $\deg_s q_j\le4-j$, the recurrences preserve the total-degree bound. For $r(P)=\sum_i r_i(s)t^i$, the uncut answer is $\mathcal R_N(\sum_i r_i F_i)$. Subtracting individual moments to the larger common order before multiplying by energy-dependent coefficients would change the scheme. For example inserting $c_0(s-s_0)^{N-1}$ into $F_0$ inside the equal-mass relation produces the spurious term $-c_0(s-s_0)^N$ after the common subtraction when $N>2$. The allowed ambiguity of $F_0$ was only linear.

Rational exterior coefficients can be cleared first. After division back the zero-remainder output is determined modulo rational functions, which may have poles. No all-orders regulator identity, arbitrary soft denominator or fixed-value arithmetic classification is implied.

## References and evidence

- [Davydychev and Delbourgo](https://arxiv.org/abs/hep-th/0311075), three-body phase space. [Remiddi and Tancredi](https://arxiv.org/abs/1311.3342), Appendix D, and [Caleca and Remiddi](https://arxiv.org/abs/2407.13378), §§4, 7–8, for moment reduction and the equal-mass relation.
- [Lvovski](https://arxiv.org/abs/1705.02129v5), Corollary 4.5, for monodromy. [Schütt and Shioda](https://arxiv.org/abs/0907.0298), §11.8, for heights. [Brunetti and Fredenhagen](https://arxiv.org/abs/math-ph/9903028), Theorem 5.3, for local extensions.
- Yu Zhehao, *Physical periods of Feynman graphs*, §§9.0.5, 9.4–9.6, equations (147)–(160). The height data are source claims. Integration by parts and the symmetric first moment have established precedents.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · Rational Taylor coefficients at zero momentum](/en/notes/low-energy/)

[Next · Recovering a hard process from Compton spectra](/en/notes/beam-recovery/)
