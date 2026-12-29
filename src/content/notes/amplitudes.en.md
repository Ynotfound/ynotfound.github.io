---
translationKey: amplitudes
lang: en
englishOnly: true
title: "From integral coefficients to diphoton amplitudes"
description: "How the five inputs enter the physical sum, what the colour projection transfers and how to test the convergence of a whole input space."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/amplitudes.pdf
draft: false
---

Version 0.1 · Part 3 of 11 · 6 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=14)

**Abstract.** A scalar integral with an ordinary polylogarithmic expression supplies only one entry in a helicity amplitude. We identify five required inputs in a common routing, show how two seven-line combinations use the same five-line source, and carry the resulting sufficient function class into a colour coefficient of heavy-quark diphoton production. We state explicitly which analytic reductions are inherited. We also prove an absolute-convergence test for a 27-dimensional parameter space on the seven-line graph.

## Route the integral before naming the function

Use $M=m^2>0$, $p^2=Q^2=(P-p)^2=(Q-P)^2=0$, $P^2=s$ and $(Q-p)^2=t$. Put $S=s/M$, $T=t/M$ and $U=-S-T$. Define $d(h)=h^2-M$ and keep a common $+i0$ throughout:

$$
\begin{aligned}
(D_1,D_2,D_3,D_4)&=(d(l),d(l+p),d(l+P),d(l+Q)),\\
(D_5,D_6,D_7,D_8)&=(d(k),d(k+p),d(k+P),d(k+Q)),\\
D_9&=(l-k)^2 .
\end{aligned}
$$

Let $[i_1\ldots i_n;N]$ denote the integral of $N/\prod D_{i_j}$, with measure $d^4l\,d^4k/(i\pi^2)^2$ when the four-dimensional coefficient is finite. Repeated indices mean repeated powers and the default numerator is one. Dimensional regularization is retained whenever different terms must first be combined. Set

$$
 r_S^2=S(S-4),\quad r_{ST}^2=ST[ST-4(S+T)],\quad
 \mathcal R^2=S[S(T-1)^2-4T^2].
$$

Use the Euclidean roots initially. The five-line source is $I_0=M^2[123889]$ and $H=-\mathcal R I_0$. The two copies of $8$ are essential. Define

$$
\begin{aligned}
 J_1&=[23589],& J_2&=[125789;D_6],\\
 j_1&=MJ_1,&j_3&=M^2[125789],\\
 j_4&=M^2[1235789;D_6],&j_5&=M[13579],\\
 j_6&=M[1235789;D_4D_6],&j_7&=M^2[135789],\\
 j_8&=M^2[123578].
\end{aligned}
$$

In this notation the remaining four coefficients are

$$
\begin{aligned}
 F_{25}&=r_{ST} j_3, & F_{26}&=tJ_1+sJ_2,\\
 G_{28}&=2Tj_3+Sj_4,&F_{28}&=r_S G_{28},\\
 F_{29}&=Sj_6-Sj_5-S^2j_7-STj_8\\
       &\quad+SG_{28}-2F_{26}+2Tj_1 .
\end{aligned}
$$

The term $j_8$ has no connecting propagator. Removing it because it lies below the top sector would alter the coefficient. The same holds for replacing $D_6$ by its momentum square without its mass term. After a Gaussian shift a quadratic numerator also has a metric contraction. Evaluation solely at the shifted centre misses that term.

## Two ways to remove the normalization root

We use two differential identities from the coefficient system in the manuscript. They concern the complete source combinations with their signs fixed. At fixed $S$ the background differential of $F_{28}$ vanishes and the remaining term is $-H\,dg_9$, where $\mathcal R\partial_Tg_9=-2r_S$. Hence

$$
 \partial_T F_{28}=-2r_S I_0,\qquad
 F_{28}=A_{28}(S)-2r_S\int_0^T I_0(S,\tau)d\tau.
$$

