//! An independent finite test of the ordinary shuffle on binary words.
//! rustc --edition=2021 shuffle_checks.rs -o shuffle_checks
//! Only the standard library is used. Counts fit u64 for these small inputs.

use std::collections::BTreeMap;
type Polynomial = BTreeMap<String, u64>;

fn words(limit: usize) -> Vec<String> {
    let mut out = vec![String::new()];
    for n in 1..=limit {
        for value in 0..(1usize << n) {
            out.push(format!("{value:0n$b}"));
        }
    }
    out
}

// Scatter prefixes into two disjoint classes. Equal output words collect.
fn shuffle(a: &str, b: &str) -> Polynomial {
    assert!(a.is_ascii() && b.is_ascii());
    let mut grid = vec![vec![Polynomial::new(); b.len() + 1]; a.len() + 1];
    grid[0][0].insert(String::new(), 1);
    for i in 0..=a.len() {
        for j in 0..=b.len() {
            if i == a.len() && j == b.len() {
                return std::mem::take(&mut grid[i][j]);
            }
            for (w, c) in std::mem::take(&mut grid[i][j]) {
                if let Some(&letter) = a.as_bytes().get(i) {
                    let mut v = w.clone();
                    v.push(letter as char);
                    *grid[i + 1][j].entry(v).or_default() += c;
                }
                if let Some(&letter) = b.as_bytes().get(j) {
                    let mut v = w;
                    v.push(letter as char);
                    *grid[i][j + 1].entry(v).or_default() += c;
                }
            }
        }
    }
    unreachable!()
}

// Independent oracle: choose all left slots at once, then fill both subsequences.
fn enumerate(a: &str, b: &str) -> Polynomial {
    let n = a.len() + b.len();
    assert!(a.is_ascii() && b.is_ascii() && n <= 10);
    let mut result = Polynomial::new();
    for mask in 0u32..(1 << n) {
        if mask.count_ones() as usize != a.len() { continue; }
        let (mut left, mut right) = (a.chars(), b.chars());
        let mut w = String::new();
        for k in 0..n {
            let next = if mask & (1 << k) != 0 { left.next() } else { right.next() };
            w.push(next.unwrap());
        }
        assert!(left.next().is_none() && right.next().is_none());
        *result.entry(w).or_default() += 1;
    }
    result
}

fn times(p: Polynomial, b: &str) -> Polynomial {
    let mut out = Polynomial::new();
    for (word, scale) in p {
        for (w, c) in shuffle(&word, b) {
            *out.entry(w).or_default() += scale * c;
        }
    }
    out
}

fn choose(n: usize, k: usize) -> u64 {
    (1..=k).fold(1, |c, i| c * (n + 1 - i) as u64 / i as u64)
}

fn main() {
    let example = shuffle("01", "01");
    assert_eq!(example, Polynomial::from([("0011".into(), 4), ("0101".into(), 2)]));
    println!("01 x 01 = {example:?}");
    let wrong = Polynomial::from([("0011".into(), 3), ("0101".into(), 3)]);
    assert_eq!(wrong.values().sum::<u64>(), 6);
    assert_ne!(wrong, enumerate("01", "01"));

    let inputs = words(5);
    let mut pairs = 0;
    let mut histories = 0;
    for a in &inputs {
        for b in &inputs {
            let p = shuffle(a, b);
            let mass = choose(a.len() + b.len(), a.len());
            assert_eq!(p.values().sum::<u64>(), mass);
            assert_eq!(p, enumerate(a, b), "a={a}, b={b}");
            assert_eq!(p, shuffle(b, a));
            pairs += 1;
            histories += mass;
        }
    }
    println!("{pairs} pairs, {histories} labelled interleavings");
    let short = words(3);
    let mut triples = 0;
    for a in &short {
        for b in &short {
            for c in &short {
                assert_eq!(times(shuffle(a, b), c), times(shuffle(b, c), a));
                triples += 1;
            }
        }
    }
    println!("{triples} associativity checks, one corrupted table rejected");
}
