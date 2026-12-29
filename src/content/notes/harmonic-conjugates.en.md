---
translationKey: harmonic-conjugates
lang: en
englishOnly: true
title: When does a harmonic function have a global conjugate?
description: A local derivative test, an integral around a hole and a real integral evaluated on a semicircle.
category: MATHEMATICS
tags: [Complex analysis, Periods, Harmonic functions]
date: 2026-12-29
order: 15
draft: false
---

[Read the PDF](/papers/harmonic-conjugates.pdf) · [Python check](/checks/harmonic-conjugates.py) · Version 1.0 · 29 December 2026

A real-valued function can satisfy Laplace's equation everywhere in its domain and still fail to be the real part of a single-valued holomorphic function there. The obstruction can be measured by integrating one real differential around closed curves. We derive that differential from the complex derivative, use it to decide the question for a punctured plane, and follow the same winding calculation into a real integral with two competing evaluations.

## From a directional test to a derivative

Work on a connected open subset $D$ of the complex plane. Write $z=x+iy$ and $f=u+iv$, with real $u,v$. First assume that the complex difference quotient has a limit at $z$. Restricting the increment to the real axis gives $u_x+iv_x$. Restricting it to the imaginary axis gives $v_y-iu_y$. Equality forces

$$
u_x=v_y,\qquad u_y=-v_x.
$$

The two tests use only two lines. To conclude that the quotient has the same limit along every path, some control of the remainder is needed. Suppose $u,v$ are continuously differentiable in a neighborhood of $z$. The real first-order expansion at $z$, with $h=a+ib$, is

$$
f(z+h)-f(z)=(u_x+iv_x)a+(u_y+iv_y)b+o(|h|).
$$

Under the two equations the coefficient of $b$ is $i$ times the coefficient of $a$. Dividing by $h$ gives the derivative along arbitrary increments. This proves the sufficient direction with a precise regularity hypothesis.

There is a useful way to retain the failed part of this calculation. Define

$$
\partial_z=\tfrac12(\partial_x-i\partial_y),\qquad
\partial_{\bar z}=\tfrac12(\partial_x+i\partial_y).
$$

The real differential splits as $df=f_z\,dz+f_{\bar z}\,d\bar z$. A complex-linear differential commutes with rotation by $i$. The term in $d\bar z$ reverses that rotation, so its coefficient must vanish. For example $f(z)=|z|^2$ has $f_{\bar z}=z$. It is complex differentiable at the origin, where the difference quotient is $\bar h$, yet it is holomorphic on no neighborhood of that point.

## An orientation convention that matters

For twice continuously differentiable components, differentiating the two equations gives

$$
\Delta u=v_{yx}-v_{xy}=0,\qquad
\Delta v=-u_{yx}+u_{xy}=0.
$$

A harmonic conjugate of $u$ will mean a real function $v$ such that $u+iv$ is holomorphic. Under this convention the conjugate of $v$ can be taken to be $-u$. Indeed, multiplication by $-i$ turns $u+iv$ into $v-iu$. Swapping the two functions without the sign would reverse the orientation. The example $u=x$, $v=y$ distinguishes the two choices immediately.

If $v_1$ and $v_2$ are both conjugates of the same function, both derivatives of $v_1-v_2$ vanish. Connectedness gives one additive constant. On a disconnected domain the constant can be chosen separately on each component.

## A period criterion

Assume from now on that $u$ is twice continuously differentiable and harmonic. Its two first derivatives prescribe the entire differential of any candidate conjugate,

$$
\alpha=-u_y\,dx+u_x\,dy,\qquad d\alpha=(\Delta u)\,dx\wedge dy.
$$

The form is closed. On a small disk Green's theorem gives zero integral around rectangles. This already supplies a local construction. Starting at $(a,b)$ in a rectangle, go horizontally and then vertically and define

$$
v(x,y)=-\int_a^x u_y(t,b)\,dt+\int_b^y u_x(x,s)\,ds.
$$

Differentiating the second integral in its upper limit yields $v_y=u_x$. Differentiation in $x$ gives $-u_y(x,b)+\int_b^y u_{xx}(x,s)\,ds$. Substitution of $u_{xx}=-u_{yy}$ reduces this to $-u_y(x,y)$. Thus the prescribed differential is locally realized.

**Global criterion.** A single-valued harmonic conjugate exists on $D$ if and only if $\int_\gamma\alpha=0$ for every piecewise smooth closed curve in $D$.

Necessity follows by integrating $dv$ around the curve. For sufficiency fix a base point $z_0$ and integrate $\alpha$ from $z_0$ to $z$. Two choices of path, with the second reversed, give a closed curve. The assumed vanishing makes the answer independent of the choice. On every small rectangle the resulting function differs from the preceding local construction by a constant, so it has the required derivatives. This argument also explains why checking a family of generators suffices when the domain has finitely many holes. A closed form has the same integral on homologous curves by Stokes' theorem.

