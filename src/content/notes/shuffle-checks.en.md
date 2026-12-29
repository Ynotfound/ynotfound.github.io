---
translationKey: shuffle-checks
lang: en
englishOnly: true
title: Testing hyperlogarithm shuffles in Rust
description: Two different algorithms count the same labelled interleavings. A six-term example shows exactly where a correct total can hide incorrect coefficients.
category: COMPUTATIONAL MATHEMATICS
tags: [Hyperlogarithms, Iterated integrals, Rust, Exact arithmetic]
date: 2026-12-29
order: 6
draft: false
---

**Abstract.** A shuffle product retains the order inside each input word. Equal letters can make several interleavings indistinguishable after their origins are erased. We derive the multiplicities from iterated integrals, implement a prefix recurrence, and check its coefficients with an independent slot enumeration. A small counterexample separates the tests that detect a lost multiplicity from those that only count histories.

[Read the PDF](/papers/shuffle-checks.pdf) · [Get the Rust program](/checks/shuffle_checks.rs) · Version 1.0 · 29 December 2026

## A six-term product with two outputs

Start with the word $01$ twice. Mark the first copy left and the second right. A history such as $LRRL$ says to take the next unused letter from the left, then two from the right, then the last letter from the left.

~~~text
History       Output
LLRR          0101
LRLR          0011
LRRL          0011
RLLR          0011
RLRL          0011
RRLL          0101
~~~

Each history respects the internal order of both copies. Once we erase the marks, six histories give two words. In the vector space with words as basis, the product is

$$
S(01,01)=4[0011]+2[0101].
$$

Brackets denote a basis vector. The strings inside them are words, so a leading zero must survive serialization.

> **The trap.** The table with coefficients three and three has the correct support, total mass, word lengths and letter counts. It still represents the wrong product.

This single example is worth keeping even when a large automatically generated test suite is available. A developer reading a failure can reconstruct all six histories by hand.

## Why integrals give this product

Fix a compact interval $[a,b]$ and continuous kernels $f_i$. For $w=i_1\cdots i_k$, use the convention

$$
I(w)=\int_{a<t_1<\cdots<t_k<b}
\prod_{j=1}^k f_{i_j}(t_j)\,dt_1\cdots dt_k .
$$

The integral of the empty word is one. Hyperlogarithmic kernels have the form $f_i(t)=1/(t-\sigma_i)$. Here their poles lie off the interval. This keeps the product argument separate from endpoint regularization.

The domain of $I(u)I(v)$ is a product of two ordered simplices. Remove the sets where a left variable equals a right variable. These sets have measure zero. On each remaining region the combined order is strict and determines a unique left-right history.

Relabelling the ordered variables gives an iterated integral of the interleaved word, with Jacobian one. Fubini's theorem applies because the kernels are bounded on a finite interval. Therefore

$$
I(u)I(v)=\sum_h I(w_h).
$$

The sum runs over histories. If four regions give the same word, all four copies remain. This is the analytic origin of the integer coefficients.

## The formal contract

Let $A$ be an alphabet and let $A^\ast$ include the empty word $\epsilon$. A word polynomial is a finite map from words to integer coefficients. In this note the shuffle of basis words has nonnegative coefficients.

Define $S(u,v)$ by choosing the $|u|$ left positions in a row of $|u|+|v|$ slots, filling them with $u$ in order, and filling the complement with $v$. Collect equal results by addition. Extend the product by bilinearity.

Three elementary consequences make good assertions.

- **Unit.** There is exactly one history when one input is empty, so $S(u,\epsilon)=[u]$.
- **Grading.** Every output has length $|u|+|v|$ and the combined multiplicity of each letter.
- **Symmetry.** Complementing the selected subset exchanges the two inputs without changing the output. Thus $S(u,v)=S(v,u)$.

The distinction between an alphabet symbol and an input position is essential. In $S(0,0)$ the two positions are different even though both carry the symbol $0$. The result is $2[00]$.

This contract concerns ordinary words. A routine that also interprets base points, endpoints, branch data or regularization constants has additional obligations.

## A recurrence from the final slot

Write $u=u'a$ and $v=v'b$, where $a,b$ are single letters. Denote right concatenation of a letter to every output by $R_a$. Partition histories according to their final slot,

$$
S(u'a,v'b)=R_a S(u',v'b)+R_b S(u'a,v').
$$

If the final slot is left, deleting it gives a history of $u'$ and $v'b$. Appending that slot gives the inverse map. The right case is identical. The classes are disjoint even when $a=b$.

The recurrence and the unit boundary determine every coefficient by induction on total length. They also identify a coding mistake. Replacing addition by map union loses the overlap between the two summands.

For $S(00,0)$ the last slot can be left in two histories or right in one. Both branches yield the key $000$. The coefficient must be $2+1=3$.

> **Local invariant.** Every update takes a count already attached to one prefix and adds that full count to the extended prefix. Incrementing by one is valid only when the incoming count is one.

The Rust implementation pushes these updates forward through the grid. The displayed recurrence describes the same grid from the receiving end.

## How much does a total certify?

