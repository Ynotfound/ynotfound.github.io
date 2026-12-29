---
translationKey: six-renormalization-channels
lang: en
englishOnly: true
title: "From a completed graph to six renormalization channels"
description: "A pair-moment perturbation changes sign under rerooting. Its propagation to physical channels depends on explicit calibration assumptions."
category: "SCALAR FIELD THEORY"
tags: ["Counterterms", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/six-renormalization-channels.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 3 pages in the PDF

**Abstract.** A marked shift of a single matrix of pair moments produces opposite residues for two choices of root. Summing the marked graphs gives a commutator of polynomial vector fields and a relation between two critical responses. The calculation below follows the completed six-loop example through the colour contraction and distinguishes the scalar calibration from the graph calculation.

## Pair moments and a double edge

Use a simple four-regular completion $B$ on $n\ge5$ vertices such that at least six edges cross any cut leaving two or more vertices on each side. Put $r=n-1$, $b=n-2$, $D=4-2e$ and $p^2=\mu^2=1$. Let $P$ be its period and $H_B$ the first variation in the completed fixed-distance integral $P+eH_B(w)+O(e^2)$. For the unit pair vector $E_{ij}$ let $S_i=\sum_{j\ne i}E_{ij}$. Regard $B$ as its edge vector and set

$$
h_{ij}=H_B(-B+S_i+S_j-bE_{ij}).
$$

The row sums of the argument are $-2$, even for nonedges. Replace $v$ by a double edge with two of its neighbours $x,y$ on one end and the complementary two on the other. Removing a double-edge endpoint gives an inner root $I$. Removing an old vertex $z$ gives an outer root $O_z$. With $q=h_{vx}+h_{vy}-h_{xy}$, the splitting report gives the simple poles of $X=-KR'$ before symmetry and colour factors,

$$
X_{I,-1}=\frac{-q-P}{rb},\qquad
X_{O_z,-1}=\frac{2h_{vz}-q+(3-2r)P}{rb}.
$$

Subtracting eliminates the pairing. At fixed $P$, increasing every $h_{ij}$ by $d_*$ increases $q$ by $d_*$. The derivatives of the inner and outer residues are $-1/(rb)$ and $1/(rb)$ respectively. The double poles depend only on $P$. The two-point opening has simple-pole derivative $1/(nb)$.

For $K_5$ the manuscript gives $P=6\zeta(3)$ and $h=12\zeta(3)+9\zeta(4)$. The two simple poles have the same $-3\zeta(3)/2$ and opposite $3\zeta(4)/4$ contributions. The archived nine completions have 40 pair orbits. The selected linear system uses 18 genuine edge readings and three additional nonedges to cover 22 two-point and 171 four-point graphs. Minimality is relative to those linear relations.

## The colour calculation

Write $\lambda=gI+hC$ with $I$ the average of the three delta pairings and $C$ the tensor supported on four equal indices. Here the coupling $h$ is distinct from the pair matrix. Define

$$
A(\lambda)=\frac{\operatorname{Contr}_B(\lambda)}{N|\operatorname{Aut}B|},
\quad p=\nabla A,\quad
G=\begin{pmatrix}(N+2)/3&1\\1&1\end{pmatrix}.
$$

Take the gradient with the colour metric $G$ for integer $N>1$ before polynomial continuation. Differentiating the vertex product opens one vertex at a time. The resulting tensor has degree $r$. Write $F$ for the one-loop beta vector in the convention $16\pi^2\lambda/4!$, obtained by summing the three double contractions. An outer root replaces a different vertex of the open tensor by $F$, giving $Dp\,F$. An inner root inserts the open tensor into one of the two factors of $F$, giving $DF\,p$.

The double edge is unique, so contraction recovers the marked vertex. Its factor of two, the 24 permutations of the external legs, the RG factor $2r$ and the residue magnitude $1/(rb)$ give $c=24(-1)^{n-1}/b$ including the sign. With dots denoting the marked derivative, the archived response is

$$
\dot\beta_r=c(Dp\,F-DF\,p),\qquad
\dot\gamma_{\phi,n}=-cnA/6.
$$

Only the inner root can meet a quadratic source. The trace, traceless diagonal and off-diagonal components are $-c$ times $((N+2)p_g/3+p_h,2p_g/3+p_h,2p_g/3)$. Together with the two beta components and the field this gives six channels.

## Critical branches and an explicit test

Expand in $\tau=4-D$. Write the fixed point as $\tau a+O(\tau^2)$ where $F(a)=a$. Use $a=(3/(N+8),0)$ or $a=(1/N,(N-4)/(3N))$. At a nondegenerate branch $L=DF(a)-1$ is self-adjoint and $La=a$. Homogeneity gives $\dot\lambda_{*,r}=-cL^{-1}(b-L)p(a)$. Contracting with $a$ and using $\langle a,p(a)\rangle=nA(a)$ gives $-c(n-3)nA(a)$. Combining the shift with the leading quadratic field term yields

$$
\dot\eta_n=8(-1)^n nA(a),\qquad
\langle a,a\rangle\dot\omega_{\parallel,r}=-3(n-3)\dot\eta_n.
$$

The second identity uses first-order perturbation of a simple eigenvalue. At a branch collision one must continue the generic rational expressions before specializing.

For the eight-vertex example the edge set is

~~~text
04 05 06 07 13 15 16 17 23 24 26 27 35 37 45 46
~~~

The formal coordinate $F_{73}=-(\zeta(7,3)+3\zeta(5)^2)/14$ enters all pair orbits with coefficient 141 from an external scalar calibration. The archive reports support on five openings, 45 outer roots and 14 inner roots in a scan of 6,015 graphs. With automorphism order four the coefficient of the field channel is $188\,\operatorname{Contr}_B/N$. At the Ising point the reported $\eta_8$ and longitudinal $\omega_7$ coefficients are $752/2187$ and $-3760/81$. For the cubic branch at $N=3$ they are $3377984/14348907$ and $-1688992/59049$.

The companion arithmetic check enumerates the vertex permutations and checks both pairs with squared norms $1/9$ and $10/81$. It also recounts the 193 archived entries. These are retrospective checks. Applying a common shift to a specific period coordinate requires both uniform coefficients across the pair orbits and exclusion of other sources. Numerical independence of zeta values is unnecessary for the formal comparison.