## The puncture and the missing angle

Take $D=\mathbb C\setminus\{0\}$ and $u=\log|z|$. Direct differentiation gives

$$
u_x=\frac{x}{x^2+y^2},\quad u_y=\frac{y}{x^2+y^2},\quad
\alpha=\frac{x\,dy-y\,dx}{x^2+y^2}.
$$

On the circle $z=R e^{it}$ the numerator becomes $R^2dt$. The integral from $0$ to $2\pi$ is $2\pi$ for every positive $R$. Consequently there is no global conjugate. On a slit plane a continuous argument provides one. Continuing it once around the original puncture changes the value by $2\pi$, hence the holomorphic logarithm changes by $2\pi i$.

The sign can be checked without a circle. Along the line $y=b>0$, traversed left to right, $\alpha=-b\,dx/(x^2+b^2)$. The angle decreases from nearly $\pi$ to nearly zero. Reversing the direction changes the sign. Forgetting this reversal in a contour deformation would predict a negative value for a positive integral.

A hole alone does not force failure. On the very same domain take $u=x/(x^2+y^2)$. The function $1/z$ exhibits its conjugate $-y/(x^2+y^2)$, so every period vanishes. The deciding quantity belongs to the chosen form on the domain.

## Several punctures and a misleading outer test

For distinct points $a_j$ and real coefficients $c_j$ consider

$$
u(z)=\sum_{j=1}^m c_j\log|z-a_j|.
$$

On the plane with the marked points removed the period of the corresponding conjugate differential around any loop is $2\pi\sum_j c_j\,\operatorname{Ind}(\gamma,a_j)$. To see this, translate the calculation for one puncture and integrate a continuous lift of the local angle along the parameter interval of the path. Its final minus initial value is an integer multiple of $2\pi$. Add the contributions by linearity.

A large circle detects only the sum of coefficients. With $a_1=0$, $a_2=1$, $c_1=1$ and $c_2=-1$, the outer period vanishes. A small positive circle around zero has period $2\pi$. If both punctures are excluded inside one disk and the domain is restricted to the exterior, every allowed loop has the same winding about the two points. The conjugate then exists on that smaller domain. One can also write the holomorphic function there as a convergent series in $1/z$ for $|z|>1$, since $-\log(1-1/z)=\sum_{n\ge1}1/(nz^n)$.

## A real integral from two paths

Consider $b>0$ and the integral

$$
J(b)=\int_{-\infty}^{\infty}\frac{dx}{x^2+b^2}.
$$

The angle calculation on $y=b$ gives $bJ(b)=\pi$. A finite cutoff already has the exact answer $J_R(b)=2\arctan(R/b)/b$. The two tails are bounded above by $2/R$ because the integrand is at most $x^{-2}$ there.

The contour proof makes the same orientation visible through a pole. Integrate $1/(z^2+b^2)$ along $[-R,R]$ and the upper semicircle from $R$ back to $-R$, with $R>b$. The pole $ib$ has residue $1/(2ib)$. The residue theorem gives $\pi/b$ for the entire contour. On the arc, the reverse triangle inequality bounds the modulus of the denominator below by $R^2-b^2$. Therefore

$$
\left|\int_{\mathrm{arc}}\frac{dz}{z^2+b^2}\right|
\le\frac{\pi R}{R^2-b^2}\longrightarrow0.
$$

The lower semicircle is an independent sign check. The contour is clockwise and the enclosed residue is $-1/(2ib)$. Both changes of sign are necessary. This is also an example where a real rational integrand has no singularities on the real axis but the choice of closure still determines which local data enter the proof.

## Reproducing the checks

The companion program samples the two angular differentials on circles of different radii and orientations. For the two-puncture example it tests a small loop around each point and a large loop enclosing both. It also integrates the finite real interval by composite Simpson quadrature and compares it with the arctangent answer. The exact cutoff and the tail bound test different errors. Increasing the quadrature density at a fixed cutoff cannot recover the omitted tail.

For $b=2$ and $R=2$ the interval already contributes $\pi/4$, exactly half the infinite integral. An arc estimate at $R=b$ would be invalid because the arc passes through the pole. The finite real integral is well defined there. The distinction is a useful check on which hypotheses belong to which calculation.

## Sources and scope

This edition develops the complex derivative and harmonic-function sections of the author's mathematical physics notes. The global path test and the real integral connect that material to the earlier note on analyticity and residues. A contour evaluation was not present in the original chapter.

- L. V. Ahlfors, *Complex Analysis*, third edition, McGraw-Hill, 1979, Chapters 2 and 4.
- J. B. Conway, *Functions of One Complex Variable I*, second edition, Springer, 1978, chapters on analytic functions and complex integration.

The analytical conclusions follow from the arguments above under the stated regularity assumptions. Finite quadrature provides a check of signs and normalizations. It cannot certify vanishing on all loops.
