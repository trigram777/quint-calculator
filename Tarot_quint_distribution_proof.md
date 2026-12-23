# Mathematical Proof of the Tarot Quint Probability Distribution Problem

This document presents a formal analysis of why standard modulo-$22$ quint reduction produces spread-size-dependent skew in a $78$-card Tarot deck, and proves how **Ordered Lehmer-Rank Reduction** resolves the distortion—achieving mathematically exact $1/21$ uniformity over the $21$ numbered Major Arcana for every multi-card spread ($2 \le k \le 78$).

---

## 1. The Without-Replacement Sum Model

Let $\mathcal{D}$ be a standard $78$-card Tarot deck, and let $v: \mathcal{D} \to \mathbb{Z}_{22}$ assign a numerical value modulo $22$ to each card. When $k$ cards ($1 \le k \le 78$) are drawn uniformly at random **without replacement**, the unordered spread $A \subset \mathcal{D}$ (with $\vert A \vert = k$) is drawn uniformly from all $\binom{78}{k}$ subsets of size $k$.

The standard modulo-$22$ quint card is defined as:

$$
Q_k(A) = \left( \sum_{c \in A} v(c) \right) \bmod 22
$$

### 1.1 Face-Value Multiplicity Skew

In standard Tarot numerology, the $22$ Major Arcana take values $0$ through $21$, while the $56$ Minor Arcana ($4$ suits of $14$ cards) overlap heavily on low residues:

* **Courts $= 0$ convention:** $v$ maps $17$ cards to $0$ (The Fool plus $16$ Court cards), $5$ cards each to $\{1, \dots, 10\}$, and $1$ card each to $\{11, \dots, 21\}$. At $k = 1$, the maximum-to-minimum probability ratio is $17:1$ ($21.79\%$ vs. $1.28\%$).
* **Courts $= 11\text{--}14$ convention:** $v$ maps $5$ cards each to $\{1, \dots, 14\}$ and $1$ card each to $\{0, 15, \dots, 21\}$. At $k = 1$, the maximum-to-minimum ratio is $5:1$ ($6.41\%$ vs. $1.28\%$).

### 1.2 Complementary Symmetry and Full-Deck Collapse

Let $V_{\text{total}} = \left(\sum_{c \in \mathcal{D}} v(c)\right) \bmod 22$ be the fixed modulo-$22$ sum of the entire $78$-card deck.

**Theorem 1 (Spread-Size Symmetry).** *For any card valuation* $v: \mathcal{D} \to \mathbb{Z}_{22}$ *and any spread size* $k \in \{1, \dots, 77\}$*, the probability distribution of* $Q_k$ *is a reflected and shifted copy of the distribution of* $Q_{78 - k}$*:*

$$
P(Q_k = x) = P\big(Q_{78 - k} = (V_{\text{total}} - x) \bmod 22\big) \quad \forall x \in \mathbb{Z}_{22}
$$

**Proof.** The map $A \mapsto \mathcal{D} \setminus A$ is a bijection between subsets of size $k$ and subsets of size $78 - k$. Because every subset of a given size is equally likely:

$$
\sum_{c \in A} v(c) + \sum_{c \in \mathcal{D} \setminus A} v(c) \equiv V_{\text{total}} \pmod{22}
$$

Thus $Q_k(A) = x$ if and only if $Q_{78 - k}(\mathcal{D} \setminus A) = (V_{\text{total}} - x) \bmod 22$. Taking probabilities over the uniform subset distributions yields the identity. $\blacksquare$

**Corollary 1.1 (Full-Deck Collapse).** *At* $k = 78$*,* $A = \mathcal{D}$ *is unique, so* $P(Q_{78} = V_{\text{total}}) = 1$ *and* $P(Q_{78} = x) = 0$ *for all* $x \neq V_{\text{total}}$*.*

Because of Theorem 1, **no unordered sum modulo $22$**—regardless of how values are assigned to cards—can remain flat across all spread sizes: any skew present at small $k$ re-emerges in mirror image as $k \to 78$, and the distribution always degenerates to a single deterministic card at $k = 78$.

