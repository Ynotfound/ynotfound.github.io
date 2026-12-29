---
translationKey: five-classes
lang: en
englishOnly: true
title: "Six elliptic integrals and one logarithm"
description: "A fixed-curve reduction with the endpoint restored and a proof of independence over finite algebraic extensions."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/five-classes.pdf
draft: false
---

Version 0.1 · Part 7 of 11 · 6 pages in the PDF

[Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs) · [Collected edition, 63 pages](/papers/physical-periods.pdf#page=37)

**Abstract.** A diagnostic for one virtual photon produces six Abelian integrals. Two moving poles have equal pullbacks of the holomorphic differential, so their contributions cannot be treated as independent. We derive an exact logarithmic relation including its lower-end correction. We then prove that the five remaining classes are independent modulo ordinary multiple polylogarithms over every finite algebraic extension of the coefficient field. The result classifies the auxiliary functions on a fixed smooth fibre. Application to a physical amplitude also requires its signed trace weights and continuation path.

## The six functions and the branch convention

Let $E$ be the smooth compact model of

$$
 y^2=F(z)=(z^2-1)(z-3/2)(z-11/6).
$$

Write $b=3/2$, $a=5/3$, $q=t/2$. Start on the short interval from $q$ to $b$ for $t$ just below $3$, with $y>0$ in its interior. If necessary shrink it to avoid the poles below. Continue every integral on the same chain. Set

$$
 \omega_0=\frac{dz}{y},\quad
 \omega_1=(z^2-az)\frac{dz}{y},\quad
 \omega_\infty=z\frac{dz}{y},\quad
 \psi_p=\frac{y(p)}{z-p}\frac{dz}{y}.
$$

Denote their integrals by $I_0,I_1,I_\infty,J_p$, respectively. For the pole at the lower endpoint fix the unit tangent in $z-q$:

$$
 J_q^{\rm reg}=\lim_{\eta\to0^+}
 \left[\int_{q+\eta}^b\psi_q+\log\eta\right].
$$

The remaining poles $p_\pm$ are the two roots of

$$
\begin{aligned}
 L(z,t)={}&32t(3t-10)(7t-24)z^2\\
 &-16t(3t-10)(7t^2-80)z\\
 &+625t^4-4512t^3+9824t^2-7680t+6400 .
\end{aligned}
$$

Put $B=(t-4)(7t-20)$, $K=96B$, $D=t(3t-10)(2t^2-9t+8)$. The discriminant is $\delta^2=384B^2D$. Choose $L_z(p_\pm,t)=\pm\delta$ and

$$
 y_+=-L_t(p_+,t)/K,\qquad y_-=L_t(p_-,t)/K.
$$

The subscript $t$ denotes partial differentiation before evaluation. At $t=3$ take $p_\pm=(34\pm\sqrt2)/24$ and $\delta=24\sqrt2$. We obtain $y_+=(-49+14\sqrt2)/288$ and $y_-=(49+14\sqrt2)/288$. These opposite signs normalize the differentials. The positive sheet of the integration variable is a separate choice.

## Equal velocities and unequal endpoints

Direct expansion gives $L_t^2-K^2F=L\,T$ with

$$
\begin{aligned}
 T/16={}&-336t^2z+625t^2+336tz^2+560tz\\
        &-2256t-560z^2+2160 .
\end{aligned}
$$

Thus both choices square to the required values. Implicit differentiation of $L(p_\pm,t)=0$ shows

$$
 \frac{p_+'}{y_+}=\frac{p_-'}{y_-}=\frac K\delta=:a_p .
$$

In particular, the two pole maps live on the same cover $\mathbb C(t,\sqrt D)$ and have equal pullbacks of $dz/y$. Their difference has a much smaller derivative than either function separately.

To see what remains use the identity

$$
 \partial_p\psi_p=d_z\left[-\frac{y(z)}{y(p)(z-p)}\right]
 +\frac{\omega_1+(ap-p^2)\omega_0}{y(p)}.
$$

It follows by multiplying through by $y(z)y(p)(z-p)^2$ and using $2yy'=F'$. The exact term vanishes at $b$ but has a lower-end contribution. Including the motion of $q$ gives

$$
 J_p'=\frac{p'}{y(p)}[I_1+(ap-p^2)I_0]
 +\frac{p'F(q)-F(p)q'}{y(p)(q-p)y(q)}.
$$

Call the final fraction $b_p$. The three lower integrals have derivatives $-q'/y_q$ times $1,q^2-aq,q$, respectively, with $y_q=y(q)$. For the regulated endpoint, differentiation at fixed cutoff gives the additional term

$$
 \frac{q'}{\eta}\left(\frac{y(q+\eta)}{y_q}
                -\frac{y_q}{y(q+\eta)}\right)
 \longrightarrow q'\frac{F'(q)}{F(q)}.
$$

Consequently