Let $m=|u|$, $n=|v|$ and let $c_w$ be the coefficient of $w$ in $S(u,v)$. Forgetting the letters leaves only the choice of left slots. Consequently

$$
\sum_w c_w=\binom{m+n}{m}.
$$

Summing the recurrence over words recovers Pascal's identity. This gives two ways to see why the mass test is necessary. Both also show what the test forgets.

**Many histories, one key.** If both inputs consist only of zeros, all $\binom{m+n}{m}$ histories lead to the same word. This is a strong test of accumulation and a weak test of word order.

**One history per key.** If the alphabets of the two inputs are disjoint, each output letter identifies its source. Every coefficient is one. Two binary words $0^m$ and $1^n$ suffice to realize this extreme.

For two words of length five the mass is $252$ in either case. The output support can have one or 252 keys. A useful benchmark records both numbers. An implementation that stores all words can face very different costs despite an identical mass.

## Following the grid by hand

For $u=v=01$, cell $(i,j)$ contains the shuffle of the prefixes of lengths $i$ and $j$. The first nontrivial cell is $(1,1)$ with two copies of $00$. The last column then gives

$$
S(0,01)=[010]+2[001].
$$

The singleton contribution comes from taking the last zero from the left. The other two histories finish with the right-hand one. Symmetry supplies the corresponding row $S(01,0)$.

The final cell appends $1$ to each preceding polynomial. Both directions yield $[0101]+2[0011]$. Their sum matches the six-row example.

~~~text
             right prefix
left        empty      0           01
empty       empty      0           01
0           0          2*00        A
01          01         A           B

A = 010 + 2*001
B = 2*0101 + 4*0011
~~~

The origin contains one empty word. An empty map there would propagate zeros to every cell. A test that checks only symmetry or associativity could still accept that zero implementation. The unit and explicit coefficient examples rule it out.

## Rust representation and ownership

The program uses an ordered map from ASCII strings to unsigned counts. An ordered map makes a mismatch reproducible in a printed diagnostic. It is not required by the algebra.

~~~rust
type Polynomial = BTreeMap<String, u64>;
~~~

At cell $(i,j)$, all incoming contributions have arrived once its left and upper neighbours have been processed. In row-major order, new terms can only move to $(i+1,j)$ or $(i,j+1)$. There is no backward edge.

The implementation transfers ownership of the finished map with the following expression.

~~~rust
std::mem::take(&mut grid[i][j])
~~~

This leaves an empty map behind and lets the loop update other cells without retaining a borrow of the source. When both successors exist, the code clones the word for the first successor and consumes it for the second.

The actual accumulation is short,

~~~rust
*grid[i + 1][j].entry(v).or_default() += c;
~~~

The variable $c$ carries the full incoming multiplicity. The example accepts ASCII words because it indexes bytes. A larger alphabet of symbols represented by several bytes would require tokenization before the length and prefix operations.

## An oracle that chooses slots first

A second implementation should have a different failure mode. Instead of updating a grid, the checker enumerates all binary masks of length $m+n$ and keeps only those with $m$ set bits. A set bit reads the next letter of the left input.

~~~rust
for mask in 0u32..(1 << n) {
    if mask.count_ones() as usize != a.len() {
        continue;
    }
    // Fill the selected positions in order.
}
~~~

Here the local variable `n` is the **total** length. The code reads bit zero first. The reverse convention would enumerate the same family of subsets, but an audit of one mask must use the stated convention.

With $u=01$, $v=0$, the masks select slot sets $\{1,2\}$, $\{1,3\}$ and $\{2,3\}$ in one-based notation. They give $010$, $001$ and $001$. Both input iterators must be exhausted at the end of each accepted mask.

The mask routine inspects $2^{m+n}$ candidates, including the rejected ones. Its purpose is independent checking at small sizes. The program explicitly limits the combined length to ten in this routine.

## Checking a single disputed coefficient

There is a third way to investigate a mismatch without expanding all output words. Fix a target word $w$ of length $m+n$. Define $C(i,j)$ as the number of histories producing the first $i+j$ letters of $w$ from the two prefixes.

Start with $C(0,0)=1$. Use one-based letter indices and put $k=i+j$. At other cells,

$$
\begin{aligned}
C(i,j)={}&[i>0,\ u_i=w_k]C(i-1,j)\\
&+[j>0,\ v_j=w_k]C(i,j-1).
\end{aligned}
$$

Each bracket is one if all its conditions hold. Omit a summand on the corresponding boundary. Filtering the last-slot recurrence proves this formula by induction.

For $u=v=01$ and $w=0011$, the cell $(1,1)$ has value two. Both $(2,1)$ and $(1,2)$ inherit two paths, since only a final one is allowed there. The last cell receives four.

This targeted check needs $(m+1)(n+1)$ counts and no map of output words. It is a hand-audit method here. The distributed program uses the full mask oracle so that an unexpected extra key also fails the test.

## Associativity needs the coefficients

A triple shuffle assigns each slot one of three labels, preserving the order inside each source. Forgetting the boundary between the first two sources gives a history for a merged word and the third source. Inside the merged positions one still has a complete two-source history.

This construction is reversible. Grouping the last two sources first gives a second decomposition of exactly the same labelled histories. Hence

