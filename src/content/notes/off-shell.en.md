---
translationKey: off-shell
lang: en
englishOnly: true
title: "One virtual photon and the full normal cut"
description: "Which two- and three-body slots survive the second variation, and where the elliptic obstruction enters the argument."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/off-shell.pdf
draft: false
---

Version 0.1 · Part 6 of 11 · 6 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=31)

**Abstract.** A complex cut with an elliptic component need not have any positive-energy support. We follow the normal discontinuity of a four-photon kernel with one virtual photon. The argument counts every real tree pairing, isolates the surviving virtual term and explains how a five-row calculation can detect a holomorphic elliptic primitive. We give the reduction from the physical state sum to the obstruction and distinguish its checkable steps from the trace and contour identities taken from the source manuscript.

## The physical question

Let $a,b,c$ be three future-directed real photons, $p=a+b+c$ the momentum of a conserved current, and $M=m^2>0$ the squared mass of a single Dirac species. Use **dimensionful** variables

$$
 S=2a\cdot b,\quad V=2b\cdot c,\quad H=2a\cdot c,\quad w=S+V+H.
$$

Start with $0<S,V,H<4M$ and $w>4M$ away from anomalous points. Project all four currents onto the same unit spacelike normal $n$ to $a,b,c$. Then $n\cdot p=0$. The object is the finite two-loop, single-closed-fermion-loop, one-particle-irreducible QED kernel with on-shell mass subtraction and four-dimensional external states in the HV prescription. Internal momenta and contractions remain in $4-2\epsilon$ dimensions until the indicated finite part.

The claim of Theorem 18 in the source is that both the normal $w$ discontinuity and the finite kernel are generically outside the class of finite ordinary multiple polylogarithms with algebraic arguments and prefactors, denoted $\mathcal M$. This is a statement about analytic germs. The kinematics of four real photons form a special locus. There is no claim that the obstruction survives that restriction.

A simple support check explains the need for a physical argument. A massive future vector $r$ and a nonzero future null vector $a$ have $r\cdot a>0$, seen in the rest frame of $r$. Hence $r$ and $r+a$ cannot both have squared mass $M$. A complex on-shell solution can overlook this obstruction. A nontrivial complex residue therefore need not occur in a physical absorption channel.

## Assemble the state sum before varying it

Write $L$ for the current side and $R$ for the three-photon side. The subscript counts intermediate particles, and the superscript gives loop order. Retaining the original conjugations, the state sum is

$$
\begin{aligned}
 \mathcal U={}&\int d\Phi_2
 (R_2^{(0)*}L_2^{(1)}+R_2^{(1)*}L_2^{(0)})\\
 &+\int d\Phi_3 R_3^{(0)*}L_3^{(0)}.
\end{aligned}
$$

Crossing the charged loop twice leaves a fermion pair. Cutting the photon chord as well supplies the three-body state. A photon alone cannot disconnect the charged loop. Further charged crossings would require a disconnected component in which a proper photon subset produces a massive pair. This is excluded in the initial chamber. Photon bridges linking separate closed loops are outside the stated kernel.

Use the same dimensional prescription to subtract and add back soft terms in the two slots. In the manuscript's convention

$$
 \operatorname{FP}\mathcal U=\mathcal U_{\rm real,sub}
                    +\mathcal H_{\rm virt}+K_{\rm MPL}.
$$

The last term is in $\mathcal M$ by the matched subtraction input. This step fixes constants. For a product $(a_{-1}/\epsilon+a_0)(b_0+\epsilon b_1)$ the finite term contains $a_{-1}b_1$. Setting the individual traces to four dimensions too early loses precisely this sort of contribution.

We will apply a normal $S$ variation $\Delta_S$ to this identity and then a transported local variation $\delta_c$. Neither operation is an independent choice of a new real integration interval. The identity of germs is transported in full.

## Count the real trees

Call the intermediate momenta $R,R',K$, with $R^2=R'^2=M$, $K^2=0$ and $R+R'+K=p$. In this section $R$ denotes momentum rather than an amplitude. The right tree contains the 24 permutations of $(-a,-b,-c,K)$ along the charged line. Each has three denominators

$$
 D_j=\left(R+\sum_{i=1}^j q_{\sigma_i}\right)^2-M,\qquad j=1,2,3.
$$

The left tree emits from either charged end. Apply the Ward identity on the complete tree before using the covariant photon sum and expanding into 48 pairings. The remaining traces are polynomial in the momenta.

A single-photon prefix gives a nonzero charged dot product. A prefix consisting only of $K$ is soft. Complementation reduces three-element prefixes to the same two cases. Among pairs only $\{-a,-b\}$ can open the selected threshold on the $R$ side. The complementary pair $\{-c,K\}$ does so on the $R'$ side. Each choice has $2!\,2!=4$ orders. The sets are disjoint. Including the two left emissions gives 16 active pairings and 32 with zero normal $S$ variation. Reversing the charged flow relabels this list and supplies no additional factor of two.