---

## 2. Ordered Lehmer-Rank Reduction (Exact $1/21$ for All $2 \le k \le 78$)

The quint names a card by its number, and The Fool has none: its $0$ (or $22$) is a convention imposed on it. The even quint therefore ranges over the $21$ numbered Major Arcana, I through XXI, and is never The Fool. The Fool stays in the deck and is drawn like any other card; it counts in the ranks below, but it is never the result.

In practice, Tarot spreads are drawn into **ordered positions** (Position $1$, Position $2$, $\dots$, Position $k$). The sample space of ordered $k$-card spreads has cardinality equal to the falling factorial:

$$
P(78, k) = \frac{78!}{(78 - k)!} = 78 \times 77 \times 76 \times \dots \times (78 - k + 1)
$$

Because $78 = 2 \times 3 \times 13$ and $77 = 7 \times 11$, their product is $78 \times 77 = 6,006 = 21 \times 286$. Therefore, $21 \mid P(78, k)$ for **every** $k \in \{2, 3, \dots, 78\}$, making exact $1/21$ uniformity achievable without rejection sampling.

### 2.1 Construction

1. Fix a canonical ordering of the deck, assigning every card a unique ID $u(c) \in \{0, 1, \dots, 77\}$.
2. As cards $c_1, c_2, \dots, c_k$ are drawn in order, compute each card's **Lehmer rank** $r_i \in \{0, 1, \dots, 78 - i\}$: its $0$-based index among the $78 - i + 1$ cards remaining in the deck immediately before draw $i$:
   $$
   r_i = u(c_i) - \vert \{ j < i : u(c_j) < u(c_i) \} \vert
   $$
3. Compute the quint card, the numbered Major Arcanum
   $$
   Q^{\text{Lehmer}}_k = \left( \left( 7 r_1 + \sum_{i=2}^{k} r_i \right) \bmod 21 \right) + 1 \in \{1, 2, \dots, 21\}
   $$

### 2.2 Proof of Exact $1/21$ Uniformity

**Lemma 1 (Independence of Lehmer Ranks).** *Under a uniform random shuffle of the $78$-card deck, the Lehmer ranks* $r_1, r_2, \dots, r_k$ *are mutually independent random variables with* $r_i \sim \text{Uniform}\{0, 1, \dots, 78 - i\}$*.*

**Proof.** The map $(c_1, \dots, c_k) \mapsto (r_1, \dots, r_k)$ is a bijection between the $P(78, k)$ ordered $k$-card spreads and the Cartesian product $\prod_{i=1}^{k} \{0, 1, \dots, 78 - i\}$. A uniform distribution on a finite Cartesian product is the product of the uniform marginal distributions on each coordinate, so $r_1, \dots, r_k$ are mutually independent and uniform. $\blacksquare$

**Theorem 2 (Exact Spread-Size-Invariant Uniformity).** *For every spread size* $k \in \{2, 3, \dots, 78\}$*,* $Q^{\text{Lehmer}}_k$ *is strictly uniformly distributed over the $21$ numbered Major Arcana:*

$$
P\left(Q^{\text{Lehmer}}_k = x\right) = \frac{1}{21} \quad \forall x \in \{1, 2, \dots, 21\}
$$

**Proof.** It suffices to show that $\left(7 r_1 + \sum_{i=2}^{k} r_i\right) \bmod 21$ is uniform over $\mathbb{Z}_{21}$. Define the two-card base sum $S_2 = (7 r_1 + r_2) \bmod 21$.

1. **Distribution of $7 r_1 \bmod 21$:** By Lemma 1, $r_1 \sim \text{Uniform}\{0, \dots, 77\}$. The residue $7 r_1 \bmod 21$ depends only on $r_1 \bmod 3$: it is $0$, $7$ or $14$. Since $78 = 3 \times 26$, each residue of $r_1$ modulo $3$ occurs for $26$ outcomes:
   $$
   P(7 r_1 \equiv 0) = P(7 r_1 \equiv 7) = P(7 r_1 \equiv 14) = \frac{1}{3} \pmod{21}
   $$

