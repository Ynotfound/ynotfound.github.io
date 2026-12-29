---
translationKey: direct-sums
lang: en
englishOnly: true
title: Direct sums through projections
description: Recover a component from a sum, spot a redundant decomposition and measure the amplification caused by nearly parallel subspaces.
category: MATHEMATICS
tags: [Linear algebra, Projections, Conditioning]
date: 2026-12-29
order: 7
draft: false
---

**Abstract.** Can we recover a signal from a mixture if we know the two subspaces containing its parts? A direct sum gives a unique answer. Its projection tells us how much that answer can move when the data change. We build the projection from two bases, derive its norm from an angle and exhibit an exact rational example in which a tiny change of input reverses the recovered signal.

[Read the PDF](/papers/direct-sums.pdf) · [Run the exact checks](/checks/direct_sums.py) · Version 1.0 · 29 December 2026

## A one-coordinate measurement

A sensor reports $x=(1,y)$. Suppose the signal lies along $u=(1,0)$ and the interference along $w=(1,\delta)$, with $\delta>0$. To recover the signal, solve $x=a u+b w$. The second coordinate determines $b$ first, giving

$$
b=\frac{y}{\delta},\qquad a=1-\frac{y}{\delta}.
$$

At $\delta=1/1000$, the measurement $(1,0)$ gives $a=1$. Changing the measurement to $(1,1/500)$ gives $a=-1$. Both decompositions are exact. The change is present before any rounding takes place.

There are two questions here. Does every measurement admit a unique split? If so, how far apart can the signal components of two nearby measurements be? We will answer the first using only addition and scalar multiplication. The second needs a notion of length.

> Throughout, $V$ is a finite-dimensional real vector space. We introduce an inner product only when discussing angles and errors. A projection means a linear map $P$ satisfying $P^2=P$.

## The map that adds components

Let $U,W$ be subspaces of $V$. The space $U\times W$ keeps track of both labels. Adding the two entries discards those labels. Consider

$$
S:U\times W\longrightarrow V,\quad
(u,w)\longmapsto u+w.
$$

Its image is $U+W$. Its kernel consists exactly of the pairs $(z,-z)$ with $z\in U\cap W$, because a zero sum forces the entries to be negatives of one another. Rank–nullity therefore gives

$$
\dim(U+W)=\dim U+\dim W-\dim(U\cap W).
$$

**Criterion.** Every $x\in V$ splits uniquely as $u+w$ precisely when $U+W=V$ and $U\cap W=\{0\}$. These are surjectivity and injectivity of $S$. We then write $V=U\oplus W$.

A quick check on the two conditions is useful. Two different coordinate axes in three dimensions have zero intersection and miss the third axis. Two distinct planes through the origin in three dimensions span the space and share a line. In the second case we may add a vector on that line to one component and subtract it from the other.

## What a projector remembers

Given $V=U\oplus W$, define $P(u+w)=u$. Uniqueness makes this a function. Adding decompositions and multiplying by scalars proves linearity. Since $P$ fixes every $u\in U$, applying it twice changes nothing. Its range is $U$ and its kernel is $W$.

Conversely, take any linear $P$ with $P^2=P$. For every $x$,

$$
x=Px+(I-P)x,\qquad P(I-P)x=0.
$$

The first summand belongs to the range and the second to the kernel. A vector $v$ in both would satisfy $Pv=v$ and $Pv=0$. Hence the sum is direct.

**Uniqueness with a specified kernel.** Two projections with the same range and kernel agree on each summand and therefore everywhere. Specifying only the range leaves the choice of complement open. In the sensor example every positive $\delta$ gives the same signal line, yet a different interference line.

The complementary map $Q=I-P$ satisfies $Q^2=Q$ and $PQ=QP=0$. These identities provide independent checks when a program returns both components.

## Constructing the matrix

Choose bases of $U$ and $W$. Place their columns in matrices $A$ and $B$ in ambient coordinates and concatenate them to get $C=[A\ B]$. When the column counts sum to $\dim V$, invertibility of $C$ is precisely the direct-sum criterion. The coordinate selector $D$ keeps the first $\dim U$ entries and zeros the rest. Thus

$$
P=CDC^{-1},\qquad D=\operatorname{diag}(I_{\dim U},0).
$$

Indeed, $C^{-1}x$ gives the two labelled coordinate lists. Applying $D$ erases the second and $C$ reconstructs the first component. A change of bases within the two subspaces multiplies $C$ on the right by a block diagonal matrix commuting with $D$. The resulting projection is unchanged.

For the sensor this becomes

$$
C=\begin{pmatrix}1&1\\0&\delta\end{pmatrix},
\quad P=\begin{pmatrix}1&-1/\delta\\0&0\end{pmatrix}.
$$