Here $A_{28}$ is the full axis value in Appendix B, equation (67), of Ajjath, Chaubey and Shao. A boundary value at one point does not replace this function of $S$. As a check, substituting $T=0$ into $G_{28}$ gives $Sj_4(S,0)$ whenever the limit is regular.

For $F_{29}$ take the ray $(\lambda S,\lambda T)$ and write $\mathcal E=S\partial_S+T\partial_T$. The grouped source is $H\,dg_8$ with $\mathcal E g_8=-2ST/\mathcal R$. Along the ray differentiation is $\mathcal E/\lambda$, applied at the scaled point. Consequently

$$
 H(\lambda S,\lambda T)\frac{dg_8}{d\lambda}
   =2\lambda ST I_0(\lambda S,\lambda T).
$$

Write the integrated right-hand side as $\mathcal C_{29}$. The input reduction gives

$$
\begin{aligned}
 F_{29}&=B_{29}+\mathcal C_{29},\\
 F_{26}&=B_{26}+\tfrac14\mathcal C_{29}
       -\tfrac S2\int_0^1 I_0(\lambda S,\lambda T)d\lambda .
\end{aligned}
$$

Here $B_{29}$ collects 28 of the original 35 words and $B_{26}$ is the corresponding six-line background. The remaining seven words in $F_{29}$ combine before the normalization root cancels. A union of all radicals appearing in separate words would obscure this cancellation.

## What the source integrals require

In the five-line parametrization let $a,b,c\ge0$, $a+b+c=1$, $d\ge0$. Write $A=(1+d)^2-Sac-Tbd$, $B=1+d-Sac$. The source is the integral of $1/(AB)$ in $a,c,d$. At fixed $S$ integrating the variable $\tau$ first gives

$$
 \int_0^T\frac{d\tau}{[(1+d)^2-Sac-\tau bd]B}
 =\frac1{bd B}\log\frac{(1+d)^2-Sac}{A}.
$$

As $bd\to0$ this tends to $T/([(1+d)^2-Sac]B)$. A pole invented by splitting the logarithm would have no interpretation on the original chain.

For the radial problem put $U_0=(1+d)^2$, $V_0=1+d$, $p_0=Sac+Tbd$, $q_0=Sac$. The two factors are $U_0-\lambda p_0$ and $V_0-\lambda q_0$. Define

$$
 L_n(U,p)=\int_0^1\frac{\lambda^n d\lambda}{U-p\lambda}.
$$

Partial fractions and division give

$$
\begin{aligned}
 L_0(U,p)&=p^{-1}\log\frac{U}{U-p},\\
 L_n(U,p)&=\frac{U L_{n-1}(U,p)-1/n}{p},\quad n\ge1,\\
 \int_0^1\frac{\lambda^n\,d\lambda}
 {(U_0-\lambda p_0)(V_0-\lambda q_0)}
 &=\frac{p_0L_n(U_0,p_0)-q_0L_n(V_0,q_0)}
 {p_0V_0-q_0U_0}.
\end{aligned}
$$

At $p=0$ the direct value is $1/((n+1)U)$. When the two factors become proportional, evaluate the common limit in the unsplit integral. On a Euclidean ray the product bounds the integrand by $(1+d)^{-3}$, so polynomial radial weights introduce no new endpoint divergence.

These operations establish the first integration and the root cancellations. To infer a **finite** MPL representation one still needs the remaining letter and boundary analysis. The manuscript supplies this as a separate input. Its six-line check includes the discriminants

$$
\begin{gathered}
 S(S-4)(1-c)^2,\quad T(1-c)[T(1-c)-4],\\
 4Sc(1-c),\quad ST[ST-4(S+T)](1-c)^2 .
\end{gathered}
$$