Put $A=a+b$, $\tau=(R'+K)^2$, $\delta=\tau-M$ and

$$
 h_1=2R\cdot A-S,\quad h_5=2R\cdot a,\quad
 h_3=2R'\cdot c,\quad h_4=2R\cdot K .
$$

For one order and one charged orientation, after the common $1/(h_1h_5)$ the four denominator patterns are

$$
 \frac{N_A}{\delta h_4},\quad \frac{N_B}{\delta^2},\quad
 \frac{N_C}{h_3h_4},\quad \frac{N_D}{h_3\delta}.
$$

The signed numerators include the signs stripped from the propagators. The active support includes a real Compton process. The elementary two-body support exclusion cannot remove it.

## An angular reduction and its boundary

On $h_1=0$ let $Q=p-R=R'+K$. Then $Q\cdot c=\delta/2$. In the rest frame of $Q$, both $K$ and $c$ have energy $\delta/(2\sqrt\tau)$. With $x$ their angular cosine,

$$
 h_3=\delta-\frac{\delta^2}{2\tau}(1-x),\qquad
 \frac12\int_{-1}^1\frac{dx}{h_3}
   =\frac{\tau}{\delta^2}\log(\tau/M).
$$

This follows by taking the ratio of the endpoint values $\delta$ and $\delta M/\tau$. For polynomial moments choose the $c$ axis, average the azimuth, and divide the remaining polynomial by the linear denominator. The quotient gives rational moments, and the remainder multiplies the displayed logarithm. Pattern B has no inner angular denominator. This covers B and D.

The outer parallel components are fixed by $p\cdot R=(w+M-\tau)/2$ and $A\cdot R=S/2$. The Gram determinant of $p,A$ is $-(w-S)^2/4$. The remaining inverse linear azimuthal average supplies the quadratic radical

$$
 Q_s=S(\tau-M-V)^2+4MVH .
$$

The source reduction gives rational weights multiplying $1$ or $\log(\tau/M)$ and optionally $1/\sqrt{Q_s}$. With $v=\tau-M-V$, $d=4MVH/S$, set $\zeta=v+\sqrt{v^2+d}$. Then

$$
 \tau=M+V+\frac12(\zeta-d/\zeta),\qquad
 \frac{d\tau}{\sqrt{Q_s}}=\frac{d\zeta}{\sqrt S\,\zeta}.
$$

Partial fractions integrate the rational forms. Higher poles are reduced by parts and a logarithm times a simple pole gives at most a length-two hyperlogarithm. Apparent endpoint divergences are combined with the same cutoff before taking the finite part.

Patterns A and C involve the second angular denominator. Here we use the contour analysis in Appendix A.9 and A.13 as an explicit dependency. It concludes that their **specified double variation** lies in $\mathcal M$. This is weaker than an MPL formula for the real term itself. The reversed ordering is important. At $M=1,S=8,V=-1,w=9$ its transported folded support is near $[3/2-1/(2\sqrt2),2]$. The node at $4$ and soft pole at $1$ lie outside that interval. A degeneration of a remote part of the covering curve does not determine the local answer.

## The virtual contribution and the path

The first two-body slot contains the on-shell current vertex. The Dirac and Pauli coefficients depend on $w$, and the longitudinal part vanishes against $n$. The six Born orderings have denominators bounded away from zero by the massive dot-product argument on compact sets. The angular integrals are analytic across the original $S$ threshold. This applies coefficient by coefficient, including finite products with poles. The one-loop mass derivative in the counterterm has the same property away from $w=4M$.

In the other slot cut the one-loop open amplitude in the $S$ channel. A disconnected component containing the incoming $c$ and one massive output $v$ would require $v=r+c+K_{\rm other}$ with $r$ a future massive cut input. Squaring violates $v^2=M$. Once the disconnected terms are excluded, a connected one-loop cut has two intermediate lines and trees on both sides. Charge conservation fixes a fermion pair. The two orders of $a,b$ and four radiative exchange insertions make eight sewings. An annihilation bridge giving two closed fermion loops belongs to a different kernel.

The relative signs, the conjugate subtraction and the trace reduction of Appendix A.8 give $-2(W_D+W_F)$ in the selected nonordinary contribution. Using one ordered box alone would miss the second weight. We keep this trace identity as an input.

Work in mass units $M=1$. After forming the normal $S$ variation at $w=20,S=8$, continue $V$ to $-1$ on the common path, then decrease $w$ with a small upper detour at $w_*=10+2\sqrt2$. From the right of $w_c=9$ define $\delta_c$ as upper minus lower continuation around $9$. The signed endpoint factor

$$
 \frac{\sqrt8}{4}\left[(1-1/\sqrt2)(w-8)-\sqrt2\right]
$$

vanishes at $w_*$ and changes sign there. Replacing it by its absolute value after the detour changes the chain. The intermediate negative $V$ is reached by continuation and is not a second physical starting point.

## Extracting a primitive from the actual sum

On the central diagnostic fibre let $w=t^2$, $q=t/2$ and

$$
 F(z)=(z^2-1)(z-3/2)(z-11/6),\qquad y^2=F(z).
$$

The auxiliary $t$ is a local parameter. Let $\mathbf I$ collect the three integrals of $1,z^2-5z/3,z$ against $dz/y$ from $q$ to $3/2$, followed by the two normalized moving-pole integrals. Let $J_q$ be the corresponding unit-tangent regularized endpoint integral. Precise definitions and the derivation of the connection appear in *Six elliptic integrals and one logarithm*. Write

$$
 \mathbf I'=N\mathbf I+\mathbf b,\quad
 J_q'=\frac{q'}{y_q}v\mathbf I+b_q,\quad
 v=(5q/3-q^2,1,0,0,0).