$$
S(S(u,v),w)=S(u,S(v,w)).
$$

The notation uses the bilinear extension. When an intermediate key has coefficient $c$ and its next shuffle yields coefficient $d$, the contribution must be $cd$.

For three single zeros, the first product is $2[00]$. The second step gives $2\cdot3[000]=6[000]$. Treating the intermediate polynomial as a set would lose a factor of two.

The routine `times` performs this weighted extension. For convenience the test computes the right side as $S(S(v,w),u)$. It uses commutativity, which the pair loop checks separately on its own finite domain. The three-label bijection supplies the general mathematical proof.

## A bad table that survives easy tests

Compare these two maps for the product of $01$ with itself.

~~~text
word     exact     corrupted
0011       4          3
0101       2          3
total      6          6
~~~

Both outputs contain two zeros and two ones. Both maps have positive integer coefficients. Swapping the two identical inputs supplies no further information. Even checking the number of distinct outputs leaves the corrupted map undetected.

The program constructs this corrupted table explicitly. It asserts that the total is six, then requires inequality with the mask enumeration. A checker that compares only masses would fail this negative test.

There is an analytic version of the same trap. Suppose all letter kernels equal the constant function one on $[0,1]$. Every integral of length four then has value $1/24$. Either table gives $6/24=1/4$, the correct square of $I(01)=1/2$ for those kernels.

> A numerical test can identify two distinct formal words. To validate the word algebra, compare coefficients before evaluating the words.

The next calculation separates the two tables with a simple choice of distinct kernels.

## A functional test with distinct kernels

Take $f_0(t)=1$ and $f_1(t)=t$ on $[0,1]$. These smooth test kernels keep the arithmetic elementary. For a word with letter exponents $e_j\in\{0,1\}$, successive integration gives

$$
I(e_1\cdots e_k)=
\prod_{j=1}^k\frac{1}{j+\sum_{i=1}^j e_i}.
$$

Indeed, integrating the first $j$ variables up to an upper endpoint $x$ produces a constant times $x^{j+\sum_{i\le j}e_i}$. The next integration supplies precisely the next denominator.

This gives $I(01)=1/3$, $I(0011)=1/48$ and $I(0101)=1/72$. The correct table evaluates to

$$
\frac4{48}+\frac2{72}=\frac19=I(01)^2 .
$$

The corrupted table gives $3/48+3/72=5/48$, short by $1/144$.

This hand calculation tests the time-order convention as well as the multiplicities. A program using the opposite convention must reverse its words before comparing individual integral values. The combinatorial product itself remains compatible with simultaneous reversal.

## Reproducing the finite run

Download [shuffle_checks.rs](/checks/shuffle_checks.rs). Use a Rust compiler with the 2021 edition and enable overflow checks. No crates or input files are required.

~~~text
rustc --edition=2021 -C overflow-checks=yes shuffle_checks.rs
./shuffle_checks
~~~

On Windows the second command is `.\shuffle_checks.exe`. The checked run used Rust 1.98.0. There are $1+2+\cdots+2^5=63$ binary words of length at most five, including the empty word. The ordered pair test therefore covers $63^2=3969$ inputs.

Summing the labelled histories gives an independent count,

$$
\sum_{i,j=0}^{5}2^{i+j}\binom{i+j}{i}=453333.
$$

The triple loop uses $15$ words of length at most three and checks $15^3=3375$ triples. The expected output is

~~~text
01 x 01 = {"0011": 4, "0101": 2}
3969 pairs, 453333 labelled interleavings
3375 associativity checks, one corrupted table rejected
~~~

The largest possible pair mass is $252$. For the triple loop the largest multinomial mass is $9!/(3!)^3=1680$. These bounds keep the example comfortably inside its integer type. Reassess overflow before increasing either limit.

## What this checks in a port

**Result.** The two independent enumeration strategies agree coefficient by coefficient on the stated finite domain. The proof explains why the recurrence is correct for abstract words. The executable test covers the supplied implementation and input sizes.

When adapting the check to a hyperlogarithm package, compare ordinary word polynomials first. Record the symbol ordering and the rule for empty words. Only then add endpoint data, singular letters and any regularization prescription. A successful result on ordinary binary words cannot certify those further operations.

**References**

- [O. Schnetz, *HyperlogProcedures*](https://github.com/oliverschnetz/HyperlogProcedures), the Maple project and its version 0.8 documentation. This independent Rust exercise addresses one underlying algebraic operation.
- [E. Panzer, *Algorithms for the symbolic integration of hyperlogarithms with applications to Feynman integrals*](https://arxiv.org/abs/1403.3385), for iterated integrals and the word algebra.
- [Rust standard library, BTreeMap](https://doc.rust-lang.org/std/collections/struct.BTreeMap.html) and [mem::take](https://doc.rust-lang.org/std/mem/fn.take.html), for the collection operations.

**Version 1.0 · 29 December 2026.** Exact finite tests and a worked analytic example. No performance comparison or full-package equivalence is claimed.

[Research software](/en/projects/hyperlogprocedures/) · [High-loop calculations](/en/research/quantum-field-theory/)