The first and fourth have external roots alone. The other two rationalize with $c=(4-T)v^2/[(1-v^2)^2+(4-T)v^2]$. One must include collisions of letters, prefactor poles and the dependence of every intermediate base value on subsequent variables. The existence of this substitution in isolation would not prove reducibility. We take the manuscript's full endpoint and word reductions as hypotheses here, with length bounds $3,4,4,4,4$ in the stated order. The underlying word exports have not been independently reconstructed for this edition.

## The observable that inherits the expression

Let $\mathcal M$ denote finite ordinary MPL expressions with algebraic arguments and prefactors. It is closed under finite sums, products, permissible algebraic coefficients and common analytic continuation. In the on-shell single-mass scheme of the light-by-light calculation, the remaining master inputs are given in GPL form. Insert the five reductions in the actual amplitude using

$$
 (H/\mathcal R,F_{25}/r_{ST},F_{26},F_{28}/r_S,F_{29})
 =(-I_0,j_3,F_{26},G_{28},F_{29}).
$$

For example, the five-line contribution in the reduced $--++$ amplitude is a sum over $(i,j,k)=(s,t,u),(s,u,t)$ of

$$
 \frac{8x_i[2x_i+(x_i-4)x_j^2]}{x_j(x_ix_j+4x_k)}
 \frac{H_{\rm end}(x_i,x_j)}{\sqrt{x_i[x_i(x_j-1)^2-4x_j^2]}} .
$$

Here $x_i$ denotes the corresponding invariant divided by $M$. Replace the ratio by $-I_0$ using the same sheet in numerator and denominator. At $(x_s,x_t,x_u)=(1,-1/4,-3/4)$ the rational factors are $232/13$ and $40/21$ respectively. They are both nonzero. This identifies an actual readout, while the final function class still depends on the complete sum.

Subject to the reduction inputs above, all three independent finite helicity amplitudes $++++,-+++,--++$ lie in $\mathcal M$. Crossing requires continuation of each germ to the same physical process. No common real region with three strictly negative invariants and zero sum is assumed.

For labelled two-body phase space $d\Phi_2=d\Omega/(32\pi^2)$, flux $2s$, identical photons over the whole sphere and the initial spin average, one obtains

$$
 \frac{d\sigma}{d\Omega}
 =\frac1{128\pi^2s}\frac14\sum_\lambda
 (|\mathcal M_{1,\lambda}|^2+
 2\operatorname{Re}[\mathcal M_{1,\lambda}^*\mathcal M_{2,\lambda}]).
$$

At this order the extra photon channel vanishes by charge conjugation and the extra gluon channel by a single-generator trace. Conjugation on an open physical interval uses the opposite causal lip. Product closure therefore applies to this exclusive differential observable. Integration over the scattering angle is an additional operation and can enlarge the class.

## What transfers to a heavy-quark loop

Strip common loop factors in the same scheme and use $\operatorname{tr}(T^aT^b)=T_R\delta^{ab}$, $T_R=1/2$. For the connected single-quark-loop contributions write

$$
\begin{aligned}
 \mathcal M_{gg,\lambda}^{(2)}
 &=e^2 Q_q^2g_s^4 T_R\delta^{ab}(C_F F_\lambda+C_A A_\lambda),\\
 \mathcal M_{\gamma\gamma,\lambda}^{(2),{\rm QCD}}
 &=e^4 Q_q^4 g_s^2 N_c C_F L_\lambda .
\end{aligned}
$$

An internal gluon with both insertions adjacent in colour gives $\sum_c T^cT^c=C_F1$. For separated insertions expand $\sum_c[T^c,[T^c,T^b]]=C_AT^b$. The two exterior terms give $2C_F T^b$, leaving $\sum_c T^c T^b T^c=(C_F-C_A/2)T^b$. Thus each ordering has the same $C_F$ coefficient. Replacing the two external gluons by photons preserves its kinematics, Dirac numerator and symmetry factor. Non-Abelian vertices belong to the other colour component. Summing the matched diagrams gives $F_\lambda=L_\lambda$ in this normalization.

