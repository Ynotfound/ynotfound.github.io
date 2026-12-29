---
translationKey: nine-edge-elliptic
lang: en
englishOnly: true
title: "A nine-edge integral on the upper lip of the three-particle cut"
description: "A dispersion integral at a fixed algebraic point links an upper-lip derivative to a complete elliptic integral. The normalization needs review."
category: "ELLIPTIC INTEGRALS"
tags: ["Three-particle cut", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/nine-edge-elliptic.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 4 pages in the PDF

**Abstract.** Two uncut values of a three-loop diagram can be compared using a single real discontinuity and a below-threshold factor. We track the normalization from nine unit edges to an elliptic integral, differentiate with masses fixed and evaluate the result at $s=225+i0$. The argument for algebraic independence at this particular point uses a classical transcendence theorem for $\Gamma(1/4)$ and $\pi$. The more general proposed arithmetic classification is kept separate from this example.

## The original polynomial insertion

Between vertices 0 and 1 take paths through 3, 4 and 5 with respective masses $m_1,m_2,m_3$ constant on each path. From 1 to 2 take one path through 6 and a direct edge, all of mass $M$. Use denominators $m^2-q^2-i0$ and loop measure $\exp(\gamma_E e)(\mu^2)^e d^{4-2e}q/(i\pi^{2-e})$. The terminals are 0 and 2. Start at $s=P^2<0$ and continue through the upper half-plane. All entries below are the complete uncut bare finite terms.

Write $A_i=m_i^2$, $w=-s$, and use Euclidean dots $d_{ij}=q_i\cdot q_j$, $b_i=P_E\cdot q_i$, $D_i=d_{ii}+A_i$ with $\sum q_i=P_E$. The two entries are the scalar insertion and

$$
\begin{aligned}
 C={}&-A_1d_{23}-A_2d_{13}-A_3d_{12}\\
 &-wd_{23}/3-A_2b_3-A_3b_2-2b_2b_3/3 .
\end{aligned}
$$

Every dot must change sign if written with Minkowski momenta. On any pair of paths the propagators give eight powers of decay and the numerator costs at most two. On all three the corresponding count is twelve minus two, greater than eight. The three-edge bubble is also convergent. Consequently the four-dimensional reductions below apply without a pole feeding a finite term.

## Why the first block yields a unit

For the three-path block denote integration by $I_H$. The source uses the radial transform with $z=x^2/4$, $\Phi(u)={}_0F_1(2;-u)$, $f_i=K_0(2\sqrt{A_i z})$, $g_i=-z\partial_z f_i$. Write

$$
 [h]=8\int_0^\infty z\Phi(wz)h\,dz,\qquad
 \mathcal B(h)=-8\int_0^\infty zh\,\partial_z\Phi(wz)\,dz .
$$

For complementary indices $i,j,k$ put $y_i=f_i g_jg_k/z$, $y=g_1g_2g_3/z$, $Y_i=[y_i]$, $W_i=\mathcal B(y_i)$, $L_i=I_H[b_i]$. A single derivative on each of paths $j,k$ gives $Y_i=-I_H[d_{jk}]$. The two further contraction identities used in the source are

$$
 I_H[b_jb_k]=-wY_i+3W_i/2,\qquad
 wY_i=W_i+A_jL_k+A_kL_j+\mathcal B(y).
$$

The first follows by taking two divergences of $x_\mu x_\nu y_i/(4z)$ and using $(z^2\partial_z\Phi)'=-wz\Phi$. The second uses $z\partial_z g_j=-A_jzf_j$ in $\mathcal B(z\partial_z y_i)=-wY_i$. These are distributional divergences. Integrating by parts at a positive lower cutoff and then removing it gives

$$
 \mathcal B(y)=8\lim_{z\downarrow0}zy-\sum_i A_iY_i
             =1-\sum_i A_iY_i
$$

since each $g_i$ tends to $1/2$. Substitution at $i=1$ leaves $I_H[C]=\sum_i A_iY_i+\mathcal B(y)=1$. Losing the boundary would remove the entire first column.

For the scalar column introduce $U=xy+yz+zx$ and the homogeneous cubic $F=(A_1x+A_2y+A_3z)U-sxyz$. On the positive simplex $x+y+z=1$ put $J(s)=\int dx\,dy/F$. The three insertions $D_i$ carry relative weights $yz/U,zx/U,xy/U$, which sum to one. Differentiation in $s$ gives $xyz/F^2$, the four-dimensional scalar integral with reduced powers $222$. Thus $I_H[1]=J'(s)$, with a positive sign because the derivative is with respect to $s$.

## A density from two quadratic changes of variable

Use projective coordinates $x=r,y=1-r,z=r(1-r)h$. With $X=A_1/(1-r)+A_2/r$ and $\sigma=(X+A_3h)(1+h)/h$, the integral becomes

$$
 J(s)=\int_0^1\frac{dr}{r(1-r)}
 \int_0^\infty\frac{dh}{h(\sigma-s)}.
$$

There are two inverse branches in each change of variable. Summing their absolute Jacobians gives $2/\sqrt{(X-d)(X-c)}$ and $2/\sqrt{(\sigma-X-A_3)^2-4A_3X}$ respectively, where $d=(m_1-m_2)^2$, $c=(m_1+m_2)^2$. Since $X\ge c$ and $\sigma\ge(\sqrt X+m_3)^2$, the lower endpoint is $s_+=(m_1+m_2+m_3)^2$. Positivity on the Euclidean germ justifies changing integration order. The resulting Cauchy integral has boundary value $\Im J(s+i0)=\pi\rho(s)$ with

$$
 \rho(s)=4\int_c^u\frac{dx}{\sqrt{(x-d)(x-c)(u-x)(v-x)}},
 \qquad u=(\sqrt s-m_3)^2,\quad v=(\sqrt s+m_3)^2 .
$$

The order is $d<c<u<v$. Set $D_*=(u-d)(v-c)$, $z_*=8/\sqrt{D_*}$ and $\lambda=(u-c)(v-d)/D_*$. The substitution $(u-d)(x-c)/((u-c)(x-d))$ maps the interval to $[0,1]$ and gives $\rho=z_*K(\lambda)$. We use the parameter convention $K(\lambda)=\int_0^{\pi/2}(1-\lambda\sin^2\theta)^{-1/2}d\theta$.

## Differentiation before specialization

On this open interval the density is real analytic. Differentiate the elliptic expression to obtain $\Im J'=\pi(z_*'K+z_*\lambda'K_\lambda)$. Directly differentiating the moving square-root endpoint would separate divergent terms. A convenient check is

$$
 \frac{\lambda'}{\lambda}=(c-d)\left(
 \frac{u'}{(u-c)(u-d)}-\frac{v'}{(v-c)(v-d)}\right)>0.
$$

Here $u'=\sqrt{u/s}$ and $v'=\sqrt{v/s}$, and $\sqrt x/((x-c)(x-d))$ decreases for $x>c$. In particular one cannot replace the cross ratio by a constant before differentiating.

Choose masses $2,4,7$ and $\sqrt{s_*}=15$. The threshold is 169. The roots are $4,36,64,484$ and $D_*=60\cdot448$. Consequently $\lambda=28\cdot480/(60\cdot448)=1/2$ and $z_*=1/(2\sqrt{105})$. Substitution of $u'=8/15$, $v'=22/15$ gives $z_*'/z_*=-613/100800$ and $\lambda'=167/33600$. For $K=K(1/2)$ the Legendre relation gives $2KE-K^2=\pi/2$ and hence $K_\lambda(1/2)=\pi/(2K)$. We obtain

$$
 \Im J'=\frac{\pi}{2\sqrt{105}}\left(
 -\frac{613}{100800}K+\frac{167}{33600}\frac{\pi}{2K}\right).
