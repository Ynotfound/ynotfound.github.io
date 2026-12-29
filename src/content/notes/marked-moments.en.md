---
translationKey: marked-moments
lang: en
englishOnly: true
title: "First moments on minimal convergent graphs"
description: "A logarithmic contact term changes the rank of a product space. The nine-loop calculation corrects an earlier count."
category: "FEYNMAN PERIODS"
tags: ["Product ranks", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/marked-moments.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 4 pages in the PDF

**Abstract.** The first moments of a minimally convergent two-point graph admit a description by an incidence matrix and a logarithmic boundary value. We derive the boundary value, exhibit an integer relation among nine actual numerators and explain why a single local dependence creates three additional relations on a nine-loop graph. The latter replaces the original count in the working notes. Explicit relations follow from the integral identities. Assertions that these exhaust the kernels require the independent-coordinate model specified below.

## One mark and a common measure

Let $n\ge3$ parallel paths carry $q_1+\cdots+q_n=P$ in Euclidean signature. Path $i$ has a single edge and every other path two unit-power edges. All edges on path $j$ have squared mass $a_j>0$. The one-edge path is called the mark. Set $w=P^2>0$ and use the complete uncut coefficient at order zero in $D=4-2e$ with measure $e^{\gamma_E e}(\mu^2)^e d^Dq/\pi^{D/2}$ per loop. Use common units for all squared masses.

A scalar graph of this topology needs strictly more than $2(n-1)$ powers by overall power counting. Two single edges already make a logarithmic one-loop subgraph. Thus at the minimum $2n-1$ there must be exactly one mark. Every subset of $k$ paths forming loops has at least $2k-1$ powers. The decay margin $2(2k-1)-4(k-1)=2$ permits one additional power of internal momentum. With positive masses we can compute these moments directly at four dimensions.

For mark $i$ denote the scalar reading by $X_i$ and the insertion of $P\cdot q_j$ by $Y_{ij}$. Normalize the inverse Schwinger parameters to $\sum u_j=1$. Completing the square gives mean momentum $u_jP$ and a common scale integral with denominator $w+\sum a_l/u_l$. In simplex coordinates this yields

$$
 d\eta=\frac{du_1\cdots du_{n-1}}
 {(w+\sum_l a_l/u_l)\prod_l u_l},\qquad
 X_i=\int u_i\,d\eta,\qquad Y_{ij}=w\int u_i u_j\,d\eta .
$$

Consequently $Y_{ij}=Y_{ji}$ after physical integration and $Y_{ii}=wX_i-\sum_{j\ne i}Y_{ij}$. In a product of several blocks, the first index still specifies the actual slot from which a numerator must be selected.

## The pair-to-triple incidence map

For $i\ne j$ set $Z_{ij}=Y_{ij}+a_i X_j+a_j X_i$. In Fourier coordinates $\rho=|x|^2$ let $f_i$ and $g_i$ be the transforms of $(q^2+a_i)^{-2}$ and $(q^2+a_i)^{-1}$ with measure $d^4q/\pi^2$. Thus $f_i=2K_0(\sqrt{a_i\rho})$ and for $\theta=\rho\partial_\rho$,

$$
 \theta f_i=-\rho g_i/4,\quad
 \theta g_i=-g_i-a_i f_i,\quad \Delta f_i=a_i f_i-g_i.
$$

Write $G_S=\prod_{i\in S}g_i\prod_{l\notin S}f_l$. The kernel of $X_i$ is $G_{\{i\}}$. Applying one momentum derivative and the outer momentum gives the distribution for $Y_{ij}$ as the negative divergence of $g_i\nabla f_j\prod_{l\ne i,j}f_l$. Its vector field is locally integrable, bounded near zero by a constant times $|x|^{-3}(1+|\log|x||)^{n-2}$. Differentiating off the origin cancels the two mass terms and gives

$$
 Z_{ij}\big|_{x\ne0}=-\frac{\rho}{4}\sum_{k\ne i,j} G_{\{i,j,k\}}.
$$

Each pair thus contributes to every triple containing it. If $\lambda_{ij}$ has zero sum on the three edges of every labelled triangle, the weighted sum of $Z$ has no bulk contribution. With equal masses one can first average over permutations of equal labels, since the weighted sum on each orbit then distributes evenly. For $n\ge5$ the labelled constraint alone forces zero. For fixed $i,j$ subtract the two triangle equations on $i,k,l$ and $j,k,l$. The differences $\lambda_{ik}-\lambda_{jk}$ sum pairwise to zero for at least three other vertices, hence vanish. All weights are then equal and the triangle equation kills the common value.

## The missing flux

Put $\ell_i=\log a_i$. The total weight inside any subset with at least three vertices is zero by summing the triangle equations inside it. Expanding each product in a formal $L$ consequently gives

$$
 \sum_{i<j}\lambda_{ij}\prod_{l\ne i,j}(L-\ell_l)
 =\sum_{i<j}\lambda_{ij}\prod_{l\ne i,j}(-\ell_l).
$$

Indeed fixing which logarithms occur in a positive power term leaves at least three available indices for the pair. This also explains invariance under a common change of mass units.

On a small sphere of radius $r$, $g_i\sim4/r^2$, $\nabla f_j=-xg_j/2$, and $f_l=\log(4/r^2)-2\gamma_E-\ell_l+O(r^2|\log r|)$. The inward boundary for the punctured region, or equivalently the negative divergence at the origin, leaves the positive coefficient $8\cdot2\pi^2/(16\pi^2)=1$ with the inverse Fourier measure. The variation of a test function contributes only $O(r(1+|\log r|)^{n-2})$. There is no derivative of a delta function. In the full integral we therefore have

$$
 \sum_{i<j}\lambda_{ij}Z_{ij}
 =\sum_{i<j}\lambda_{ij}\prod_{l\ne i,j}(-\ell_l).
$$

For three paths $Z_{12}-Z_{13}=\log(a_2/a_3)$. With four, $Z_{12}+Z_{34}-Z_{13}-Z_{24}=(\ell_1-\ell_4)(\ell_2-\ell_3)$. Keeping only the incidence matrix would replace both right sides by zero.

## Nine actual numerators

Take two blocks with squared masses $(1,2,c)$ marked at 1 and 2. Order the products of $(X_1,Y_{12},Y_{13})$ with $(X_2,Y_{21},Y_{23})$ with the right index fastest. Set

$$
 D_1=(2-2c)X_1+Y_{12}-2Y_{13},\qquad D_2=(1+c)X_2+Y_{23}.
$$

Their sum is $Z_{12}-2Z_{13}+Z_{23}$ by direct expansion. The three-path flux gives $\log(4/c)$. Since $Y_{12}=Y_{21}$ physically, the valid two-slot relation is

$$
 D_1Y_{21}+Y_{12}D_2=\log(4/c)Y_{12}.
$$

At $c=4$ the left side has coefficients $(0,-6,0,5,1,1,0,-2,0)$. Fix these integers and change $c$ to 5. The difference of coefficients contributes $2X_1-X_2$ inside the parenthesis multiplying $Y_{12}$, giving $Y_{12}(\log(4/5)+2X_1-X_2)$. Retuning the numerator to 5 would be a different experiment.

To interpret rank, use the source hypothesis that over the ordinary logarithmic field one may substitute independent coordinates $x_{a_i}$ for $X_i$ and $\sum_{k\ne i,j}v_{\{a_i,a_j,a_k\}}+\prod_{l\ne i,j}(-\ell_l)$ for $Z_{ij}$. Triple variables are indexed by mass multisets and shared across identical physical blocks. Express $Y$ by subtraction, expand the products and delete the constant row for the ordinary rank. Use the generic Jacobian for transcendence degree and independent block continuations for the full rank. The source gives $(9,8,4)$ at 4 and $(9,9,4)$ at 5. For $m$ repetitions per mark the two physical dimensions are $(m+1)^3$ and $\binom{m+2}{2}^2$. At $m=200$ the values are $8,120,601$ and $412,130,601$. These are dimensions inferred from the product formula, without constructing an 800-loop table.

## Why a correction was necessary

Use three four-path blocks with squared masses $(1,2,4,d)$ marked at 1, 2 and 3. Each carries its scalar and three off-diagonal moments. Define

$$
\begin{aligned}
 D_1&=(2d-10)X_1+Y_{12}-3Y_{13}+2Y_{14},\\
 D_2&=(9-3d)X_2+2Y_{23}-3Y_{24},\\
 D_3&=(d+1)X_3+Y_{34}.
\end{aligned}
$$

Opposite edges with weights $1,-3,2$ give $D_1+D_2+D_3=\log 2\,\log(16/d)$ by the four-path flux. One relation persists for all $d$, the triangle difference $Y_{12}Y_{23}Y_{31}-Y_{13}Y_{21}Y_{32}$. For each centre $i$ among the three marks take the other two as $j,k$ and form

$$
 K_i=D_iY_{ji}Y_{ki}+Y_{ij}D_jY_{ki}+Y_{ik}Y_{ji}D_k .
$$

Each product uses one factor from each slot. Its reading is $\log 2\,\log(16/d)Y_{ij}Y_{ik}$. At 16 the three vectors vanish physically. They are linearly independent together with the triangle difference because each has its own scalar monomial $X_iY_{ji}Y_{ki}$ with coefficient $22,-39,17$ respectively. This explains why counting a single local loss as one global loss failed. The corrected triples in the source are $(64,60,8)$ and $(64,63,8)$ at 16 and 17. Nonvanishing of $\log(16/17)$ requires no logarithmic independence conjecture. Exhaustiveness of these kernels still depends on the stated physical-coordinate and continuation inputs. The original failed count and its correction are retained separately in the evidence record.
