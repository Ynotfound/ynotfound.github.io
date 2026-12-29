---
translationKey: moving-mass-window
lang: en
englishOnly: true
title: "Open chains and closed rings under a moving mass window"
description: "Moving a heavy segment through an open chain and a closed ring tests two distinct uniform estimates."
category: "GRAPH INTEGRALS"
tags: ["Uniform estimates", "Working draft"]
date: 2026-12-29
publishedAt: 2026-12-29
workingDraft: true
pdf: /papers/moving-mass-window.pdf
draft: false
---

Version 0.1 · 29 December 2026 · 2 pages in the PDF

**Abstract.** A chain and a ring can have identical local building blocks and still respond quite differently when the heavy portion moves. The comparison uses the complete finite term of a primitive graph. It singles out the end condition as a source of the effect and separates it from an overall period normalization.

## The comparison to perform

Work in Euclidean dimension $4-2\epsilon$ with positive masses, unit powers, scalar numerator and no symmetry factor. The project uses local MS with a factor $e^{\gamma_E\epsilon}(\mu^2)^\epsilon/\pi^{D/2}$ per integration. Write $I=P/(H\epsilon)+F+O(\epsilon)$ for $H$ loops. The observable is $\Delta=(F_C-F_A)/P$ computed separately for each topology. The division by its own period matters because closure changes that period.

A cell consists of two paths of three segments between the left and right ports. The four intermediate vertices each have a spoke to a common root. Chain $r=4k+1$ cells by identifying adjacent ports. For the open chain, add a spoke at each end. For the ring, identify the ends and omit those two spokes. Place the external points at the root and first junction. The resulting loop counts are $5r+1$ and $5r$.

In configuration A the ten masses per cell are two on cells 2 through $k+1$. Configuration C moves that window to cells $k+2$ through $2k+1$. All remaining masses and the scale are one. This preserves the mass multiset. It changes where the modified cells sit relative to the marked ends.

## The variable propagated along the chain

For the individual parent cell use the normalized projective law proportional to $\Omega/\Psi^2$, where $\Psi$ is the complementary tree polynomial. If the two terminal spoke lengths are $\alpha_L,\alpha_R$, the report assigns the variance

$$
v_j=\tfrac14\left(\mathbb E\log^2(\alpha_R/\alpha_L)-\pi^2/3\right).
$$

Let $V_i=\sum_{j\le i}v_j$, $V=V_r$ and $u=V_i/V$. Under a common logarithmic change of squared masses in a prefix, write $G_{\le i}=-\partial_\theta(F/P)$ at zero change. Along an open chain the successive logarithmic increments add. A ring instead imposes return in both radius and angle, with an inverse square-root weight in the total duration.

The archived asymptotic laws for $G_{\le i}$ are $2\arcsin(\sqrt u)/\pi$ and $u$ respectively. The general statement assumes a fixed finite library of shapes, comparable path lengths within cell $j$ at scale $K_j$, and $\sum_j K_j/\max_j K_j$ tending to infinity. It is uniform on bounded Euclidean momenta and compact positive mass ranges. A single dominating cell falls outside this limit.

## A finite certificate and a scale check

For equal cells, the first quarter of the open profile carries weight $1/3$ and the next quarter carries $1/2-1/3=1/6$. A mass change from one to two changes the squared-mass logarithm by $\log4$. Thus the limiting window difference is $(1/6)\log4=(\log2)/3$. In the ring both quarters have weight $1/4$. The limiting calculation explains the contrast. The manuscript uses separate estimates to obtain finite bounds.

For $k\ge2^{30}$ and $0\le t=p_E^2\le16$, T1140 and T1168 report

$$
\frac19<\Delta_{\rm open}<\frac7{20},\qquad
|\Delta_{\rm ring}|\le\log(1+t/r)<2^{-28}.
$$

At zero momentum rotation gives exact equality in the ring. With momentum restored a physical path in the first cell bounds the resistance and symmetry assigns it mean parameter share $1/r$. At the smallest admissible $k$, $r=4294967297$, so $16/r<2^{-28}$ already checks the last inequality.

## How to audit the result

The recorded calculation with count 4294967297 and 96 bits concerns the closed projective period at 21474836485 loops. It uses a compact count. It cannot replace either window certificate. First verify the two edge constructions and terminal positions, then read the error estimates in junction-example and closed-example separately. An independent review should check the uniform remainder when integrating the prefix derivative over the full mass deformation. The present comparison does not cover vanishing masses or a timelike boundary value.