$$

The bubble is evaluated with constant $M=15$. At $s_*=M^2$ symmetry about $1/2$ gives

$$
 T=\int_0^1\frac{x\,dx}{M^2-s_*x(1-x)}
 =\frac{1}{2M^2}\int_0^1\frac{dx}{(x-1/2)^2+3/4}
 =\frac{\pi}{675\sqrt3}.
$$

Its own threshold is $4M^2$, so this is real. The requested full columns are $F_C=T$, $F_1=TJ'(225+i0)$.

## What the jump says about the full values

Let $k=\overline{\mathbb Q}$. The input from transcendence theory is algebraic independence of $\pi,\Gamma(1/4)$, as cited in the source. Since $K=\Gamma(1/4)^2/(4\sqrt\pi)$, it follows that $K$ is transcendental over $k(\pi)$. If the two columns were dependent over $k$, then $J'$ would be algebraic over $k(\pi)$ because $T$ is a nonzero algebraic multiple of the transcendental $\pi$. Conjugation preserves this field. Thus $\Im J'$ would be algebraic over it too. The displayed jump equation multiplied by $K$ is a genuine quadratic for $K$ over that algebraic extension, a contradiction. This argument needs neither a formula for the real part nor a numerical fit.

For comparison put $X_0=\Im J/z_*$ and $X_1=(\Im J'-(z_*'/z_*)\Im J)/(z_*\lambda')$. Their product is $\pi^3/2$. This relation belongs to the normalized jumps. Substitution of the full complex values is unjustified. The fixed-point result also gives no general criterion for membership in a logarithmic function field as $s$ varies.

## References and review boundary

The derivative and complementary-period formulas use NIST DLMF §§19.4, 19.6 and 19.7 after replacing modulus by squared modulus. The arithmetic input is recorded in M. Waldschmidt, *Transcendence of periods: the state of the art*, Theorem 14. The source also refers to G. V. Chudnovsky, *Algebraic Independence of Values of Exponential and Elliptic Functions*, ICM 1978, for the more general period and quasi-period argument. That extension and any comparison-torsor interpretation are outside this derivation. Review should first check the distributional normalization and the precise theorem hypotheses.
