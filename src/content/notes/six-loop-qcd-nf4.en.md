---
translationKey: six-loop-qcd-nf4
lang: en
englishOnly: true
title: "The six-loop QCD beta function at fourth order in the flavour count"
description: "An analytic candidate for the four colour structures multiplying the fourth power of the flavour count. The open-line correction and adjoint-square remainder need independent checks."
category: "QCD"
tags: ["Beta function", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/six-loop-qcd-nf4.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 4 pages in the PDF

**Abstract.** This working edition reconciles an earlier mixed-colour calculation with the 28 December analytic candidate for $[n_f^4]\beta_5$ in massless QCD. We keep the pole sign, graph weights, dimensions and four colour projections explicit. The quartic invariant uses a direct two-projection calculation. The unresolved transfer of the open-line correction and the lack of an independent comparison for the adjoint-square remainder prevent treating the assembled expression as verified. No result for $n_f^3$ enters the calculation.

## Which residue fixes the answer

For $n_f$ massless fundamental Dirac flavours set $a_s=\alpha_s/(4\pi)$, $D=4-2\epsilon$, and absorb the fixed modified minimal subtraction factor into the scale. Use

$$
 a_{s,0}=\mu^{2\epsilon}a_s Z_a,\qquad
 \frac{da_s}{d\log\mu^2}=-\epsilon a_s-\sum_{j\ge0}\beta_j a_s^{j+2}.
$$

The sign convention for the bare inverse propagator is $1+\Pi_B$. For a background field $\widehat A$, the Ward relation is $Z_a Z_{\widehat A}=1$. At fixed bare coupling, differentiation and extraction of the finite term give $-\sum\beta_j a_s^{j+2}=a_s^2\partial_{a_s}[\epsilon^{-1}]Z_a$. Products of pure pole parts carry at least two inverse powers, so the simple residue of a product of renormalization factors is the sum of their individual residues. Therefore

$$
 \beta_5=-6[a_s^6\epsilon^{-1}]\log Z_a
 =6[a_s^6\epsilon^{-1}] Z_{\widehat A}.
$$

If instead the input is the prepared polarization, its pole is cancelled by the field counterterm and the multiplier is $-6$. This distinction is vital when combining ledgers from the background-field and ordinary Landau-gauge calculations. In the latter the field projection recorded in the candidate is $6[a_s^6\epsilon^{-1}](Z_A+2Z_c)$ with $Z_c$ the ghost field factor.

## What is prepared before taking a pole

Let $K$ retain all negative powers. For a graph with coupling powers stripped, define $\Delta(\Gamma)=-KR'\Gamma$. The incomplete operation is

$$
 R'\Gamma=\Gamma+\sum_{S\ne\varnothing}
 \left(\prod_{\gamma\in S}\Delta(\gamma)\right)\Gamma/S ,
$$

where $S$ runs over mutually disjoint proper divergent subgraphs. The recursive counterterms account for nesting. If the counterterm has a pole of order $p$, the coefficient at $p-1$ in its cograph may reach the simple pole. Thus a table of cograph residues alone does not determine the answer.

The earlier mixed-colour manual labels directed fermion lines, quantum gluons and background legs before projecting colour. For the four double-fermion skeletons its orbit weights are $1,1,2,1$. Every surviving fermion bubble on a gluon line contributes the Dyson sign. Gauge-parameter conversion uses $\xi_0=\xi Z_Q$ and Taylor coefficients $\partial_\xi^d\Pi_L/d!$. This conversion acts on the full Laurent expansion before projection. The earlier manual described an incomplete stage. Its missing coefficients cannot be filled by assigning zeros. The numerical entries below use the later candidate calculation.

## Why four-loop boundary data appear

In Euclidean measure $d^Dk/\pi^{D/2}$ integration of a massless two-point bubble with powers $\alpha,\beta$ gives $(p^2)^{D/2-\alpha-\beta}$ times

$$
 \frac{\Gamma(\alpha+\beta-D/2)\Gamma(D/2-\alpha)\Gamma(D/2-\beta)}
 {\Gamma(\alpha)\Gamma(\beta)\Gamma(D-\alpha-\beta)}.
$$

After stripping the transverse tensor, each bubble supplies an extra propagator power $\epsilon$. Two on the same bridge give $2\epsilon$. Thus removing two bubbles from a six-loop double-fermion graph leaves a four-loop integral with shifted indices. A five-loop cograph with one such bubble also reduces to four loops and carries an external counterterm. In the manual the rational prefactor for a signed coefficient $c$ is

$$
 \frac{c}{\epsilon^2(3-2\epsilon)}
 \left(\frac{2(2-2\epsilon)}{3-2\epsilon}\right)^{L-4}
 \begin{cases}4/3& L=5,\\1&L=6.\end{cases}
$$

Restore the power $L-4$ of $\Gamma(1+\epsilon)\Gamma(1-\epsilon)^2/\Gamma(2-2\epsilon)$ together with the scheme factors. This shortcut uses the actual graph structure. It supplies no general reduction of every six-loop counterterm to four-loop master integrals.

## The quadratic colour channels

Normalize $\operatorname{tr}_F(T^aT^b)=T_F\delta^{ab}$ and use $C_A,C_F$ for the two quadratic Casimirs. Define $D_{FF}=d_F^{abcd}d_F^{abcd}/N_A$ with the unit-weight symmetrized trace and adjoint dimension $N_A$. The candidate is organized as

$$
 b_4=[n_f^4]\beta_5=T_F^4(C_A^2c_{AA}+C_AC_Fc_{AF}+C_F^2c_{FF})
 +T_F^2D_{FF}c_d .
$$

In the bubble variable $(4/3)T_F n_f a_s$ the prepared quadratic residues have common conversion $c_i=-6(4/3)^6 P_i=-8192P_i/243$. With $\zeta_m=\zeta(m)$ the stored values are

$$
\begin{aligned}
 P_{AA}&=\frac{3413}{1536}-\frac{3427}{7680}\zeta_3
 +\frac{2991}{640}\zeta_4-\frac{813}{640}\zeta_5
 -\frac{27}{40}\zeta_3^2-\frac{45}{16}\zeta_6,\\
 P_{AF}&=\frac{90509}{15360}+\frac{39}{160}\zeta_3
 +\frac{2997}{320}\zeta_4-\frac{153}{20}\zeta_5,\\
 P_{FF}&=\frac{7649}{2560}+\frac{557}{160}\zeta_3
 -\frac{1071}{80}\zeta_4+\frac{99}{20}\zeta_5 .
\end{aligned}
$$

The adjoint square uses transverse graphs, vertex subtractions and a correction restoring $1/\ell^2$ on an internal line of the two-triangle topology. The package reassembles contributions with combined weight $-17/20$ and re-expands the gamma prefactor. The second prefactor check uses the same angular integrals. Vanishing longitudinal sums do not determine whether this correction has been assigned exactly once in every forest.

The mixed channel draws on 26 marked reduced graphs, 13 counterterm entries and a $20\zeta_5$ three-loop boundary. The small audit package adds ten signed aggregate entries after conversion. All 20 tested longitudinal coefficients were reported zero. One historical input digest differs from the later file. Agreement on the replayed mathematical fields leaves that discrepancy open. The fundamental-square calculation uses two-chord graphs, nested polarization and counterterms. Its checks include lower-loop projections and higher-pole equations. Crossed integrals and parts of the vector reduction are inherited inputs.

## Direct extraction of the quartic invariant

Two fermion boxes are linked by three gluons, with one external leg on each box. There are three choices for placing both bubbles on the same bridge and three for distinct bridges. In the symmetric current sum the zero-momentum term on each box vanishes by the Ward identity. At second order one derivative therefore lands on each box.

Fix one bridge momentum to unit length and denote the angular integral with added powers $u\epsilon,v\epsilon$ by $G(u,v)$. Write $F=s+t\epsilon+r\epsilon^2+\cdots$ for the one-loop bubble multiplied by $\epsilon$, with $s=4/3$, $t=20/9$, $r=112/27-2\zeta_2/3$. Here $s$ is a residue. After factoring $\epsilon^{-3}$ the three forest levels give

$$
 \tfrac12 F^2(G(2,0)+G(1,1))-\tfrac{12}5sFG(1,0)+\tfrac32s^2G(0,0).
$$

Through order two the coefficient at order $j$ is symmetric of degree at most $j$ in the two shifts. Changing the fixed bridge transfers the radial scaling power. Using the recorded transfer identity with $W_0=G(-4,0)$ and $W_1=G(-5,1)$, and brackets denoting Laurent coefficients, the simple pole gives

$$
 c_d=-6\left(\frac{s^2}{10}[2W_0-W_1]_2
 -\frac{2st}{5}[W_0]_1+
 (t^2-\tfrac{2sr}{5})[W_0]_0\right).
$$

The two FORCER logs at depths six and seven use the same numerator. Include all three loop measure conversions, the angular factor and $1/[D(D-1)]$. The first difference occurs at $[W_1-W_0]_2=1600/9-640\zeta_3$. The resulting candidate is

$$
\begin{aligned}
 c_d={}&-307712/405+(239104/135)\zeta_3-(20992/15)\zeta_4\\
 &-(75776/45)\zeta_5+(4096/15)\zeta_3^2+(10240/9)\zeta_6 .
\end{aligned}
$$

The Abelian comparison follows this extraction. Earlier reconstruction from an Abelian total would be circular as an independent check.

## Projection and review decision

For SU(3) insert $(C_A,C_F,T_F,D_{FF})=(3,4/3,1/2,5/96)$. The four weights are $9/16,1/4,1/9,5/384$. For example the squared-zeta term is $(9/16)(1024/45)+(5/384)(4096/15)=736/45$. Applying the same projection to all six formal coordinates gives

$$
\begin{aligned}
 b_4={}&-1234373/10935+(179653/10935)\zeta_3-(164792/1215)\zeta_4\\
 &+(58436/1215)\zeta_5+(736/45)\zeta_3^2+(1840/27)\zeta_6 .
\end{aligned}
$$

The even-zeta comparisons and the unit-charge test of $-(c_{FF}+c_d)$ constrain only certain combinations. They leave the adjoint-square rational, odd-zeta and squared-zeta terms exposed to the open-line uncertainty. The package does not regenerate all diagrams or prove basis completeness. Keep the designation *analytic candidate* until the original graph assignments, the mismatched historical input and an independent adjoint-square comparison have been reviewed.

The source cites the general-gauge-group five-loop result in arXiv 1701.01404, the leading large-flavour comparison in hep-ph/9602214 and the Abelian comparison in arXiv 2611.15366, equation (5). A preliminary conference announcement is not a coefficient table. No priority or submission claim is made. AI tools were used in the original work and this editorial reconstruction. This working draft reports a collaborative calculation. The allocation of contributions and the independent checks remain under review.