2. **Distribution of $r_2 \bmod 21$:** By Lemma 1, $r_2 \sim \text{Uniform}\{0, \dots, 76\}$. Since $77 = 3 \times 21 + 14$, reducing $r_2$ modulo $21$ gives:
   $$
   P(r_2 \equiv y \pmod{21}) = \begin{cases} 4/77 & \text{if } y \in \{0, 1, \dots, 13\} \\ 3/77 & \text{if } y \in \{14, 15, \dots, 20\} \end{cases}
   $$

3. **Exact uniformity of $S_2$:** By independence of $r_1$ and $r_2$, for any $x \in \mathbb{Z}_{21}$:
   $$
   P(S_2 = x) = \frac{1}{3} \Big( P(r_2 \equiv x) + P(r_2 \equiv x - 7) + P(r_2 \equiv x - 14) \Big) \pmod{21}
   $$
   For every $x \in \mathbb{Z}_{21}$, the residues $x$, $x - 7$ and $x - 14$ modulo $21$ are the three residues congruent to $x$ modulo $7$, and they lie one in each third of $\mathbb{Z}_{21}$ ($\{0, \dots, 6\}$, $\{7, \dots, 13\}$ and $\{14, \dots, 20\}$). Thus two of the probabilities equal $4/77$ and the third equals $3/77$:
   $$
   P(S_2 = x) = \frac{1}{3}\left(\frac{4}{77} + \frac{4}{77} + \frac{3}{77}\right) = \frac{11}{231} = \frac{1}{21}
   $$

4. **Extension to any $k \in \{3, \dots, 78\}$:** Let $T_k = \left(\sum_{i=3}^{k} r_i\right) \bmod 21$. By Lemma 1, $T_k$ is independent of $(r_1, r_2)$ and therefore independent of $S_2$. For any $x \in \mathbb{Z}_{21}$:
   $$
   P\left((S_2 + T_k) \bmod 21 = x\right) = \sum_{t=0}^{20} P(T_k = t) \, P\big(S_2 = (x - t) \bmod 21\big) = \sum_{t=0}^{20} P(T_k = t) \cdot \frac{1}{21} = \frac{1}{21}
   $$

Note that even at $k = 78$ (a full-deck Grand Tableau), every card's order still varies across $78!$ permutations, so $Q^{\text{Lehmer}}_{78}$ remains strictly uniform at $1/21$ instead of collapsing. $\blacksquare$

---

## 3. The Single-Card Exception ($k = 1$)

**Theorem 3 (Impossibility for $k = 1$).** *No deterministic function of a single drawn Tarot card—even when accounting for upright and reversed orientations—can produce a strictly uniform distribution over the $21$ numbered Major Arcana.*

**Proof.** For $k = 1$, the sample space has cardinality $78$ (upright only) or $78 \times 2 = 156$ (with equiprobable reversals). Exact uniformity over $21$ outcomes requires $21$ to divide the sample space size. However:

$$
78 = 2 \times 3 \times 13, \qquad 156 = 2^2 \times 3 \times 13
$$

Neither integer is divisible by the prime factor $7$ ($7 \nmid 78$ and $7 \nmid 156$), so no equal $21$-way partition exists. $\blacksquare$

**Practical resolution for $k = 1$:** To achieve exact $1/21$ on a single-card draw, either draw a second card and apply Theorem 2, or use **rejection sampling** on the IDs $u(c) \in \{0, \dots, 77\}$: accept $u(c) \in \{0, \dots, 62\}$ (since $63 = 3 \times 21$), taking the Major numbered $(u(c) \bmod 21) + 1$, and redraw if $u(c) \ge 63$ (a $15/78 \approx 19.23\%$ redraw rate).