$$
 (J_q^{\rm reg})'=\frac{q'}{y_q}[I_1+(aq-q^2)I_0]
                  +q'\frac{F'(q)}{F(q)} .
$$

The algebraic sources are part of the identities even if we later pass to a quotient.

## Recovering the logarithm, including its constant

Write $J_\pm=J_{p_\pm}$. The $I_1$ terms cancel in the difference. Since $p_++p_-=(7t^2-80)/(2(7t-24))$, the coefficient of $I_0$ becomes

$$
 a_p(p_+-p_-)(a-p_+-p_-)
 =-\frac{7(t-4)(7t-20)}{2(7t-24)^2}=R'(t),
$$

where $R=-t/2-8/[7(7t-24)]$. Put $H=J_+-J_--R I_0$. Then $H'=b_{p_+}-b_{p_-}+R q'/y_q$. Substitution of the pole values and $L(q,t)=B^2$ gives

$$
 y_q H'=\frac t2-\frac{18}7+\frac{17}{7(7t-20)}-\frac1{t-4}.
$$

For a direct way to reproduce the simplification, write $L=\ell z^2+B_Lz+C_L$. In the sum of $L_t(p_\pm)/(q-p_\pm)$ subtract $L_t(q)$ in each numerator. The difference quotient contributes $-\ell'(p_++p_-)-2(\ell'q+B_L')$, and the remaining sum is $L_t(q)L_z(q)/L(q)$. This keeps all lower-end terms.

Use the coordinates

$$
 X=3-\frac{15}{z-b},\qquad Y=-\frac{90y}{(z-b)^2}.
$$

Substitution gives $Y^2=(X-9)(X-33)(X+42)$. Define the rational function

$$
 g=\left(\frac{Y+3X-99}{Y-3X+99}
          \frac{Y+15X-135}{Y-15X+135}\right)^2.
$$

Differentiating on the curve gives

$$
 d\log g=\frac{4(7z^3-36z^2+60z-33)}
                   {(z-2)(7z-10)}\frac{dz}{y}.
$$

Subtract this from $dH-2\,dI_\infty$ at $z=q$ using $dt=2\,dq$. The remainder is $(12/7)dq/y_q=-(12/7)dI_0$. Integration yields

$$
 \boxed{J_+-J_--2I_\infty+(12/7-R)I_0=\log g(q,y_q)} .
$$

At $q\to b$ the two ordinary moving poles stay away from the shrinking interval. All integrals on the left tend to zero, $R$ is finite and $g\to1$. Choose the logarithm tending to zero there. This fixes the full additive constant, including any possible period shift.

## A criterion for an algebraic differential

We use ordinary MPLs with algebraic prefactors and arguments and complex constants. For clarity we give the argument underlying the obstruction. We use the usual unipotent differential system for a finite set of iterated logarithmic integrals and the fundamental fixed-field property of Picard–Vessiot theory.

**Lemma.** If a germ $f$ in the resulting MPL field on a smooth compact complex curve $X$ has meromorphic differential on $X$, then

$$
 df=dh+\sum_i c_i\,d\log g_i,
 \qquad h,g_i\in\mathbb C(X),\quad g_i\ne0,\quad c_i\in\mathbb C .
$$

Pass to a common finite smooth cover on which the arguments and coefficients are single valued. The finite list of iterated integrals and their lower words sits in a strictly triangular constant-matrix system of logarithmic forms. Select a complex basis of forms from the actual letters and absorb all constant dependencies into the matrices. The residue columns of the selected forms are independent. Indeed the integer matrix of orders has a complex kernel spanned by rational vectors. Clearing denominators in each rational relation would make the corresponding product of functions constant on the compact curve, giving a forbidden relation of forms.

Adjoin one ordinary logarithm for every selected letter. Let $\mathfrak u$ be the Lie algebra generated by the augmented matrices and $U=\exp\mathfrak u$. The logarithm coordinates give a surjection onto the additive group with one coordinate per letter. Since the same number of generators spans the abelianization, this is the entire abelian quotient.

The normalized solution takes values in $U$. Small puncture loops project in the abelian quotient to $2\pi i$ times the residue rows. They span that quotient even if additional topological cycles exist. If $\mathfrak h$ is the Lie algebra of their Zariski closure, then $\mathfrak u=\mathfrak h+[\mathfrak u,\mathfrak u]$. Substituting repeatedly in the lower central series and using nilpotence gives equality. Thus the differential Galois group, bounded above by $U$ and containing monodromy, is $U$.

For every differential automorphism $\sigma$, $\sigma f-f$ is constant since $df$ is fixed. This defines an additive character. A rational group homomorphism is regular and the character factors through the abelianization. Subtracting the corresponding constant combination of logarithms leaves an invariant element, hence a meromorphic function on the cover. Finally trace the differential identity down to $X$ and divide by the degree. Trace commutes with $d$ on algebraic functions and sends $d\log g$ to $d\log\operatorname{Nm} g$. No trace of an Abelian integral is needed. This proves the lemma.