$$

After dividing out the common nonzero normalization, the source trace reduction has the form

$$
 \mathcal A_\Sigma=B+c_5\mathbf I+\sigma J_q,\qquad
 \sigma=u_F/y_q,\quad y_q=y(q).
$$

Here $B$ is the algebraic boundary and $c_5$ a row of algebraic coefficients. Use $\lambda=\sigma'/\sigma$. Differentiation by $\partial_t-\lambda$ removes $J_q$ exactly, including its coefficient derivative. Keep its source term. Put $x=t-3$, $F(q)=xE$, with $E=(t-2)(t+2)(3t-11)/48$. We obtain

$$
\begin{aligned}
 G&=x(\partial_t-\lambda)(\mathcal A_\Sigma-B)
                    -x(c_5\mathbf b+\sigma b_q)=d_0\mathbf I,\\
 d_0&=x(c_5'+c_5N)-x\lambda c_5+(u_F q'/E)v.
\end{aligned}
$$

In particular $E(3)=-5/24$. With $u_F(3)=56/3$ the last term at $3$ has first two entries $-56/5,-224/5$. Only coefficient germs are specialized here. Evaluating a singular period at the collision would be invalid.

Set $d_{j+1}=d_j'+d_jN$. If $G_j=d_j\mathbf I$, then $G_{j+1}=G_j'-d_j\mathbf b$. The manuscript records the following reduction of the five coefficient rows at $t=3$ on a good branch modulo $1009$:

$$
 \begin{pmatrix}
 946&327&0&427&974\\
 800&588&786&864&102\\
 59&665&906&781&323\\
 409&190&849&696&664\\
 525&724&41&659&394
 \end{pmatrix}.
$$

Its determinant is $257$ modulo $1009$. The companion script checks that arithmetic. The inference to characteristic zero requires the recorded unit denominators and the identification with the differentiated physical rows. This edition does not regenerate the Dirac traces. Given those inputs the determinant is not identically zero. Invert the system on a nearby regular open set to extract $I_0=\int_q^{3/2}dz/y$.

## Returning to the physical function

The differential of $I_0$ is a nonzero holomorphic differential on a smooth elliptic curve. An algebraic differential with an ordinary MPL primitive must be exact plus a finite constant combination of logarithmic differentials, as proved in the companion article. A holomorphic combination forces all logarithmic residues to cancel and hence the logarithmic part to vanish. A meromorphic primitive with holomorphic differential on a compact curve is constant. This excludes $I_0$.

An MPL expression for the full discontinuity would stay in $\mathcal M$ under the common variations and under the differential extraction. The remaining real, local and first-vertex terms are ordinary under this diagnostic by the preceding inputs. The nonzero algebraic factor of $\mathcal A_\Sigma$ could be divided out. The resulting MPL expression for $I_0$ is impossible. The same argument excludes an MPL expression for the uncut kernel, since its discontinuity would then be ordinary.

This implication uses persistence of the path and coefficient rank in a neighbourhood of the chosen fibre. The manuscript obtains it away from the pole collisions and endpoint degeneracies. A single numerical value, or a determinant on an unrelated curve, would not suffice.

## Sources and verification boundary

- Yu Zhehao, *Physical periods of Feynman graphs*, §§8.1–8.3, Appendix A.8–A.13, equations (69)–(87). The specific trace reduction, common soft prescription and A/C contour arguments remain source inputs requiring review.
- [Bonciani et al., family A](https://arxiv.org/abs/1609.06685v1) supplies the underlying off-shell family. Its elliptic sectors alone do not imply the physical non-cancellation discussed here.
- The companion checks cover permutation counting, the printed determinant and the fixed-curve identities. They do not determine a minimal basis of the full amplitude or classify individual arithmetic values.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · Which angular weights leave only endpoints?](/en/notes/angular-weights/)

[Next · Six elliptic integrals and one logarithm](/en/notes/five-classes/)