In floating-point work one can solve the system $Cc=x$ and reconstruct from the first block instead of forming the inverse. The large coefficient in the displayed $P$ explains why even an accurate solve can return a very different signal for slightly different data.

## The angle controls the error

Equip $V$ with a Euclidean norm and assume $U\ne\{0\}$. Define

$$
s=\min_{u\in U,\ \|u\|=1}\operatorname{dist}(u,W).
$$

The minimum exists by compactness. It is positive because $W$ is closed and the intersection is trivial. For two lines, $s$ is the sine of their smaller angle.

**Proposition.** For the projection onto $U$ along $W$, the induced operator norm is $\|P\|=1/s$.

For $x=u+w$ with $u\ne0$, the definition of distance and scaling give

$$
\|x\|\ge\operatorname{dist}(u,W)\ge s\|u\|.
$$

This bounds the ratio $\|Px\|/\|x\|$ by $1/s$. To attain the bound, choose a minimizing unit $u_*$ and its closest point $w_*$ in $W$. Such a point exists by orthogonal projection onto $W$. Then $x=u_*-w_*$ has length $s$ while $Px=u_*$ has length one.

In particular any perturbation $e$ changes the recovered vector by at most $\|e\|/s$, and the preceding construction gives a direction where equality holds.

## A sharp test with rational data

In the sensor plane a unit normal to $W$ is $(\delta,-1)/\sqrt{1+\delta^2}$. Its scalar product with $(1,0)$ gives the distance $s$. Hence

$$
\|P\|^2=1+\delta^{-2}.
$$

For $e=(r,t)$ the following identity proves the same bound directly and also identifies equality,

$$
\begin{aligned}
& (1+\delta^{-2})(r^2+t^2)-(r-t/\delta)^2\\
&\qquad=(r/\delta+t)^2.
\end{aligned}
$$

Set $e=(\delta,-1)$. The square vanishes. This supplies an exact norm witness at every rational $\delta>0$, even when the norm itself is irrational. For $\delta=1/1000$ the squared amplification is $1\,000\,001$.

What if we use the orthogonal projection onto the horizontal axis instead? Its norm is one, but it sends the pure interference vector $(1,\delta)$ to $(1,0)$. That operation answers a different measurement question. A useful test suite must check which vectors are supposed to disappear.

## Three components need a joint test

Pairwise zero intersections can miss a dependence. In the plane take the lines generated by $e_1$, $e_2$ and $e_1+e_2$. Each pair intersects only at zero. The vector $e_1+e_2$ can come entirely from the third line or from the first two together.

For subspaces $U_1,\ldots,U_k$ spanning $V$, a direct sum is equivalent to the existence of linear maps $P_i$ with

$$
\operatorname{im}P_i=U_i,\quad \sum_iP_i=I,
\qquad P_iP_j=\delta_{ij}P_i.
$$

Here $\delta_{ij}$ is one when the indices agree and zero otherwise. Unique decomposition gives these maps by selecting each component. Conversely, the sum identity gives existence. If $u_j=P_jv_j$ and $\sum_j u_j=0$, applying $P_i$ gives $u_i=0$ for every $i$. Subtracting two decompositions proves uniqueness.

This argument also gives a practical diagnostic. Look for a nonzero tuple of labelled inputs adding to zero. In the three-line example $(e_1,e_2,-e_1-e_2)$ is such a witness, although none of its components can cancel another on its own.

## Reproducing the checks

Download [direct_sums.py](/checks/direct_sums.py) and run with Python 3.9 or later, standard library only, assertions enabled.

~~~text
python direct_sums.py
4 slopes, 324 vectors, 4 sharp witnesses
signal reversal and three-line ambiguity verified
~~~

The script solves the two-column system by determinants and compares its reconstructed component with the explicit projection. It checks idempotence, both complementary products, annihilation of the interference line, the squared norm bound and its saturation. Every calculation uses rational arithmetic.

The finite grid catches implementation errors. The norm statement for all vectors follows from the square identity and the distance argument. The bound concerns absolute errors with fixed subspaces. Errors in estimating the directions themselves would require a separate perturbation analysis.

**Reading**

- S. Axler, [*Linear Algebra Done Right*, fourth edition](https://linear.axler.net/), §§1C and 3B for direct sums, null spaces and ranges, and §6C for orthogonal complements.
- L. N. Trefethen and D. Bau III, *Numerical Linear Algebra*, SIAM, 1997, Lectures 6 and 12 on projectors and conditioning.

**Version 1.0 · 29 December 2026.** Expository note with a finite exact check. [All notes](/en/notes/)