## Independence of the lower three classes

In the cubic model the two points at infinity of the quartic become $P=(3,90)$ and $-P$. Their difference is nontorsion. The tangent formula on $Y^2=X^3-1467X+12474$ gives

$$
 2P=(58,350),\qquad X(4P)=28081/784 .
$$

The curve is nonsingular and integral. The nonintegral coordinate of $4P$ excludes torsion by Nagell–Lutz. In particular the difference $2P$ cannot become principal after multiplication by a nonzero integer.

Suppose a constant linear combination of $I_0,I_1,I_\infty$ is ordinary. Apply the lemma to its differential in $q$. Only $\omega_\infty$ has nonzero residues, opposite at the two infinities. A nonzero coefficient would express a nonzero multiple of their divisor difference as a complex linear combination of principal divisors. After normalizing the right-hand side the relevant integer matrix has a rational solution whenever it has a complex solution. Clearing denominators contradicts nontorsion.

The logarithmic terms left over have zero total residues. The integer-matrix argument of the lemma makes their sum zero. We would therefore have $c_0\omega_0+c_1\omega_1=dh$. At each infinity $h$ has at most a simple pole and it is regular elsewhere. Genus-one Riemann–Roch gives the two-dimensional space spanned by $1,z$. Thus $dh=c\,dz$. This would require $c_0+c_1(z^2-az)=c y$. As $F$ is not a square, all coefficients vanish.

## Passing from constant to algebraic coefficients

Let $\mathbf V=(I_0,I_1,I_\infty,J_+,J_q^{\rm reg})^T$. Over any finite algebraic enlargement of $\mathbb C(t,\sqrt D,y_q)$, its derivative is $N\mathbf V+\mathbf b$ with algebraic source. Only the last two rows of $N$ are nonzero. Their first two entries are $(ap-p^2,1)p'/y(p)$ for $p=p_+,q$.

First consider a horizontal row $r'+rN=0$. The last two coordinates are constants $c_p,c_q$. The coefficient of $I_1$ must satisfy

$$
 dr_1=-c_p\,dp_+/y_+-c_q\,dq/y_q .
$$

Both terms are pullbacks of holomorphic forms. On a compact cover an exact holomorphic differential vanishes. At $t=3$ the pole cover is unramified, whereas $F(q)$ has a simple zero. The involution changing $y_q$ to $-y_q$ fixes the pole cover. The zero relation descends to the smaller field by injectivity of differentials in characteristic zero. Applying the involution there forces $c_q=0$, then $c_p=0$. The other coordinates are constant.

Now let $W$ consist of rows whose product with $\mathbf V$ is an MPL. It is stable under $r\mapsto r'+rN$, since differentiation preserves the class and the source is algebraic. The first three coordinate rows span a trivial submodule $H$, and the quotient is trivial too. A nonzero stable subspace of a trivial module has a constant basis. To see this, differentiate a reduced row-echelon basis. Every pivot position becomes zero, so each derivative, still in the subspace, must vanish.

If $W\cap H$ is nonzero this supplies a nonzero constant relation already excluded. Otherwise projection embeds $W$ in the trivial quotient. A nonzero constant vector in its image has a unique lift in $W$. Its covariant derivative belongs to $W\cap H$, so the lift is horizontal. But all horizontal rows lie in $H$. Again there is a contradiction. Hence $W=0$.

## A usable test

For coefficients $(c_0,c_1,c_\infty,r_+,r_-,s)$ in the original six-function order the reduced row is

$$
 \left(c_0+(12/7-R)r_-,\ c_1,\ c_\infty-2r_-,\
 r_++r_-,\ s\right).
$$

It vanishes exactly when the original combination is ordinary. In that case its value is $-r_-\log g(q,y_q)$. For example taking $r_+=1$, $r_-=-1$ alone kills the sum of the pole coefficients but leaves both $I_0$ and $I_\infty$. Adding $-2I_\infty+(12/7-R)I_0$ completes the cancellation. This is why knowing that two moving poles have equal velocities does not justify deleting both.

## Source and limits

Yu Zhehao, *Physical periods of Feynman graphs*, §8.6 and Appendix A.6, A.7 and A.15, especially equations (51)–(53), (59) and (103)–(109). The proof uses standard Picard–Vessiot theory, Riemann–Roch and Nagell–Lutz. The accompanying algebra checks verify selected identities on the displayed models. The result concerns the fixed diagnostic fibre. It does not replace the path and polarization analysis for variable kinematics.

## Companion calculations and reading order

[Example checks](/checks/physical-periods.py) · [Angular matrix reconstruction](/checks/diphoton-rank.py)

The scripts use Python 3 with SymPy, NumPy and SciPy. They check selected identities and numerical examples. They do not reproduce all physical input reductions.

[Previous · One virtual photon and the full normal cut](/en/notes/off-shell/)

[Next · Rational Taylor coefficients at zero momentum](/en/notes/low-energy/)
