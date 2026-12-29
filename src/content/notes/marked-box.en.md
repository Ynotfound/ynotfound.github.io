---
translationKey: marked-box
lang: en
englishOnly: true
title: "From a marked heavy box to the diphoton amplitude"
description: "How a real integration boundary adds two period directions, what happens at a right angle, and which terms survive a detector bin."
category: FEYNMAN PERIODS
tags: ["Physical periods", "Working draft"]
date: 2026-12-30
publishedAt: 2026-12-30
workingDraft: true
pdf: /papers/marked-box.pdf
draft: false
---

Version 0.1 · 37 pages · [Series contents](/en/research/feynman-periods/#physical-periods-of-feynman-graphs)

[Chapter four of the expanded edition, pages 20–56](/papers/physical-periods-expanded.pdf#page=20) · [All ten chapters](/en/notes/physical-periods-expanded/)

**Abstract.** For a massive quark loop coupled to two incident gluons and two outgoing photons, three notions of rank arise. One counts classes on a normalized cut curve, another counts functions measured by the physical integration chain, and the last counts the combinations to which the external states couple. We follow the same graph through these three tests. Adding a beam propagator introduces a marked differential and divides a real interval. The division contributes two endpoint moments which escape a local test at the elliptic degeneration. In the amplitude the resulting five coordinates can be measured at any fixed interior angle away from the symmetry point, subject to the continuation and finite reduction inputs specified below. We also treat a different operation, integrating over an angular bin with a signed polynomial weight. Exactness there leaves boundary information.

**Reading guide.** The graph calculation starts from six simple propagators. The next steps introduce the beam, carry out the subtraction, reduce the actual integrals and test independence by continuing them around two different energies. Only after this do we impose the helicity weights. Two later arguments concern taking a symmetric limit and integrating over angles. Their order of operations matters. The final section identifies the checks reproducible by elementary algebra and the physical inputs still in need of review.

## 1. Which functions are being counted?

Put the pole mass equal to one in all scalar products. With units restored the energy variable is $s=s_{\rm phys}/m^2$, and the variable for analytic continuation is $q=-s$. Work on the upper physical edge $0<s<4$ before continuing. Write

$$
 P=r+r'=q_3+q_4,\qquad P^2=s,\qquad
 r^2=(r')^2=q_3^2=q_4^2=0,\qquad b=2r\cdot q_3/s.
$$

Here $r$ is the beam momentum. We use $0<b\leq 1/2$, with the other half obtained by relabelling the photons and transforming the numerator as well. The two useful products are

$$
 p=b(1-b),\qquad z=2k\cdot q_3/s,\qquad w=z(1-z).
$$

The first belongs to the external angle and the second to an integrated angle. Write $X_z=X(qz,q(1-z))$ for the heavy scalar box, $X_b$ for its value at $z=b$, and $X(w)$ when only its symmetric argument matters. A convenient normalization of the physical branch is

$$
 X(w)=-\frac1q\int_0^1
 \frac{\log(1-qh+q^2h^2 w)}{1-qhw}\,d\xi,\qquad h=\xi(1-\xi).
$$

For $q<0$ the logarithm and denominator are real, the latter strictly positive. Expansion about $q=0$ gives $X=1/6+O(q)$. This fixes a sign and a scale before taking any cut. At fixed $\xi$ the identity

$$
 1-qh+q^2h^2w=(1-qhz)(1-qh(1-z))
$$

will account for several reductions. The product on the right is quadratic in $z$ but linear in $w$.

We compare analytic germs modulo the ordinary class $\mathcal P$ of finite combinations of ordinary multiple polylogarithms with algebraic arguments and prefactors, allowing fixed constants and their ordinary products. Write $\equiv$ for this comparison. In the graph calculation coefficients can be algebraic functions on a finite cover. The helicity rank below uses the smaller field $\mathbb C(s)$ at fixed $b$. A relation over that field is required to hold as energy varies. A linear combination which vanishes at a chosen energy, or a numerical cancellation in one bin, has a different meaning.

A simple test for exclusion from $\mathcal P$ is to take continuations. After a finite algebraic cover, the translates of a finite list of iterated integrals lie in a space with a filtration by length and trivial successive actions. Each loop changes a word by shorter words with constant coefficients. Thus a surviving nontrivial irreducible compact elliptic system would contradict membership. A proof of membership requires more work. Below we give parameter orders or exact primitives for the discarded terms. In lifting the calculation to the uncut amplitude there is also an external finite-integral dictionary.

## 2. Why the order around the loop matters

Take the two massless denominators $D_1=k^2$ and $D_6=(P-k)^2$. In cyclic order the four heavy denominators $D_2,D_3,D_7,D_8$ are $(\ell-a)^2-1$ for

$$
 a=0,\ k,\ k-q_3,\ q_4 .
$$

Use the causal prescription and loop normalization $d^4k/(i\pi^2)$ at four dimensions. On the positive-energy cut of the two light lines, $k^0=\sqrt{s}/2$ in the rest frame of $P$. The normalized polar measure is $dz$ since $z=(1-\cos\theta)/2$. In this range no positive-energy heavy pair is available. In the alternating ordering both box diagonals change when this angle changes.

To see the consequence without integrating the box, take the four internal heavy momenta on shell. Their Gram matrix has diagonal and neighbouring entries one. The two opposite entries are $1-A/2$ and $1-B/2$, with $A,B$ the two diagonal invariants. Passing to differences and sums within each opposite pair gives two difference eigenvalues $A/2,B/2$ and a sum block with diagonal $2-A/2,2-B/2$ and off-diagonal two. Thus

$$
 16\det\operatorname{Gram}=AB[AB-4(A+B)].
$$

For an adjacent ordering one diagonal is fixed at $s$ and one runs linearly with the angle. The square root then comes from a quadratic in the angle. With $A=qz,B=q(1-z)$ the determinant is proportional to $G(w)=w(4-qw)$. We obtain

$$
 y^2=G(z(1-z)),\qquad
 z_\pm=\tfrac12(1\pm\sqrt{1-16/q}).
$$

Together with $0,1$ these give four distinct branch points for generic energy. A double cover of the line with four simple branch points has genus one. The two moving roots meet at $q=16$. This is a point on the continuation of a light cut. The ordinary heavy threshold in physical energy is $s=4$.

The four-heavy-line stationary point at that collision has simplex coordinates $(1/4,1/4,1/4,1/4)$. It lies in the interior. We will need the coefficient with which the actual chain picks up the corresponding cycle. Genus alone leaves that coefficient undetermined. Even its nonvanishing for the scalar integral would leave open the possibility that a numerator kills it.

### Projecting a numerator

For a parity-even polynomial in scalar products of $k,\ell,q_3,q_4$, the seven loop-dependent products can be replaced by the six denominators and $z$. On the common shell they become

$$
 \begin{gathered}
 k^2=0,\quad \ell^2=1,\quad k\cdot\ell=\ell\cdot q_4=0,\\
 \ell\cdot q_3=k\cdot q_3=sz/2,\qquad
 k\cdot q_4=s(1-z)/2 .
 \end{gathered}
$$

For example $D_3-D_2=k^2-2k\cdot\ell$ fixes one entry and $D_7-D_3=2(\ell-k)\cdot q_3$ fixes another. Substituting back off shell writes the difference from the restricted polynomial as a sum of denominator multiples. With simple powers each multiple cancels a line. The next section explains why these terms are controllable.

Under $k\mapsto P-k,\ \ell\mapsto q_4-\ell$ the six denominators are permuted in pairs and $z\mapsto1-z$ even off shell. The invariant polynomial ring is generated by $w$ because the invariant polynomials in $2z-1$ are polynomials in $(2z-1)^2=1-4w$. The odd polynomial contributes zero on the full symmetric chain. This last step will fail on a cut interval with one moving endpoint.

### A beam in the numerator alone

Before adding a denominator depending on $r$, the transverse rotations fixing $q_3,q_4$ can still be used. For any $v$ write

$$
 v_T=v-\frac2s[(v\cdot q_4)q_3+(v\cdot q_3)q_4].
$$

Expand each beam factor as $(1-b)q_3\cdot v+bq_4\cdot v+r_T\cdot v_T$. Odd transverse degree averages to zero. In $d_T=2-2\epsilon$ transverse dimensions the average of $2j$ transverse factors is

$$
 \frac{(-sp)^j}{d_T(d_T+2)\cdots(d_T+2j-2)}
 \sum_{\rm pairings}\ \prod_{(a,c)}v_{aT}\cdot v_{cT}.
$$

Rotational invariance fixes the pairing tensor up to scale. Tracing a pair gives the factor $d_T+2j-2$ from the direct pairing and the exchanges. Iterating and using $r_T^2=-sp$ proves the normalization. The formula continues from integer dimensions through the tensor integral. It removes the independent beam vector while preserving the dimensional factors needed by poles. For a beam denominator this polynomial averaging step cannot be applied to the full integrand.

## 3. What a cancelled line contributes

There are two orbits to check. Relabelling the photons and changing the loop routing makes the four heavy contractions equivalent in the scalar problem. The two light contractions are interchanged by reflection. We give the positive Wick representatives $I_H,I_L$. For five Minkowski denominators with the above loop convention the scalar values carry an overall minus sign.

### Removing one heavy line

Remove $D_2$, shift to $\ell-k$, and combine $D_3,D_7$. The resulting squared-line bubble supplies $\xi\,d\xi/[1-h(k-Q)^2]$ with $Q=q_4+tq_3$, $Q^2=ts$ and $(P-Q)^2=0$. On the remaining triangle take parameters $(a,(1-a)(1-l),(1-a)l)$. After the common scale and Jacobian cancel, the relevant polynomial is

$$
 l[1+v(1-t)]-v,\qquad v=sha.
$$

Integration from $l=0$ to $1$ gives $[\log(1-tv)-\log(-v)]/[1+(1-t)v]$. To do the second integration set $y=1-tv$. Its endpoints are $1-v,1$ and its denominator is $y+v$. A primitive of $(\log y-\log(-v))/(y+v)$ follows by parts using $\log(1+y/v)$. Combining the endpoint dilogarithms on $-1<v<0$ gives

$$
 I_H(s)=\int_0^1\xi\,d\xi\int_0^1 da\,\Phi(sha),\qquad
 \Phi(v)=-\frac{\tfrac12\operatorname{Li}_2(v^2)+\log(-v)\log(1+v)}{v}.
$$

The germ on this interval fixes the subsequent continuation. For $0<s<4$ the upper edge has $\operatorname{Im} I_H/\pi$ equal to the same double integral with $\Phi(v)$ replaced by $\log(1+v)/v$. The sign follows by taking $\log(-v-i0)=\log v-i\pi$. This tests the full expression against its light cut.

Integrating in $a$ uses letters $0,1,-1$. The final measure after changing $a$ to $v$ is $d\xi/[s(1-\xi)]$. Pulling back the upper endpoint $v=s\xi(1-\xi)$ adds the roots of $1\pm s\xi(1-\xi)$. Over an algebraic extension all are ordinary letters on a line. In particular the finite scalar integral has weight at most four.

### Removing a light line

Here separating the photons requires a heavy pair, so the subthreshold light cut disappears. The full value still needs a calculation. With $u=t(1-t)$ the reduced scalar subintegral in the light contraction is

$$
 K(v)=\int_0^1dt\int_0^\infty
 \frac{u\,dc}{(u+c)[u+c(1-vu)]}
 =-\int_0^1\frac{\log(1-vu)}{vu}\,dt=2T(v).
$$

The equality follows by $c=u r$ and partial fractions in $r$. This defines the triangle $T$ with $T(0)=1/2$. The two remaining unit parameter averages of $K(sxy)$ have product density $-\log(xy)$ in their product variable. Thus

$$
 I_L(s)=\frac2s\int_0^s\log(s/t)T(t)\,dt,\qquad
 \frac{d}{ds}(s I_L)=2\int_0^1 T(sz)\,dz.
$$

The upper-end term in differentiation vanishes. This gives $I_L(0)=1$ and relates the derivative to the heavy contraction's light cut with the argument reversed. Indeed symmetry in $\xi$ replaces its $\xi$ weight by $1/2$. For $v=-(1-\rho)^2/\rho$ the triangle is $-\log^2(\rho)/(2v)$ on the branch through $\rho=1$. The convolution is an ordinary iterated integral in this coordinate.

### The scope of the contraction argument

Gaussian tensor moments introduce shifted momentum polynomials and integer powers of the same quadratic determinants. The heavy contraction uses the order $l,t,a,\xi$ with remaining factors $v,1-v,1+v$ after the first two integrations. The light contraction uses $c,y,x,t$, leaving $x,1-x,t(1-t),s,1-sxt(1-t)$ before the $x$ integral. Endpoint values, leading coefficients and pairwise resultants in these orders supply the final quadratic letters above. Extra logarithms from a finite Laurent expansion increase word lengths. Further cancellations can be represented by multiplying back the appropriate line in a five-line numerator. Scaleless terms vanish in dimensional regularization.

We use here the manuscript's parameter-factor inventory for the tensor contractions. The two scalar calculations display the mechanism. This inventory and local subtraction at the required order are needed to extend the claim to arbitrary polynomial degree. They do not give a reduction for arbitrary extra denominators.

## 4. Reduction before and after integration

On either half of the angle interval, $dw=(1-2z)dz$. Folding the two halves leads to the cubic

$$
 F=(1-4w)G=4w-(16+q)w^2+4qw^3,\qquad Y^2=F.
$$

Write a prime for $d/dw$. For any rational $H$, differentiation on this curve gives

$$
 \mathcal D H=FH'+F'H/2,\qquad
 (\mathcal D H)\,dw/Y=d(HY).
$$

Read the identity on a closed cycle avoiding poles first. For integer $n$ its three terms are

$$
 \mathcal D(w^n)=(4n+2)w^n-(16+q)(n+1)w^{n+1}
                 +q(4n+6)w^{n+2}.
$$

For $q\ne0$ the highest coefficient for $n\ge0$ is nonzero. Cancel the largest power of a polynomial of degree $d\ge2$ by subtracting a multiple of $\mathcal D(w^{d-2})$. The degree decreases, so the process terminates with $A+Bw$. A nonzero polynomial primitive has image of degree at least two, proving uniqueness of this remainder. For negative powers the lowest coefficient $4n+2$ is nonzero. Eliminating from the bottom terminates too.

The two differential classes $dw/Y,w\,dw/Y$ are independent on the smooth cubic. The first is holomorphic. The second has a double pole and no residue at infinity in the coordinate $w^{-1/2}$. An exact combination with nonzero second coefficient would require a meromorphic primitive having a single simple pole on a genus-one curve, hence a degree-one map to a line. This is impossible. A holomorphic exact combination would have a constant primitive. The variation argument below is what makes this cohomological calculation relevant to an actual contour.

### A dimensional lift for polynomials

Let $\mathcal B$ be the four-vector Gram polynomial multiplied by $16/s^3$ in the six denominator coordinates and $z$. On the shell it is $G$. At fixed denominators take the total derivative

$$
 \partial_z[(1-2z)H(w)\mathcal B^{1/2-\epsilon}].
$$

Removing the original Baikov measure $\mathcal B^{-1/2-\epsilon}$ and then restricting to the shell gives

$$
 FH'+[-2G+(1/2-\epsilon)(1-4w)G']H .
$$

For $H=w^n$ the top coefficient becomes $q(4n+6-8\epsilon)$. Differentiation at fixed denominators has introduced no doubled line. The difference from the restricted polynomial is once again a sum of contractions. For a polynomial numerator with ordinary local subtraction this supplies a lift through the regulated integral. If a contraction has a pole its coefficient must be kept through the matching positive order. For example the image of $H=1$ in four dimensions is

$$
 2+(s-16)w-6s w^2 .
$$

This nonzero even numerator is invisible to the compact pair. It can leave a nonzero ordinary answer. Rational primitives at singular endpoints require a different justification.

### Restoring the box and both boundaries

The weight that is integrated in a physical cut multiplies $X_z$, not just $1/y$. Differentiate the radial formula of Section 1. With $d=1-qhw$ and $g=1-qh+q^2h^2w$, the rational identity

$$
 G\partial_w(1/d)+G'/(2d)=\partial_\xi[(2\xi-1)/d]
$$

moves the derivative onto $\log g$ by integration by parts. The boundary term vanishes since $h=0$ at both ends. Combining the two derivatives of the logarithm and cancelling $d$ gives

$$
 S(w)=G\partial_w X+\tfrac12G'X
 =\int_0^1\frac{1-(4+qw)h}{(1-qhz)(1-qh(1-z))}\,d\xi.
$$

There is a second product rule, this time in $z$. Differentiate $(1-2z)H(w)G(w)X(w)$. The derivative of $1-2z$ gives $-2HGX$, the two factors of $1-2z$ from the other derivatives give $1-4w$, and grouping the terms proportional to $X$ yields $\mathcal D H$. Consequently

$$
 \begin{aligned}
 \int_l^r(\mathcal D H)X_z\,dz
 &=[(1-2z)HGX]_l^r\\
 &\quad-\int_l^r(1-4w)H S\,dz .
 \end{aligned}
$$

For a Laurent polynomial $H$ the moving poles in the last $z$ integral are $1/(qh)$ and $1-1/(qh)$. The other poles are fixed endpoints. Partial fractions give rational functions and logarithms in the remaining radial coordinate. Their factors split over an algebraic extension. This proves ordinariness of the inhomogeneous contribution. The boundary at an interior angle is a frozen box.

For $H=c_{-1}/w+O(1)$ the lower boundary value at zero is $4c_{-1}X_0$. It enters with a minus sign. For higher poles use the same lower and upper cutoffs in every term, expand and add before retaining the constant term. The Taylor coefficients of $X$ at $w=0$ involve only rational functions and $\log(1-qh)$ in the radial integral. Thus this operation preserves the ordinary class. It is essential when the projected tensor denominators have introduced poles that cancel only in the full sum.

Finally an odd weight $(1-2z)K(w)$ has zero full integral. On $[0,b]$ it gives $\int_0^p K(w)X(w)\,dw$. For Laurent $K$, the logarithm argument and the box denominator are linear in $w$. At the upper end the argument factors as $(1-qhb)(1-qh(1-b))$. Integrating first in $w$ and factoring in $\xi$ again gives ordinary letters. Odd terms on this shorter chain may be discarded only in the quotient.

## 5. A marked point and a real singularity

Add $D_4=(k-r)^2$ and retain the other six lines. Temporarily write $u=D_4$ and $L=\ell\cdot r$. Here $u$ is a denominator. The angular product remains $p$. On the sevenfold shell $k\cdot r=0$. Substituting the other products into the Gram determinant of $q_3,q_4,r,k,\ell$ and multiplying by $16/s^3$ gives, in four dimensions,

$$
 f=-4wL^2+2sw(z-b)L+s(z-b)^2=0.
$$

Its discriminant in $L$ is $4s(z-b)^2w(4+sw)$. The two roots can therefore be represented by a single coordinate on the curve,

$$
 L=\tfrac14(z-b)(s+\sqrt{s}\,y/w),\qquad y^2=w(4-qw).
$$

The plane model has a double point at $z=b,L=0$. Normalization separates it into $P_\pm=(b,\pm y_b)$ with $y_b^2=p(4-qp)$. Taking the residue in $L$ divides by $\partial_L f$, which on the shell is proportional to $(z-b)y$. The normalized differential

$$
 \eta_b=\frac{y_b\,dz}{(z-b)y}
$$

has residues $+1,-1$ at the two points. The extra propagator changed the marked data while leaving the compact curve unchanged.

On the real positive-energy light cut the third massless line can vanish only at the collinear configuration $k=r$. The simultaneous heavy shell is not a real phase-space integration prescription. Keep only $D_1,D_6$ cut. Azimuthal rotation about the photon axis then gives

$$
 \begin{aligned}
 u&=-s(A-B\cos\phi)/2,\\
 A&=1-(1-2z)(1-2b),\qquad B^2=16wp,\\
 A^2-B^2&=4(z-b)^2.
 \end{aligned}
$$

For $z\ne b$, $A>|B|$. The tangent half-angle substitution in the azimuthal integral gives $\langle 1/(A-B\cos\phi)\rangle=1/\sqrt{A^2-B^2}$ with the positive root. Hence

$$
 \langle1/u\rangle=-1/(s|z-b|).
$$

The sign on each side is fixed by the real chain. Replacing the absolute value by a signed rational pole would erase precisely the extra interval that is needed below.

### The finite term of the scalar cut

Use dimensional regularization with $d=4-2\epsilon$ and normalized two-body factor $\kappa(s,0)=1$. Align the polar axis with $r$ for the constant reference box. For $v=2k\cdot r/s$ the normalized density is proportional to $[v(1-v)]^{-\epsilon}$. Dividing by $-sv$ gives the beta ratio

$$
 -\frac{B(-\epsilon,1-\epsilon)}{s B(1-\epsilon,1-\epsilon)}
 =\frac{1-2\epsilon}{s\epsilon}.
$$

The difference between the box and its value at $k=r$ vanishes at least linearly in angular distance. The solid-angle factor makes the remaining inverse-square singularity integrable. We may evaluate that difference in four dimensions. Define the finite coefficient $C_1$ and the subtracted angular integral $C_b^{+}$ by

$$
 \begin{aligned}
 C_1&=\operatorname{FP}\frac{\operatorname{Disc}_s I_7[1]}{2\pi i}\\
 &=-C_b^{+}/s+
 \operatorname{FP}\frac{\kappa(s,\epsilon)(1-2\epsilon) X_{\epsilon,b}}{s\epsilon},\\
 C_b^{+}&=\int_0^1\frac{X_z-X_b}{|z-b|}\,dz .
 \end{aligned}
$$

Writing $\kappa=1+\epsilon\kappa_1+\cdots$ makes the last finite term $[X_b^{[1]}+(\kappa_1-2)X_b]/s$. Dropping the first dimensional derivative changes the value and, at a coincident threshold, the double variation.

For two fixed diagonals $A_0,D_0$ one can pair adjacent simplex parameters and use fractions $t,v$ within the pairs. The dimensional box up to the common measure factor is

$$
 \Gamma(2+\epsilon)\int_{[0,1]^3}
 \frac{h\,d\xi\,dt\,dv}
 {[1-h(A_0tv+D_0(1-t)(1-v))]^{2+\epsilon}}.
$$

Integrate the linear power in $v$, then in $t$. The radial factors are $h,1-A_0h,1-D_0h,A_0+D_0-A_0D_0h$. The derivative brings one more logarithm. This explains why the frozen term is ordinary at fixed angle, even though the original angular average need not be.

## 6. A five-coordinate algorithm on the physical chain

Take a scalar polynomial numerator $N$ with coefficients regular at four dimensions and the seven simple propagators of Section 5. Define $C_N$ by the same cut and finite-part operation. First perform local ultraviolet subtraction in the heavy loop at fixed $k$. A finite Taylor subtraction against equal-mass vacuum denominators gives polynomials in $k$ and the external data. Their angular integrals use beta moments. The subtracted heavy loop is smooth at $k=r$, so the preceding frozen-box procedure applies also to a tensor. Products of regulator terms and ultraviolet poles have to be retained in the lower sectors.

### The two heavy branches

Fix $k,q_3,q_4$. In four dimensions the orthogonal complement has dimension one. Reflection in that line removes odd transverse powers. Replace the squared transverse length using the Gram projection and reduce modulo the four heavy denominators. The result multiplying the scalar box is the mean $R(z,u)$ of the numerator on the two heavy solutions. In particular for powers of $L$ those solutions have mean and squared displacement

$$
 \mu=\frac{s(z-b)-u}{4},\qquad
 \sigma^2=\frac{4+sw}{16sw}
 [u^2+s A u+s^2(z-b)^2].
$$

These follow by solving the three longitudinal dot products and imposing $\ell^2=1$ on the transverse part. Equivalently evaluate $L^j$ by summing $\binom{j}{2i}\mu^{j-2i}(\sigma^2)^i$. At $u=0$ this agrees with the square-root branches in Section 5. Terms removed by a heavy denominator leave at most a triangle with one nonzero diagonal. On either side of $b$ the weights are rational. Integrating $z$ first against $1/(1-qzxy)$ in triangle parameters leaves factors $1-qcxy$ at an angular pole $c$. After $y$ integration the radial factors have degree at most two. This accounts also for logarithmic derivatives of lower topologies.

### Division in the beam denominator

Compute in this order

$$
 c=R(b,0),\qquad H(z)=\frac{R(z,0)-c}{z-b},\qquad
 T(z)=\left\langle\frac{R(z,u)-R(z,0)}u\right\rangle_\phi .
$$

After division, the last expression only needs the finite moments $\langle\cos^{2j}\phi\rangle=\binom{2j}{j}/4^j$ and zero odd moments. Its possible finite angular poles, and those of $H$, lie at zero and one. Subtracting $c$ times the scalar answer leaves the following integral modulo ordinary terms,

$$
 \begin{aligned}
 C_N-cC_1
 &\equiv\int_0^1 X_z\left[T-\frac{H}{s}\frac{z-b}{|z-b|}\right]dz\\
 &=\int_0^1 X_z(T-H/s)\,dz+\int_0^b X_z(2H/s)\,dz .
 \end{aligned}
$$

Take the reflection-even parts of $T-H/s$ and $2H/s$ separately. Reduce the resulting Laurent polynomials by Section 4 and call the two remainders $A_0+A_1w$ and $B_0+B_1w$. For the moments

$$
 J_j=\int_0^1 w^j X_z\,dz,\qquad U_j=\int_0^b w^j X_z\,dz
$$

the answer is

$$
 C_N\equiv c C_1+A_0J_0+A_1J_1+B_0U_0+B_1U_1 .
$$

This proves a constructive upper bound. It includes the endpoint constants through the ordinary remainder, with the common cutoff convention of Section 4.

### Three checks that distinguish the tests

Take $V=q_3-(1-b)r-b(P-r)$ and $n=2k\cdot V$. It is transverse to the two incident rays in the sense $V\cdot r=V\cdot r'=0$. On the light cut $n=s(z-b)+(1-2b)u$. Therefore $H=s$, $T=1-2b$ and the convergent cut equals $2U_0-2bJ_0$. At $b=1/2$ this vanishes. Photon exchange with the corresponding heavy-loop reflection actually negates the whole integral at that angle.

Next put $n_o=n+2bu$. On the cut it is $s(z-b)+u$. The two bulk contributions cancel before any moment calculation. Its cut is $2U_0$. Multiplication by $w$ gives $2U_1$. Together the inputs

$$
 1,\quad u,\quad wu,\quad n_o,\quad w n_o
$$

give the diagonal coefficient matrix $\operatorname{diag}(1,1,1,2,2)$. In particular a numerator with zero marked residue need not reduce to full moments.

Finally $(1-2z)n_o$ has all five coefficients zero. Its cut is nevertheless $2\int_0^p X(w)\,dw>0$ on the stated physical interval. Positivity follows from the radial formula in Section 1. The ordinary reduction follows from the odd-weight argument. Thus a zero class and a zero integral have been separated using exactly the same propagators.

## 7. Testing the physical contour by continuation

We now justify the converse to Section 6 under the continuation inputs of the source. The strategy uses two different loops. The first is local at the collision of the two moving branch points. The second moves one of those points through the end of a truncated integral. If one keeps only the first loop, the example $n_o$ gives an immediate false negative.

### What enters from the stationary-point calculation

Start on the specified subthreshold germ and continue through the upper $q$ half-plane to the left of $16$. In the normalization of Section 1 the manuscript's local box evaluation gives, modulo a locally holomorphic function near the saddle,

$$
 X_z=\alpha(q)/y(z),\qquad \alpha(q)=4i\pi^2/q^{3/2}.
$$

We use this evaluation, the orientation of the physical vanishing cycle and the compact Legendre monodromy as inputs. The last means that the connected algebraic closure of the compact monodromy is $\mathrm{SL}_2$. In particular the orbit of a nonzero vanishing cycle spans the compact homology and the same remains true after any finite cover. A change of normalization can multiply the variations below by a common nonzero scalar but cannot supply a missing cycle.

First let $0<b<1/2$ with $b\ne1/4$. Put $a=1-2b$, $m=q/16$, $\lambda=1-1/m$, and $\nu=\lambda/a^2$. Let $M$ denote a positive turn at $16$ and $\Delta=M^2-1$. In a small saddle neighbourhood the real weight is $1/(z-b)$. Its even part in $v=2z-1$ equals $2/[a(1-v^2/a^2)]$. Since $w=(1-v^2)/4$, the local radical is the square root of $(1-v^2)m(v^2-\lambda)$. The vanishing contour runs between the roots $v=\pm\sqrt{\lambda}$. Substitution $v=\sqrt{\lambda}\sin\theta$ then yields

$$
 \begin{aligned}
 \Delta C_b^+&=\frac{16\pi^2}{q^{3/2}}\frac{2}{a\sqrt m}
                 \Pi(\nu\mid\lambda),\\
 \Pi(\nu\mid\lambda)&=\int_0^{\pi/2}
 \frac{d\theta}{(1-\nu\sin^2\theta)\sqrt{1-\lambda\sin^2\theta}} .
 \end{aligned}
$$

Removing the angular weight gives the compact answer $16\pi^2 K(1-m)/q^{3/2}$, where $K(t)=\Pi(0\mid t)$. Their ratio tends to $2/a$ at the collision, as required by the value of the weight at the saddle. Normal thresholds transverse to the angular path can be bypassed locally. At the frozen angle the possible conditions are $qb=4$, $q(1-b)=4$ and $qp=4$, none of which occur here. Thus $\Delta C_1=-\Delta C_b^+/s$.

### Why one third-kind period suffices

A differential with two simple poles could become logarithmic on a special divisor. A second concern is that a particular contour might miss its extra variation. Both issues can be tested by moving in energy. Set

$$
 q_*=\frac4p>16,\qquad
 z_*(q)=\frac{1-\sqrt{1-16/q}}2 .
$$

At $q_*$ the compact curve is smooth. The marked points above $b$ exchange under one local turn $R$, because $y_b^2=p(4-qp)$ has a simple zero. With the branch point $(0,0)$ as origin the hyperelliptic involution acts as negation. The residue divisor corresponds to $2P_+$. If it were torsion, $P_+$ would itself be of finite order. Torsion of fixed order in a smooth complex elliptic family is unramified over the small disk, in conflict with the exchange. This proves non-torsion over the energy function field.

For the orbit, join $P_-$ to $P_+$ through $z_*$ when $16<q<q_*$. The path collapses at $q_*$ and $R$ reverses it while fixing compact homology. Its holomorphic integral is, up to orientation, $2\int_b^{z_*}dz/y$. Close to $16$ the singular part is a nonzero multiple of

$$
 \int_d^c\frac{dt}{\sqrt{t^2-d^2}},\qquad
 d^2=\tfrac14-4/q,\qquad c>0\ \text{fixed}.
$$

The primitive $\operatorname{arcosh}(c/d)$ has a logarithm. Hence $M$ adds a nonzero compact cycle $\delta$ to the relative arc. The vanishing cycle is fixed by $M$. Comparing $M$ with $RMR$ produces opposite shifts with the same compact action. Their quotient is a nonzero pure translation. Conjugating by the compact monodromy spans both translation directions because the standard two-dimensional representation is irreducible.

By intersection duality this gives the connected group $\mathbb G_a^2\rtimes\mathrm{SL}_2$ on the punctured closed-cycle system as well. To see that the measured period detects it, a small loop around $P_+$ integrates $\eta_b$ to $2\pi i$. The physical cycle has nonzero compact projection. Differences of its translates reach the small-loop line, while its compact projection generates the compact quotient. No invariant kernel of the period evaluation can kill that line. The length-filtered ordinary system and the compact system alone cannot produce this action. On a common algebraic cover their unipotent and semisimple factors have no common nontrivial algebraic quotient, and the factors of their product commute. The translations above transform nontrivially under the compact factor.

This is the reason to test the orbit after computing the residue. A nonzero integer intersection and the nontrivial evaluation on the small loop are both used.

### Reading the two missing coordinates

A double turn at $16$ fixes $U_0,U_1$ since their integration interval stops before the stationary point. A normal endpoint at the exceptional quarter angle produces half-integer powers, handled in Section 8. In any putative ordinary relation the punctured contribution first forces $c=0$. The compact variation then tests the differential $(A_0+A_1w)dz/y$. The compact orbit and independence proved in Section 4 force $A_0=A_1=0$.

Now use $R$. The end of the integral defining $U_j$ meets the moving root at $q_*$. In a disk of this collision the analytic remainder of the box is single-valued. Changing the sheet of the singular segment gives

$$
 (R-1)U_j=\gamma(q)\int_{z_*}^{b} w^j\,dz/y,\qquad j=0,1,
$$

with the same nonzero algebraic factor $\gamma$ for both weights. It includes $\alpha$ and the difference of the two sheets. Transport this germ back to the first collision. The logarithmic arc computation implies that $R^{-1}M^{2k}R$ adds the periods of one and the same nonzero closed cycle to the two integrals, up to a common nonzero factor. One may take $k$ a multiple of the finite branch orders in a normal closure of the coefficient field. This avoids having to assume the individual weights are single-valued on the original base.

The compact test applied a second time forces $B_0=B_1=0$. This argument still works if a linear combination kills the first term of a local Puiseux expansion. It uses the whole transported cycle. Together with the direct reduction it gives the five-coordinate criterion for the specified light cut. The conclusion about an uncut amplitude will require a separate upper bound.

## 8. Two collisions with different outcomes

### A quarter angle

When $b=1/4$ the frozen normal threshold $qb=4$ occurs at the same energy as the interior saddle. Its angular position remains distinct. For the left germ write

$$
 d=4-q/4,\quad A=q/4,\quad H=q(1-3q/64),\quad K=3q^2/64 .
$$

The normal half-integer part from the first radial logarithm in the source evaluation is

$$
 S_{\rm n}(q)=-\frac{\pi}{\sqrt{HK}}
 \operatorname{artanh}\!\left(\sqrt{\frac K{HA}}\sqrt d\right).
$$

It starts with a square root. In the subtracted angular integral each side of $b$ supplies $S_{\rm n}\log d$ in the multivalued part. One can see the logarithm by setting $r=\sqrt{d+t}$ in $(\sqrt{d+t}-\sqrt d)\,dt/t$. The transformed differential is $2r\,dr/(r+\sqrt d)$ and its lower endpoint involves $\log(2\sqrt d)$. The other side has the analogous continued branch. Two turns restore the square root and add $4\pi i$ to the logarithm. Thus the two sides add $8\pi i S_{\rm n}$ to the saddle answer for $\Delta C_b^+$.

The two-particle normal phase space in $4-2\epsilon$ dimensions has factor $d^{1/2-\epsilon}$ times a regular function. The other denominators are nonzero there and angular averaging keeps even powers of the relative momentum. Its first dimensional derivative contributes $-S_{\rm n}\log d$ to the frozen term. In the finite scalar cut we therefore obtain

$$
 \Delta C_1=-\frac{\Delta_{\rm saddle}+12\pi i S_{\rm n}}s ,
$$

where $\Delta_{\rm saddle}$ denotes the third-kind expression in Section 7. The correction is ordinary. In $U_j$ the denominator $1/|z-b|$ is absent, so the analytic moment weights give half-integer endpoint powers without this extra logarithm. They return after two turns. The independence argument survives the threshold coincidence.

### A right angle

At $b=1/2$ the mark and saddle coincide in the angular variable. The smooth-fibre exchange used earlier is unavailable since $q_*=16$. Set $y_0=\sqrt{16-q}/4$, $a=\sqrt{16-q}$ and $t=y/w$. Using $t^2=4/w-q$ gives directly

$$
 \frac{y_0\,dz}{(z-1/2)y}
   =\frac12 d\log\frac{t-a}{t+a}.
$$

The divisor has become two-torsion. This calculation identifies the degeneration, but the convergence subtraction on the real path still has to be included. Put $U=(2z-1)^2$ and $k=qh/4$. Folding and subtracting at $U=0$ gives

$$
 -\frac1q\int_0^1d\xi\int_0^1\frac{dU}{U}
 \left[
 \frac{\log((1-2k)^2-4k^2U)}{1-k+kU}
 -\frac{\log((1-2k)^2)}{1-k}
 \right].
$$

The two halves together give exactly $dU/U$. Both moving factors are linear in $U$. Their leading coefficients, endpoint values and resultant have factors $k,1-k,1-2k,1-4k$. After substitution each is at most quadratic in $\xi$. With the frozen derivative in Section 5 this gives an ordinary representation of the full finite scalar cut of weight at most three in the indicated normalization. Multiple square roots as functions of energy cause no obstruction to integration on the radial line at fixed energy.

For a polynomial numerator the folded $R(z,0)$ is rational in $U$ with additional endpoint poles at $U=1$. The common-cutoff prescription still applies. The entire subtracted part with $R(z,0)$ is ordinary. Only the even part of $T$ must be reduced. Equivalently $U_j=J_j/2$ and the marked column is ordinary. The rank becomes two, as witnessed by the two beam contractions.

A useful check is the singular model obtained with the logarithmic primitive. Subtracting at the midpoint gives $\alpha[\log(16-q)-\log4]/y_0$. Consequently $\Delta C_b^+=4\pi i\alpha/y_0$ there and the source gives $\Delta C_1=-8\pi i\alpha/(s y_0)$ including the frozen derivative. These nonzero variations are compatible with an ordinary answer. Nonzero monodromy alone is too weak a diagnostic.

## 9. From the seven input integrals to five readings

Let $F_1,\ldots,F_7$ denote the seven entries of the nonplanar input block in the original external-state convention. Strip the shared phases, colour and coupling factors. The routing after photon exchange puts the first seven denominator slots in the order $(D_1,D_4,D_6,D_3,D_2,D_8,D_7)$. On the common six-line shell the irreducible slots are $B_8=u-s(z-b)$ and $B_9=-2L$. Restoring the missing beam denominator in the first two entries gives the seven effective numerators

$$
 u^3,\quad u,\quad 0,\quad (u-s(z-b))^2,\quad
 u-s(z-b),\quad 4L^2,\quad 1 .
$$

Zero denotes a cancelled heavy line in the quotient. The input itself is a nonzero lower topology. In this section set $h_*=2b-1$. Apply Section 6 in the ordered coordinates $(C_1,J_0,J_1,U_0,U_1)$. With the input integrals as columns the result is

$$
 \mathsf P=\begin{pmatrix}
 0&0&0&0&0&0&1\\
 s^2(1-2p)/2&1&0&s(3b-2)&2&sh_*/2&0\\
 s^2(6p-1)&0&0&0&0&-bs&0\\
 0&0&0&-sh_*&-2&-sh_*/2&0\\
 0&0&0&0&0&sh_*&0
 \end{pmatrix}.
$$

### A column-by-column calculation

For column one the beam division leaves $u^2$. Its average is $s^2(A^2+B^2/2)/4$. Reflection averaging $A^2$ gives $1+(1-4w)(1-4p)$, and $B^2/2=8wp$. This yields precisely the two entries displayed. The second and seventh columns are unit vectors and the third has already been removed.

For the fourth column $H=s^2(z-b)$ and $T=-sA/2-2s(z-b)$. The reflection mean of $A$ is one and that of $z-b$ is $1/2-b$. Thus $T-H/s$ gives $s(3b-2)$ and $2H/s$ gives $-sh_*$. The fifth has $H=-s,T=1$, hence $2J_0-2U_0$. This sign tests the placement of the truncated interval.

For the sixth column use $4(\mu^2+\sigma^2)$ before setting $u=0$. At $u=0$ its value is $s(z-b)^2(s/2+1/w)$. The even part of $2H/s$ is $-h_*(s/2+1/w)$. Section 4 with $n=-1$ replaces $1/w$ by $-sw$. This gives the two truncated coefficients. For the bulk term perform division first. It yields

$$
 T=-s(z-b)/2+A/(2w).
$$

Indeed the quadratic coefficient of $u$ in $R$ is $1/2+1/(sw)$ and the average of $u$ is $-sA/2$. Combining with the linear coefficient gives the displayed expression. The even part of $T-H/s$ is $sh_*/2+b/w$, so the full pair is $(sh_*/2,-bs)$.

At the midpoint the direct two-row answer is

$$
 \begin{pmatrix}
 s^2/4&1&0&-s/2&1&0&0\\
 s^2/2&0&0&0&0&-s/2&0
 \end{pmatrix}.
$$

It also follows by adding half the truncated rows to the full ones before specializing and removing the scalar row.

### The intermediate rank drop

The minor with columns $7,2,1,5,6$ in that order is $2s^3h_*(1-6p)$. Away from its zeros, two kernel combinations are

$$
 F_3,\qquad F_4-\tfrac12sh_* F_5+s(1-b)F_2 .
$$

Direct multiplication gives zero and the minor proves completeness. At $p=1/6$ columns $7,2,5,6$ remain independent, and $F_1-s^2(1-2p)F_2/2$ becomes another kernel vector. The rank of these seven specialized inputs is four. Before specialization the quotient

$$
 \frac{F_1-s^2(1-2p)F_2/2}{s^2(6p-1)}
$$

represents the $w$ moment of the contracted graph. A coefficient singular at this angle can therefore recover a direction absent from the seven individually specialized values. To take a limit of the full answer one must combine ordinary pieces as well.

The functional $\chi=h_* A_1+b B_1$ on the moment rows makes the issue quantitative. Only the first input contributes, with value $s^2h_*(6p-1)$. The original three-colour absorptive combination $-\operatorname{Im}(H_2-H_4)/\pi$ in the source convention gives $-24sh_*$. At $b=(1-1/\sqrt3)/2$ a linear combination with regular coefficients of the seven specialized values cannot do this. Off that ray its first coefficient must be $24/[s(1-6p)]$. This is a constraint on the dictionary, not a physical divergence.

## 10. Matching the external states

For the all-positive and double-negative slots the source reduction reports the orders in $d-4$ of the seven bare weights, after cancellation over the rational kinematic field,

$$
 (1,1,0,1,1,1,0),\qquad (0,0,1,0,0,0,0).
$$

The projection and crossing conventions matter for this statement. There is no extra dimensional power outside these seven integral definitions. In particular only the constant weights can multiply a nonordinary finite term when the negative Laurent coefficients are ordinary. Positive orders still contribute to the ordinary finite answer. At the right angle the fifth weight vanishes identically in both slots.

Write $S_j=J_j-2U_j$. The reported constant weights contracted with $\mathsf P$ give $-32s C_1$ for the all-positive block per colour. For the double-negative block they give $k C_1+m S_0+n S_1$, with

$$
 \begin{aligned}
 k&=-8s[(2p^2-p)s^2+(8p-2)s+4],\\
 m&=4sh_*[(1-2p)s-8],\qquad n=-8s^2h_* .
 \end{aligned}
$$

The apparent $1/(1-6p)$ factors have cancelled. Since $n\ne0$ away from the midpoint these two readings are independent there. At the midpoint the marked class and both $S_j$ vanish in the quotient. Other external states can still measure compact classes. To identify the entire row space we now use the polarized sewing kernels.

For the next six sections the local notation is $x=s$, $u=p=b(1-b)$ and $h=1-2b=-h_*$. The beam denominator used above will always be written $D_4$ if needed. The angularly subtracted $C_b$ below means $C_b^+$, hence $C_b\equiv -s C_1$. Also $M_j=J_j/2$ and $W_j=J_j/2-U_j$. This change of coordinates is invertible for the generic chain. It explains the factor of two and the sign of the moving interval in the following matrix.

## 11. The energy field and the observable

Fix a single heavy-flavour charge contribution to $gg\to\gamma\gamma$ at two loops, a positive pole mass $m$, HV external states and a fixed scale ratio $\mu/m$. Strip the common colour tensor, couplings and external phases in the convention of the source. Write

$$
 x=s_{\rm phys}/m^2,\quad t/m^2=-bx,\quad
 u=b(1-b),\quad h=1-2b,\quad q=-x .
$$

Here $u$ is an angular product. The other Mandelstam invariant divided by $m^2$ is $-(1-b)x$. Work at $0<x<4$ and $0<b\le1/2$. Exchange the photon labels to obtain the other half. We classify functions of energy over $K=\mathbb C(x)$ at fixed angle. The background $\mathcal P$ consists of finite ordinary multiple polylogarithms with algebraic arguments and prefactors and fixed complex constants.

Denote the hard amplitudes by $H_i$ and use the normalized light-cut readings $R_i=\pi^2\operatorname{Disc}_s H_i/(2\pi i C_A)$. Bose symmetry gives $H_2=H_3$ and $H_4=H_5$, also for their cuts. The corresponding pairs of external weights are added. To simplify the six surviving readings put

$$
 r_{11}=4-2x+(8x-x^2)u+2x^2u^2,
$$

$$
\begin{aligned}
 R'_1&=-R_1/4,&R'_2&=-R_6-r_{11}R'_1,\\
 R'_3&=-R_4/4,&R'_4&=-(R_2-R_4)/2,\\
 R'_5&=R_7,&R'_6&=R_8 .
\end{aligned}
$$

This change of basis $M$ is invertible over $K$. It depends on energy, a point that matters when one requires the original weights to be constant. Apply the same change to the hard amplitudes. A row $a$ on the transformed readings corresponds to $aM$ on the original six.

## 12. From an angular chain to five columns

Let $z$ be the internal angular variable, $w=z(1-z)$ and $X_z=D_0(-xz,-x(1-z))$ the alternating scalar half-box in the manuscript normalization. Its reflection leaves it invariant. Use the five functions

$$
\begin{aligned}
 C_b&=\int_0^1\frac{X_z-X_b}{|z-b|}\,dz,\\
 M_j&=\int_0^{1/2}w^jX_z\,dz,\qquad
 W_j=\int_b^{1/2}w^jX_z\,dz,\quad j=0,1 .
\end{aligned}
$$

The subtraction at $b$ is part of the definition. The $M$ terms read half of an even full-angle moment, while the $W$ terms record a moving boundary. We order the columns as $C_b,M_0,M_1,W_0,W_1$.

**Physical separation.** Sections 4–8 supply the independence on the actual chain subject to the stated compact and local continuation inputs. The double turn and the conjugated return remain necessary after changing coordinates. A nonzero matrix minor alone would not establish a lower bound on the space of functions.

Write $R'\equiv D(C_b,M_0,M_1,W_0,W_1)^t$ modulo $\mathcal P$. The first four rows from the polarized sewing are

$$
\begin{aligned}
 D_1&=(1,0,0,0,0),\\
 D_2&=(0,0,0,h(8x-x^2+2x^2u),2hx^2),\\
 D_3&=(1+xu/2,-x/(4u),x/(2u),\\
 &\hspace{42mm}h(x/2+x/(4u)),-hx/(2u)),\\
 D_4&=(0,x-4+2/u,xh^2/u,-h(x+2/u),-xh(1-2u)/u).
\end{aligned}
$$

For instance the two full moments in rows three and four give determinant $-x(x+4)(1-2u)/(4u^2)$. This already forces two independent measured directions as long as the full moments themselves are independent.

## 13. Construct the opposite-helicity rows

For row five take $v=b$, for row six take $v=1-b$. The crossed half-box coefficient is $p(z)=2[-x(1-z)-2]$. Subtract the common marked contribution $p(v)C_b$ before folding the two halves. Define

$$
\begin{aligned}
 l(z)&=\frac{p(z)[(1-v)/(1-z)]^2-p(v)}{v-z},\\
 r(z)&=\frac{p(z)[(1-z)/(1-v)]^2-p(v)}{z-v},\\
 t_0(z)&=\frac{p(z)(1-v-z)^3}{(1-v)^2(1-z)^2}.
\end{aligned}
$$

The first two are difference quotients with removable poles at $v$. Set $\bar z=1-z$. The lower segment has weight $A=l(z)+r(\bar z)+t_0(z)$. The central segment has weight

$$
 B=\begin{cases}
 r(z)+r(\bar z)+t_0(z)+t_0(\bar z),&v=b,\\
 l(z)+l(\bar z),&v=1-b.
 \end{cases}
$$

To convert these into full and truncated moments, extend $A$ to the entire half interval and integrate $B-A$ on the truncated part. This operation accounts for the sign of the endpoint terms.

For each weight average its rational expression with the reflection. The odd part has a factor $1-2z$ and reduces to ordinary terms by the parameter integration of Section 4 with $dw=(1-2z)dz$. On the even part cancel the removable poles. Multiplication by $w^2$ gives a polynomial of degree at most three in $w$. This can be checked without factoring over an extension by taking the constant at $z=0$, subtracting it and dividing by $w$ four times.

In the order $w^{-2},w^{-1},1,w$ the two-coordinate images are

$$
 (x/3,x(x-16)/6),\qquad(0,-x),\qquad(1,0),\qquad(0,1).
$$

To verify the negative powers, take $\mathcal F=(1-4w)w(4+xw)$ and the exact differential operator $\mathcal D H=\mathcal F H'+\mathcal F'H/2$. It gives

$$
 \mathcal D(w^{-1})=-2w^{-1}-2xw,\quad
 \mathcal D(w^{-2})=-6w^{-2}-(x-16)w^{-1}+2x .
$$

Use the first to eliminate $w^{-1}$ in the second. The substitution is for the measured classes after the endpoint and inhomogeneous terms of the box equation have been restored as ordinary functions. The manuscript establishes that boundary condition separately. One cannot simply throw away a divergent endpoint of a rational weight.

If $L$ denotes this two-coordinate reduction of the even part, the entire row is $(p(v),L(A),L(B-A))$. This formula determines both remaining rows using only rational arithmetic.

## 14. A minor valid on every non-right interior ray

Delete the second row and expand the resulting determinant along $D_1$. The remaining determinant uses rows three to six in the last four columns. Its coefficient of $x^2$ is

$$
 [x^2]\det D_{\widehat 2}=-\frac{64h}{3u^3}.
$$

One way to reproduce this coefficient is to multiply the four entries of each signed permutation, carrying the constant, linear and quadratic coefficients only. If a running product has coefficients $(a,b,c)$ and the next factor starts with $(p_0,p_1,p_2)$, update them to

$$
 (ap_0,\ ap_1+bp_0,\ ap_2+bp_1+cp_0).
$$

The helicity script constructs both folded rows, checks the polynomial remainder in $w$, then performs this finite determinant calculation symbolically. Since $h\ne0$ and $u>0$ on the stated half interval, the determinant cannot be the zero energy function. Rank five follows without specializing a period value.

The transformed left kernel is a line generated by $\eta_i=(-1)^{i-1}\det D_{\widehat i}$. Appending any column of $D$ as a repeated column and expanding the zero determinant proves $\eta D=0$. At $b=1/4,x=1$ the signed minors normalized by component two are

$$
 \left(-\frac{2367055}{972928},1,-\frac{257}{2764},
 \frac{26651}{7601},-\frac{20925}{60808},-\frac{8675}{60808}\right).
$$

This is a check of the rational matrix. Using this numerical vector unchanged as energy varies would generally lose the cancellation.

## 15. The uncut side of the argument

For the same external convention the source uses seven non-planar inputs. Let $I_1[n]$ denote the uncut seven-line finite term with central numerator $n$, and $I_6[w^j]$ the corresponding contraction of the beam-axis edge, including the contact terms from converting the momentum numerator. The five uncut representatives are

$$
 \mathbf G=\begin{pmatrix}
 8x I_1[1]\\-4 I_6[1]\\-4 I_6[w]\\
 -4q I_1[z-b]\\-4q I_1[(z-b)w]
 \end{pmatrix}.
$$

To see the change from numerator coordinates, a row $(c,A,B,C,D')$ reconstructs, modulo ordinary terms,

$$
 cI_1[1]+(A+C/2)I_6[1]+(B+D'/2)I_6[w]
 -\frac q2 I_1[(z-b)(C+D'w)] .
$$

For example choosing $A=-4,C=8$ and other entries zero removes the full constant moment and gives the fourth representative. Similarly $B=-4,D'=8$ gives the fifth. Thus the two central numerator zeros still allow moving endpoints to be measured.

The independent upper-bound input of §§1002–1004 is the identity

$$
 \mathbf H'=N_c D\mathbf G+\mathbf P,\qquad \mathbf P\in\mathcal P^6 .
$$

It includes seven numerator reductions, the finite contributions of all other labels, and the prescribed counterterms. The source inventory of those other labels is $76+30$ from PL1, $21+8$ from PL2, $9+15$ from NPL1 and five products of one-loop integrals, giving $164$. If a coefficient is $c(\epsilon)$ and the associated integral is $F(\epsilon)$, the finite product is $\sum_j c^{[j]}F^{[-j]}$. Apparent fifth-order poles in intermediate PL1 and PL2 weights must cancel after combination for the reported fourth-order bounds to be sufficient. This is a dependency on the source dictionary, not a consequence of the angular minor.

### How far the dimensional expansion must go

The count of 164 distinct inputs is a union over the eight external slots. The following accounting explains which finite convolution was used. It is included to specify the dependence on the original reduction files. No new reduction of all 171 labels is assumed here.

- For the 76 crossed and direct entries in the first 24 PL1 rows the source uses a construction at every fixed order. For the 30 entries in rows 25–29 it only needs orders zero through four of the normalized functions.
- For PL2 the 21 lower entries use the two dimensionally continued routings. Each of the eight seven-line entries contains an explicit fourth power of the regulator. A pole bound of four on the multiplying coefficients then calls for the pole parts and finite terms of the four underlying integrals and their crossings.
- For NPL1 the nine lower entries include contractions and specified raised powers. The fifteen seven-line entries consist of three crossings of the five numerators $1,Z,V,Z^2,ZV$ in that family's coordinates. Their coefficients have nonnegative valuation. The lower-line corrections to those numerators are still needed.
- The five one-loop products are expanded with their measure factors. The usual ultraviolet, mass and infrared conversions also require the appropriate lower-order amplitude coefficients.

The delicate case concerns the valuation prior to specialization. For $\delta=d-4$ a term $\delta^{-5}a$ times a regular integral could require a fifth coefficient. For the twelve PL1 labels

$
 25,28,41,44,60,63,75,78,87,90,105,108
$

the source reports that all $8\cdot12$ fifth principal parts vanish after combining at fixed tensor and label over the generic rational field. The external projection matrices are regular at four dimensions. In PL2 only labels 124 and 134 reach the same intermediate bound, and their fifth principal parts also cancel. Since $\delta=-2\epsilon$, the valuation bound is unchanged by this reparametrization. Testing at a symmetric numerical angle would give no such generic bound.

One example of why an integral construction is required comes from PL2. The boundary is transported first on a tangential edge and then at fixed energy. For the problematic lower parameter integral one linear integration leaves each dilogarithmic word using at most two of three quadratic radicals. In the reciprocal coordinate the two squares are linear, hence their joint cover is a conic. Rationalizing each such term with its own boundary suffices. A path change on an isolated word with nonzero exterior product of its letters would generally change the answer. The transport applies to the complete block with its specified boundary.

The ninth numerator in one NPL1 convention obeys $D_9^+=2D_1-D_9^-$. The routed $D_1$ term cancels a line and leaves either a scalar contact or a contact with a single scalar-product numerator. These must accompany a change between the two momentum tables. The source includes their poles and finite terms in the ordinary background. This illustrates how a change of label can affect the finite ordinary residual even when the projected elliptic row is unchanged.

### Two implications

Given that identity, $aD=0$ produces the uncut ordinary expression $a\mathbf P$. Conversely any ordinary uncut expression has an ordinary discontinuity. The separation input then requires $aD=0$. Thus the equivalence between a zero row, an ordinary light cut and an ordinary uncut function uses both directions of the argument. At a regular physical angle where separate rational coefficients have spurious poles, combine first and take the regular limit of the common germ.

## 16. The right angle and the meaning of a constant weight

At $b=1/2$ the moving interval has length zero, and the marked term reduces to the ordinary class by the reflection input of §991. The full-moment rows of $D_3,D_4$ become $(-x,2x)$ and $(x+4,0)$. Their determinant $-2x(x+4)$ is nonzero in the energy field. With the right-angle uncut reduction, the rank is two. The curve can remain smooth while the observed interval disappears.

Restoring the original eight slots, the kernel over $\mathbb C(x)$ has dimension three off the right angle and six at it. Off the right angle two generators are the Bose differences. The remaining cofactor direction is ordinary and need not be the zero amplitude.

For energy-independent weights the answer changes. Only original slot six contributes a quadratic coefficient to the marked residue, with coefficient $u(1-2u)\ne0$. A constant cancelling vector must therefore omit that slot. The five remaining representatives differ from the nonzero minor just computed by a constant invertible change. They admit no further constant dependence. Only the two Bose differences survive.

At the right angle put $A=a_2+a_3$, $B=a_4+a_5$, $S=a_7+a_8$ in the original basis. The two source equations are

$$
 12(A+B)+(x-4)S=0,\qquad
 3(x-4)A+6xB+(7x+48)S=0 .
$$

Comparing coefficients first gives $S=0$ and $A+B=0$, then $A=B=0$. Three pair differences and the free slots one and six span a five-dimensional constant kernel. This distinction between five constant directions and six energy-dependent ones is part of the physical statement.

## 17. Why all finite derivatives can miss three directions

Preserve the oriented variable $b=-t/s$ and the external labels as $b$ passes through $1/2$. Differentiating $\min(b,1-b)$ would introduce a kink due solely to relabelling. Set $\xi=b-1/2$. For a rational row $a(x,b)$ regular at $\xi=0$, write $p=aD=(p_1,\ldots,p_5)$ in the coordinates of Section 12.

Here an additional input concerns the uncut integral. The central functions $I_1[1],I_1[z-b],I_1[(z-b)w]$ have ordinary angular Taylor coefficients at every finite order about the midpoint, according to the manuscript's dimensionally regulated angular equations, reflection and boundary mass integrals. The scalar calculation in Section 8 explains the cut value at order zero. It does not establish this stronger uncut assertion. We use the latter with the regular combination of the ordinary background. The contracted integrals $E=I_6[1]$ and $I_6[w]$ lack a beam direction altogether. They are constant with respect to $b$, and independent as energy functions modulo $\mathcal P$.

Apply the product rule to the uncut identity in Section 15. Every coefficient of a central product is a finite sum of ordinary coefficients times rational coefficients. Only the two contracted integrals remain. Thus

$$
 [\xi^n]H[a]\equiv-4N_c\left(
 ([\xi^n]p_2)E+([\xi^n]p_3)I_6[w]\right).
$$

For one coefficient the two numbers in parentheses, viewed as functions of energy, decide the question. For every coefficient to pass this test it is necessary and sufficient that $p_2=p_3=0$ identically. A rational function regular at the expansion point with all coefficients zero is identically zero. For the whole amplitude to be ordinary at generic angle one needs all five entries zero.

### Exhibiting the discrepancy

Let $A$ be the minor in rows three and four and columns two and three. Its determinant was computed in Section 12 and is nonzero at the midpoint over the energy field. The following three rows annihilate columns two and three identically,

$$
 D_1,\qquad D_2,\qquad
 D_5-D_{5,(2,3)}A^{-1}\begin{pmatrix}D_3\\D_4\end{pmatrix}.
$$

Their weights are midpoint-regular. To test independence of these rational rows, specialize $x=1,b=1/3$ after the subtraction. Their determinant in columns one, four and five is $-398/81$. This establishes independence over the function field. The generic rank is five, so the discrepancy has dimension exactly three after localization. No numerical period comparison enters.

In particular the all-positive transformed row has $p_1=1$ and the remaining entries zero. Each finite angular coefficient is ordinary under the stated input, while the marked direction is required at each fixed non-right angle. The analytic germ is determined by its Taylor series. It is the inference from the function class of each coefficient to the class of the summed function that fails.

## 18. Moving the mark at fixed energy

We now reverse which variable is free. Take the physical discontinuity first, fix a generic $0<x<4$, and vary the angle. The full moments are constants in this problem. Denote

$$
 \begin{gathered}
 w=z(1-z),\quad u=b(1-b),\quad P(z)=w(4+xw),\quad Y_z^2=P(z),\\
 Z(z)=Y_z X_z,\quad H(b)=Y_b C_b,\quad
 \omega_j=u^j db/Y_b,\quad j=0,1.
 \end{gathered}
$$

Here $P$ denotes a polynomial, $H$ a normalized scalar cut, and $Y_z>0$ on the physical interior. For a source $f$ let $T_j(f)=\int_{1/2}^b\omega_j f$ and $I_j=T_j(1)$. With this orientation $T_j(Z)=-W_j$. Work over an angular field containing the algebraic functions used and a finite ordinary differential field $B$ containing the needed ordinary words, branches and derivatives. It has complex constants. In particular the box at the fixed moving angle is ordinary over this field.

The differential $\nu_b=Y_b\,dz/[(z-b)Y_z]$ obeys

$$
 Y_b\partial_b\nu_b=x(u-w)\frac{dz}{Y_z}
                  -d_z\frac{Y_z}{z-b}.
$$

To check it, clear the denominator and expand

$$
 P(b)+[P'(b)+P'(z)](z-b)/2-P(z)=x(u-w)(z-b)^2.
$$

This proves closure on the two compact classes on a closed cycle. On the real chain the exact term touches the subtraction point twice.

### The moving inner boundaries

Introduce $\mathcal S_\epsilon=\int_{b+\epsilon}^1-\int_0^{b-\epsilon}$ and put

$$
 C_\epsilon=\mathcal S_\epsilon[X_z/(z-b)]-X_b(\log u-2\log\epsilon).
$$

In this calculation $\epsilon$ is an angular cutoff. Multiply the differential identity by $Z(z)$ and integrate by parts in $Y_b\partial_b(Y_b C_\epsilon)$. Both outer boundary terms vanish since $P(z)X_z\to0$. Combining the two inner boundary contributions with differentiation of the moving limits gives

$$
 \frac{[P(b+\epsilon)-P(b)]X_{b+\epsilon}
       -[P(b-\epsilon)-P(b)]X_{b-\epsilon}}{\epsilon}
 \ \longrightarrow\ 2P'(b)X_b .
$$

Let $L(z)=Y_z Z'(z)=P(z)X'_z+P'(z)X_z/2$. The derivative of the subtracted reference term supplies

$$
 -L(b)(\log u-2\log\epsilon)-P(b)X_b u'/u .
$$

The first summand cancels the frozen part of the $L(z)/(z-b)$ integral from integration by parts. For the compact part symmetry gives $\mathcal S_0[(u-w)X_z]=2[T_1(Z)-uT_0(Z)]$. The subtracted quotients on the two half intervals have locally uniform limits and derivatives on the open physical interval. Hence

$$
 \begin{aligned}
 dH&=2x[\omega_0T_1(Z)-\omega_1T_0(Z)]+r,\\
 r&=\frac{db}{Y_b}\left\{\int_0^1\frac{L(z)-L(b)}{|z-b|}\,dz
       +[2P'(b)-P(b)u'/u]X_b\right\}.
 \end{aligned}
$$

The sign of the second compact term follows from the orientation of $T_j$. The coefficient two in the contact term comes from approaching the moving point on both sides.

From Section 4, $L(z)=(1-2z)S(w)$. The radial denominator in $S$ splits into the two channels with arguments $-xz$ and $-x(1-z)$. Partial fractions leave a sum of single-channel equal-mass bubbles with rational weights. Rationalize the single quadratic threshold in each term separately on either side of $b$, retaining a common cutoff. Thus $r/db$ belongs to $B$. This statement concerns the derivative coefficient. Integrating $r$ again still involves the outer compact differential.

## 19. Which angular continuations commute?

The next calculation is relative to $B$. Its main input is the manuscript's primitive-independence result for the alternating box in §798. In its notation the branches of $Z$ span a four-dimensional ordinary source space $W$ containing $1$ and $Z$ as independent vectors. The primitives of the two compact differentials against that space have the full translation space $\operatorname{Hom}(W,\mathbb C^2)$ over the ordinary base. In particular the four translations of $T_0(Z),T_1(Z),I_0,I_1$ can be prescribed independently. The following deductions are conditional on that input.

### One source branch

From the scalar germ and its derivatives first form

$$
 Q=\frac{dH-r}{2x\omega_0}=T_1(Z)-uT_0(Z).
$$

Differentiating cancels the terms involving $Z$ because $\omega_1=u\omega_0$. Hence $dQ=-T_0(Z)du$, which recovers $T_0(Z)$ and then $T_1(Z)$. Division by $du$ is in the function field, away from a particular stationary endpoint.

Let $g$ translate these primitives by $t_j$ and $I_j$ by $a_j$. The difference of the equations for $gH$ and $H$ integrates to

$$
 gH=H+2x(t_1I_0-t_0I_1)+c_g,\qquad c_g\in\mathbb C.
$$

The field generated over $B$ by these five functions is a triangular Picard–Vessiot extension. Indeed use the homogeneous system for $H,T_0(Z),T_1(Z),1$ with the ordinary coefficients in Section 18. Its normalized fundamental matrix has the two further entries proportional to $I_0,I_1$. Restriction to the four-primitive Picard–Vessiot subfield is surjective, so the independent translations lift. Computing the two compositions in opposite orders gives the central difference, up to the choice of commutator order,

$$
 2x(t'_1a_0-t'_0a_1-t_1a'_0+t_0a'_1).
$$

Pairing successively with each coordinate basis vector forces all four coordinates of an element of the radical to vanish. Therefore all constant translations of $H$ occur. The relative group is the five-dimensional Heisenberg group. Conversely choosing lifts with $t=(0,1)$ and $(1,0)$ recovers both $I_j$ from branch differences up to constants. The field just constructed is the normal closure for this single scalar germ over $B$.

### A polarized reading and its differential order

Let $aD=(d_C,d_0,d_1,e_0,e_1)$. At fixed energy the measured cut is

$$
 F=cH+\alpha T_0(Z)+\beta T_1(Z)+P_0,\qquad
 (c,\alpha,\beta)=(d_C/Y_b,-e_0,-e_1),\quad P_0\in B.
$$

When $c\ne0$, divide by it. Differences of branches span $1$, $2x I_0+\beta/c$ and $-2x I_1+\alpha/c$. Independent shifts of $I_0,I_1$ prove their independence. The centre moves $F/c$ while fixing these three differences. Thus the orbit spans dimension four. When $c=0$, the differences span the constant linear combinations of $\alpha,\beta$. If their complex span has dimension $d>0$, the orbit has dimension $1+d$. A nonzero element of the base field alone has order one. The identically zero function is killed by the order-zero identity operator.

To convert these dimensions to minimum homogeneous orders, form the monic Wronskian operator on a basis of each orbit span. Its coefficients are invariant under the relative group and therefore in the base. Conversely a homogeneous operator over the base must contain every branch in its solution space. This proves equality. For example $R'_1$ has order four. In $R'_4$ the marked coefficient vanishes and the ratio of the two truncated coefficients varies with angle at generic fixed energy, so the order is three. These orders apply to the energy discontinuity continued in angle. They do not classify an arbitrary angular germ of the uncut amplitude.

### If all box branches are taken first

The order in which the ordinary field is adjoined matters. Now first continue the physical spectra over the algebraic angular base and only then adjoin $B$. For each branch $f_\gamma=\gamma Z$ there is a corresponding $H_\gamma$. The two primitives transform to $T_j(f_\gamma)$ plus basepoint constants. Since the $f_\gamma$ span $W$, there are eight independent horizontal translations $n=(n_0,n_1)\in(W^*)^2$ under the same input. Their lifts satisfy

$$
 gH_\gamma-H_\gamma=
 2x[n_1(f_\gamma)I_0-n_0(f_\gamma)I_1]+c_{\gamma,g}.
$$

The commutator of two lifts is evaluated on every $f_\gamma$ by one covector

$$
 2x[n_1m_0(1)-n_0m_1(1)-m_1n_0(1)+m_0n_1(1)] .
$$

To see surjectivity set $n_0=m_1=0$ and take $m_0(1)=1$. The map on $n_1$ up to scale is $n_1\mapsto n_1+n_1(1)m_0$. It acts by one on the kernel of evaluation at one and by two on the complementary line. To find the radical, first vary $m_j$ vanishing on one, which forces $n_0(1)=n_1(1)=0$. Free choice of the two remaining evaluations then gives $n=0$. Zero horizontal shifts act by constants on the $H_\gamma$ and are central. Hence the commutator subgroup has dimension four and the quotient by the centre dimension eight. The dimension of the two-step group is **at least twelve**. Additional central primitives from ordinary residuals have not been excluded.

The energy calculation of Section 7 used a different base. For distinct fixed folded angles each marked exchange can be performed at its own energy $4/[b_i(1-b_i)]$. Conjugation of the common vanishing cycle gives separate compact translations for each mark. This yields the compact group acting on one two-vector per marked arc and its dual action on the punctured cycles. There is no additional central translation in that homological construction. The centre just calculated arose from a further integral against the box source on the actual angular chain.

## 20. What must be eliminated

We turn to a bin integral. The angular differential equation alone does not decide whether a detector weight can be integrated through the outer box. In this part $P$ is the detector weight and $F$ a polynomial under a radical. The coordinate $w$ refers to the detector until the inner angle is explicitly restored. We use $q=-s$ again.

Let $b$ denote the angular coordinate, $w=b(1-b)$ and $q$ the dimensionless energy parameter of the angular reduction. Work over $\mathbb C(q)$, with a polynomial weight $P(w)$. We impose the requirement on the differentials themselves, before fixing an experimental bin. A cancellation at one chosen endpoint pair is a weaker condition.

The angular input in §§1432–1434 of the source is as follows. The beam-axis pole requires $P=wS(w)$. After stripping this factor, the two angular rows have numerators proportional to $b^2S$ and $b^2(1-b)S$. For the alternating box the radical is

$$
 Y^2=F(b)=w(4-qw).
$$

The other two orderings have conic radicals $\sqrt{k(u)}$, $k(u)=u(u-c)$, with $c=4/(q+4)$ and $u=b$ or $1-b$. The same weight must work on every arc. This section takes these angular inputs as given. It solves the resulting exactness problem without using numerical values of the inner periods.

Reflecting $b\mapsto1-b$ preserves $w$ and the quartic. Together the four polynomials

$$
 b^2,\quad b^2(1-b),\quad(1-b)^2,\quad b(1-b)^2
$$

span the cubics. For example the second plus the fourth is $w$, and $b=w+b^2$ then gives the linear monomial. The reflected square recovers the constant and $b^2-b^2(1-b)$ recovers the cubic. Thus the quartic test is exactness of $b^j S(w)\,db/Y$ for $0\le j<4$. The conics impose the corresponding four tests in their own coordinates.

## 21. A simultaneous primitive criterion

Let $F$ be any square-free nonconstant polynomial in characteristic zero and $Y^2=F$. For a polynomial $S_0(b)$ and an integer $r\ge1$, the forms $b^j S_0\,db/Y$ for $0\le j<r$ have algebraic primitives exactly when

$$
 S_0=Y\,\partial_b^r(Y^{2r-1}T)
$$

for a polynomial $T(b)$. If a primitive is initially defined over a finite extension, its trace divided by the extension degree descends it to the curve. Taking its odd part under $Y\mapsto-Y$ leaves the desired derivative unchanged.

**Necessity.** Take these odd primitives $I_j$ and define

$$
 G=\frac1{(r-1)!}\sum_{j=0}^{r-1}(-1)^j
       \binom{r-1}j b^{r-1-j}I_j .
$$

For $r>1$ the sum of the terms from differentiating the $I_j$ contains $(b-b)^{r-1}$. The remaining terms give the same formula with $r$ lowered by one. Iterating to $I_0$ proves $G^{(r)}=S_0/Y$. For $r=1$ this is immediate.

The original forms are regular on the affine smooth curve. A primitive with a finite pole would have a pole in its derivative. Consequently the odd affine-regular function $G$ equals $YH(b)$ for polynomial $H$. At a simple branch point $b_*$ take a local parameter $z=\sqrt{b-b_*}$. If the first nonzero term of $G$ has order $2l+1$, then $\partial_b^r G$ has order $2l+1-2r$. No factor of the derivative vanishes because the original exponent in $b-b_*$ is half-integral. Since $S_0/Y$ has order at least $-1$, one has $l\ge r-1$. At every branch point this forces $F^{r-1}$ to divide $H$. This gives the asserted form of $G$.

**Sufficiency.** For any $R$ of degree below $r$ the primitive is explicit:

$$
 \int R G^{(r)}\,db
   =\sum_{i=0}^{r-1}(-1)^i R^{(i)}G^{(r-1-i)} .
$$

Differentiation telescopes, with the last term zero because $R^{(r)}=0$. Each displayed derivative of $G$ vanishes at a moving simple branch point. At a fixed boundary its actual value must be retained. The odd solution $G$ is unique since two solutions differ by a polynomial of degree less than $r$, invariant under the involution.

## 22. Generate the quartic image without radicals

With $r=4$ reflection symmetry and uniqueness imply that $T$ is symmetric. Indeed $G(1-b)$ solves the same fourth-derivative equation upon choosing the lift fixing $Y$. The invariant polynomials are exactly polynomials in $w$. A basis of the image is therefore

$$
 S_j(w)=Y\partial_b^4(Y^7 w^j),\qquad j\ge0 .
$$

The following polynomial recursion implements the differential operator:

$$
 T_{0j}=w^j,\qquad
 T_{i+1,j}=F T_{ij}'+(7/2-i)F'T_{ij},\quad S_j=T_{4j}.
$$

For the induction note that after $i$ derivatives the expression is $F^{7/2-i}T_{ij}$. The last multiplication by $Y$ removes $F^{-1/2}$. Since $Y$ has degree two at infinity for generic $q$, the leading degree of $S_j$ in $b$ is $14+2j-4+2=12+2j$. The leading derivative coefficient is nonzero. Thus $\deg_w S_j=j+6$. This triangularity gives an independent coefficient for each permitted degree.

## 23. Four constraints from a rational curve

On the conic $v^2=b(b-c)$ the differential $b^i S(w)\,db/v$ has poles only at infinity. The conic is rational, so a meromorphic differential is exact if and only if its residues vanish. This follows by partial fractions in a rational coordinate. The two infinity residues have opposite signs. Up to that sign the one relevant coefficient follows from

$$
 \frac1{\sqrt{b(b-c)}}=\frac1b\sum_{n\ge0}
          \binom{2n}n(c/4)^n b^{-n}.
$$

Define $\mathcal M_c[b^n]=\binom{2n}n(c/4)^n$ by linearity. The reflected conic introduces the same four constraints because the span of the cubics is stable under reflection. For $S=\sum_j t_jS_j$ the complete condition is

$$
 Mt=0,\qquad M_{ij}=\mathcal M_c[b^i S_j(w)],\quad i=0,1,2,3 .
$$

Vanishing of these moments removes the possible logarithm at infinity. It does not prescribe the value of the primitive at the fixed edge of the bin.

## 24. Minimum degree and an executable construction

At $q=-2$ one has $c=2$. Applying the polynomial recursion and reducing the first five columns modulo $101$ gives

$$
 \begin{pmatrix}
 68&31&40&96&70\\
 48&51&69&31&25\\
 53&90&65&52&84\\
 85&1&11&69&41
 \end{pmatrix}.
$$

The leading four columns have determinant $18$ modulo $101$. All denominators in this computation are units there. A rational determinant identically zero would stay zero at this regular specialization. Hence those columns are independent over $\mathbb C(q)$. For the fifth column set $t_4=1$ and solve

$$
 (t_0,t_1,t_2,t_3)^T=-M_{0:3,0:3}^{-1}M_{0:3,4},
$$

where the endpoints of the index ranges are inclusive. Then $P=w\sum_{j=0}^4t_jS_j$ is the desired minimal solution. Equivalently signed maximal minors clear the common determinant. The highest power is $w^{11}$ and cannot cancel against any preceding column.

More generally a degree bound $D$ on $P$ permits $j\le D-7$. For $D<7$ there is no column. The first four available columns are independent and the full row rank is four. The dimension of the joint solution space is therefore $\max(0,D-10)$. The companion period script reconstructs the matrix from the polynomials, solves the specialized system, and checks the four moments exactly over the rationals.

## 25. Which information survives

For $r=4$ the primitive at a fixed edge $d$ is

$$
 R(d)G'''(d)-R'(d)G''(d)+R''(d)G'(d)-R'''(d)G(d).
$$

It is zero at the moving branch endpoint but generally nonzero at $d$. In the interferometric application it multiplies the inner compact periods. The source reports a two-row check at $q=-2,d=1/3$ after dividing out the common prefactors and the respective square roots. The rows reduce to $(80,89)$ and $(92,35)$ modulo $101$, with determinant $66$. Reversing one orientation changes the corresponding sign. This endpoint calculation is a separate source input. It explains how a weight can remove the open outer primitive while the inner elliptic periods remain measurable.

The theorem is about signed polynomial weights over the rational energy field. It does not establish the same minimum for a nonnegative acceptance, for a single numerical endpoint pair or at singular values of $q$. It also places no limitation on cancellations outside the three stated differential families.

## 26. Integrating the outer box before cutting it

The exactness criterion above was phrased for a radical differential. The actual detector integrand contains a Born box. We show how to restore this box without reintroducing an open outer angular integral.

For this application take one flavour, three colours and the external phases fixed to the scattering plane. Put $t=-sb$ and $u_{\rm M}=-s(1-b)$. With the common flux, couplings and colour stripped, the all-positive one-loop amplitude is

$$
 g_1(s,b)=-8[X(s,t)+X(s,u_{\rm M})+X(t,u_{\rm M})-1/2].
$$

Each cyclic ordering contributes $-2(X-1/6)$ before the final factor of two and each diagonal pair occurs twice. For a normalization check expand the simplex integral of $(1-a x_1x_3-v x_2x_4)^{-2}$. The coefficient of $a^i v^j$ in the integrand is $(i+j+1)!/(i!j!)$ times the corresponding monomial. The simplex moment is $(i!j!)^2/(2i+2j+3)!$. Thus $X(a,0)=1/6+a/60+\cdots$. A derivative inserted on one box would change these coefficients, so the normalization can be tested before continuation.

### Differentiating an arbitrary ordering

Take $a,v$ from the pair appropriate to the ordering, thus from $-q,qb,q(1-b)$, and differentiate in $b$ at fixed $q$. Use $\tau\in[-1/2,1/2]$ and define

$$
 \begin{gathered}
 l=1/4-\tau^2,\qquad A_0=a+v-av/4,\qquad B_0=av,\qquad
 D=A_0+B_0\tau^2,\\
 \lambda=A_0 B_0,\qquad
 2\kappa=B'_0/B_0-A'_0/A_0,\qquad
 I(j)=\int_{-1/2}^{1/2}\frac{d\tau}{1-jl}.
 \end{gathered}
$$

The radial box is $-\int L\,d\tau/D$ with $L=\log(1-al)+\log(1-vl)$. Let $K=\sqrt\lambda/D$. Since $K=\sqrt{B_0/A_0}/[1+(B_0/A_0)\tau^2]$ on compatible local branches,

$$
 \partial_b K=\partial_\tau(\kappa\tau K).
$$

Differentiate $-\int KL\,d\tau$. The endpoint term vanishes because $L=0$ at both ends. After dividing out $\sqrt\lambda$ the remaining rational integrand is

$$
 \frac1D\sum_{j=a,v}\frac{2\kappa j\tau^2+j'l}{1-jl}.
$$

At the pole $1-jl=0$ one has $D=j$. The partial-fraction coefficient is therefore $c_j=2\kappa(1/4-1/j)+j'/j^2$. The potential extra pole $D=0$ cancels. Indeed there $l=1/a+1/v$ and $\tau^2=-A_0/B_0$. Substitution and the identity $-(A_0/B_0)'=a'/a^2+v'/v^2$ make the sum of its numerators after division by $1-jl$ zero. Decay at infinity in $\tau^2$ excludes a polynomial term. We have proved

$$
 (\sqrt\lambda X)'/\sqrt\lambda=\sum_{j=a,v}c_j I(j).
$$

The proof is on a regular open set. Coincident partial-fraction poles must be combined before taking regular limits on the continued germ.

### Passing from a primitive to a finite bin

For a row $R$ for which $P R\,db/\sqrt\lambda$ is exact, write its primitive as $\sqrt\lambda J_R$. The polynomial construction of Section 21, or a rational reduction, solves $\lambda J_R'+\lambda' J_R/2=P R$. Multiply the previous equation by $\lambda J_R$ and use the product rule. The original angular integral becomes

$$
 \begin{aligned}
 \int_{b_1}^{b_2}P R X\,db
 &=[\lambda J_R X]_{b_1}^{b_2}\\
 &\quad-\sum_{j=a,v}\int_{b_1}^{b_2}\lambda J_R c_j I(j)\,db.
 \end{aligned}
$$

A fixed $j$ leaves a rational integral. Each moving $j$ is affine in $b$. Put $z=\sqrt{(j-4)/j}$, so $j=4/(1-z^2)$. Direct integration of the bubble on the Euclidean branch gives

$$
 I(j)=\frac{2}{jz}\log\frac{z-1}{z+1}.
$$

Continuations use the branch of the original integral. Each term is now rational times at most one logarithm. Partial fractions and integration by parts give ordinary polylogarithms of length at most two. The endpoint box has the same bound from its radial logarithm and quadratic denominator. Different channels can use different rationalizing parameters because the decomposition is additive. Apparent endpoint poles must be combined at common cutoffs. The first term of the formula shows exactly where the retained boundary primitive enters the physical calculation.

## 27. One remaining integral and a measurable return

Write $w_b=b(1-b)$, $w_z=z(1-z)$, $A(b)=4b/(1-b)$ and $B(b)=4b$. Use the bin $0<b<d<1/2$ together with its reflected copy. The polarization projection in §§796 and 803 of the source gives an ordered kernel. For $b<z$ it is $A(b)+B(b)/w_z$. For $z<b$ interchange the two arguments. The detector reflection contributes a factor two. The real initial Born factor and the absorptive factor are then continued on the same energy path.

We use the full inner source $\mathcal F(q,z)$ of that projection. Its alternating part is $24(1+sw_z/2)X_z$. The triangles, adjacent boxes and constants belong to $\mathcal F$ as well. The reduction below acts on the full density; evaluating its unvaried numerical value requires those other terms. In the specified slot difference the underlying equality of two one-loop single-negative amplitudes holds in the regulated external convention. Common scalar conversions and the mass derivative therefore cancel in that difference. This scheme statement is part of the input to the ordered kernel.

Define $\mathcal B_R(l,r)=\int_l^r P(w_b)R(b)g_1(-q,b)\,db$. The four rows required after exchanging the integrations are

$$
 R=A,\quad B,\quad 1,\quad 1/w_b.
$$

Indeed $P=w_bS$, and after stripping $S$ their numerators are $4b^2,4b^2(1-b),w_b,1$. All have degree at most three. In the three orderings $\lambda$ is proportional, by nonzero energy factors, to the quartic or one of the two conics of Section 20. Hence Section 26 evaluates every $\mathcal B_R$ in ordinary functions of length at most two. The constant in the Born factor only requires rational integration.

For fixed $z$ split the $b$ integral at $l=\min(z,d)$. The part above $z$ is present only when $z<d$. The original convergent observable in the source normalization becomes

$$
 \begin{aligned}
 O_P=-2\pi\int_0^{1/2}\mathcal F(q,z)\bigg\{&
 \mathcal B_A(0,l)+\frac{\mathcal B_B(0,l)}{w_z}\\
 &+\mathbf1_{z<d}\left[A(z)\mathcal B_1(z,d)
       + B(z)\mathcal B_{1/w_b}(z,d)\right]\bigg\}\,dz .
 \end{aligned}
$$

The factor $w_b$ has removed the explicit detector-axis pole. This is one remaining physical angular integration. Even though its coefficients have just been integrated in ordinary functions, no conclusion about the final integral's complete function class follows from this step.

### The first double return

The interior saddle at $z=1/2$ is separated by a fixed distance from the bin edge. In a neighbourhood of that point only $b<z$ occurs. The outer alternating saddle is outside the detector interval. Let $C_\gamma[f]$ denote the compact period with weight $f$ transported from the vanishing cycle. For that initial cycle the normalization is

$$
 C_\delta[f]=\frac{16\pi^2}{q^{3/2}\sqrt m}
 \int_0^{\pi/2}\frac{f((1-k\sin^2\theta)/4)}
 {\sqrt{1-k\sin^2\theta}}\,d\theta,\qquad
 m=q/16,\quad k=1-1/m .
$$

The alternating density supplies $24$, the reflected detector supplies two, and the folded inner cycle supplies one half. With $H(w)=1+sw/2$ the double-return difference and its transports are

$$
 J_\gamma=-24\pi\big[
 C_\gamma[H]\,\mathcal B_A(0,d)+
 C_\gamma[H/w]\,\mathcal B_B(0,d)\big].
$$

At $d=1/4$ the normal threshold also reaches the kernel diagonal at the boundary. The source uses $4-qb,4-qz$ as local coordinates, preserving the diagonal. The ordered primitive of the regular and half-integral powers avoids exponent $-1$ on both triangles. Their Puiseux endpoint terms return after two turns. Terms multiplying the separated inner saddle are retained in the displayed formula. This check differs from the collinear logarithm in Section 8.

The relation $C_\gamma[1/w]=-s C_\gamma[w]$ follows from Section 4 on the closed curve. Hence the return uses the two compact periods together with ordinary coefficients. At $d=1/3$ the two endpoint changes in Section 25 have nonzero determinant, so the pair can actually be recovered by continuation. On a differential base containing the ordinary coefficients, their derivatives and the finite algebraic data, the compact standard representation stays irreducible under the stated monodromy input. Its nonzero map to the return is injective. This gives a lower bound of two on the homogeneous order, and the two-period representation gives the upper bound. The result applies to this first return. The minimal equation over the rational energy field for the original unvaried interference remains open here.

## 28. Evidence, dependencies and reproducibility

**Edition.** This English working chapter reorganizes the argument by observable. Sections 11–16 adapt the earlier helicity-rank note, adding the finite-order matching analysis. Sections 20–25 incorporate the earlier angular-weight proof. The preceding graph calculation, the continuation tests, the angular differential argument and the bin reduction give the links between them. This is one continuous chapter of a much larger manuscript. It does not replace the source's proofs for unrelated graph families.

**What can be checked locally.** The accompanying Python script [check.py](/checks/marked-box.py) uses SymPy to construct the Gram determinants, the box and moment identities, the physical projection of the seven effective numerators, the exceptional minors, the angular variation polynomial and the three radial decompositions. The companion [helicity.py](/checks/marked-box-helicity.py) builds the folded matrix from its rational kernels and tests the minor, right-angle rank, cofactor vector and the three Taylor-invisible rows. The period script [periods.py](/checks/physical-periods.py) includes the specialization of the four conic constraints. Run the scripts with assertions enabled. These are checks of algebraic identities. They do not determine a contour, reconstruct all external tensors or constitute peer review.

**Inputs requiring review.** The oriented saddle coefficient and the normal half-integer term enter Sections 7–8. The tensor pole bounds and the complete ordinary dictionary enter Sections 10 and 15. The uncut angular boundary construction enters Section 17. The independent translations of the full source space enter Section 19. The physical projection and the endpoint test enter Sections 25 and 27. The implication proved in each case uses its stated input. No new independent evaluation of the 171 original labels or all the cited analytic continuations is claimed.

### Source trail

- Yu Zhehao, *Physical periods of Feynman graphs*, working manuscript. The graph and chain argument uses §§653, 660, 707, 742–748 and 824–827. The projected amplitude and changes of variable use §§990–1008. The angular sources, ordered detector and boundary reduction use §§796, 798, 803–806 and 1432–1437.
- [Propagator conventions and routing, Table 2 and Section 4](https://arxiv.org/html/2502.00118v1). [External-state and amplitude conventions](https://arxiv.org/abs/2502.03282v1). [Associated tensor and integral files](https://zenodo.org/records/15154847). These identify external data and conventions. The rank and continuation arguments here are claims of the working manuscript.
- [Baikov total derivatives and dimension shifts](https://doi.org/10.1103/PhysRevD.98.025023). The fixed-denominator derivative in Section 4 is displayed explicitly so the regulator dependence can be checked in the convention used here.