The mass counterterm contains the one-loop mass derivative. The infrared double pole requires the one-loop amplitude through $\epsilon^2$ and a simple mass pole requires its derivative through $\epsilon^1$. With the matching convention of Becchetti et al., equations (83)–(87), separate all remaining one-loop MPL terms into $B_\lambda$. Then

$$
 \mathcal H_\lambda^{(2)}=C_F L_\lambda^{\rm fin}
                         +C_A A_\lambda^{\rm fin}+B_\lambda .
$$

For $N_c\ge2$ the class modulo $\mathcal M$ is precisely $C_A[A_\lambda^{\rm fin}]$. This follows by subtracting the two known classes and dividing by $C_A=N_c$. The argument also works after an allowed linear polarization sum. The full non-Abelian component remains a separate question.

## A seven-line convergence test before integration

Consider now a distinct input, strictly $D=6$ at total propagator power nine. Let $x=a+b+r$, $y=c+d+e$, $x+y=1$ and let $h\ge0$ be the connecting parameter. The other six variables are nonnegative. For $S,T<0$ write

$$
 A=xy-S(ary+xcd),\qquad B=1-S(a+c)(r+d)-Tbe.
$$

Let $Q=Q_0+hQ_1+q_{hh}h^2$ be homogeneous quadratic in the seven parameters. Cross terms occur once. The projective integral in this section is

$$
 \mathcal P(Q)=2\int_{\Delta_5}d\mu_5\int_0^\infty
      \frac{Q\,dh}{(A+hB)^3}.
$$

**Proposition.** Absolute convergence is equivalent to $q_{hh}=0$.

For necessity take a compact interior region of positive measure. The integrand there is $2q_{hh}/(B^3 h)+O(h^{-2})$ uniformly, so its absolute integral diverges if $q_{hh}\ne0$. Conversely $A\ge xy$ and $B\ge1$. Integrating the two surviving terms in $h$ gives

$$
 \int_{\Delta_5}\left(\frac{Q_0}{BA^2}+\frac{Q_1}{AB^2}\right)d\mu_5 .
$$

For absolute estimates replace the coefficients by absolute values. Dividing each triple of parameters by its sum factors the measure as $x^2y^2dx\,d\mu_2d\mu_2$. It cancels the worst possible corner singularities, proving sufficiency.

There are $7\cdot8/2=28$ quadratic monomials and one linear exclusion. These 27 allowable coefficients need not be independent master integrals. For instance at the boundary $S=T=0$, $Q=xy$ gives $\int_0^1x(1-x)dx/4=1/24$, using the two simplex areas. In contrast $Q=h^2$ already diverges on the interior patch. The stronger MPL claim in the manuscript's Theorem 4 uses a separate finite-fibre reduction and two endpoint integrals. Convergence alone is insufficient for it.

## References and dependencies

- [Ajjath, Chaubey and Shao](https://arxiv.org/abs/2312.16966v2), §§3–4 and Appendix B, for helicity weights and axis values.
- [Bonciani et al.](https://arxiv.org/abs/1609.06685v1), §3.2 and Appendix A, for the family and its canonical sectors. [Panzer](https://arxiv.org/abs/1403.3385), §§2.4–2.5, for recursive hyperlogarithmic integration.
- [Bern, De Freitas and Dixon](https://arxiv.org/abs/hep-ph/0109078), §4, for the colour correspondence. [Becchetti et al.](https://arxiv.org/abs/2502.00118v1), §6, for the massive matching convention.
- Yu Zhehao, *Physical periods of Feynman graphs*, §§6.1–6.6 and 7. The five-line derivation appears separately in *A five-line integral on its causal sheet*. The reductions for the other four coefficients are reported inputs to the transfer argument.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · A five-line integral on its causal sheet](/en/notes/five-lines/)

[Next · Why eight diphoton helicities give five directions, then two](/en/notes/diphoton-rank/)
