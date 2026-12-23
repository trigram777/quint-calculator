## 4. Digit-Sum Reduction: the Quint as Readers Reckon It

*Additions to Chris Coleman's proof (§1–3), drafted by Claude and approved by Chris Coleman. Every figure is an exact count over every spread, made and checked by the reference engine (§6).*

Section 1 reduces the sum modulo $22$. Most readers do not: in Wirth's tirage en croix and Jodorowsky's sum, a total too large to name a Major is replaced by the sum of its digits, repeated until it names one. Where Le Mat counts $22$, that is until the total is at most $22$, and $22$ is Le Mat; where Le Mat counts $0$, it is until the total is at most $21$, so that $22$ reduces to $4$, L'Empereur. Write $c$ for that ceiling ($22$ or $21$) and $\rho$ for the reduction:

$$
\rho(n) = \begin{cases} n & \text{if } n \le c \\ \rho\big(s(n)\big) & \text{if } n > c \end{cases}
$$

where $s(n)$ is the sum of the decimal digits of $n$; a result of $0$ (a total of $0$) or $22$ is Le Mat. The digit-sum quint is $D_k(A) = \rho\left(\sum_{c \in A} v(c)\right)$. Unlike reduction modulo $22$, $\rho$ is not a group homomorphism: $\rho(a + b)$ is not determined by $\rho(a)$ and $\rho(b)$, so Theorem 1's mirror symmetry is lost. Reversals change no total, so no count here depends on them.

Throughout, a spread is drawn without replacement either from the $22$ Majors alone, valued $0$–$21$ (Le Mat $0$) or $1$–$22$ (Le Mat $22$), or from the full deck under the valuations of §1.1.

### 4.1 Cards That Can Never Be the Quint

**Theorem 4 (Le Bateleur and La Papesse).** *For a spread of $k$ distinct Majors, the digit-sum quint is never $1$ (Le Bateleur) or $2$ (La Papesse) when $3 \le k \le 5$ with Le Mat $= 0$, or when $2 \le k \le 4$ with Le Mat $= 22$. With Le Mat $= 22$ and $k = 5$ it is never La Papesse.* With Le Mat $= 0$ it is never Le Mat either (Theorem 5), so three to five Majors can give none of the first three.

**Proof.** $\rho(n) \in \{1, 2\}$ requires $n \in \{1, 2\}$, or $n > 22$ with a digit sum chain ending in $1$ or $2$. The only numbers below $100$ whose digit sum is $1$ or $2$ are $1$, $2$, $10$, $11$ and $20$, none of which exceeds $c$; so below $100$, $\rho(n) \in \{1, 2\}$ only for $n \in \{1, 2\}$. The smallest total of $k$ distinct Majors is $0 + 1 + \dots + (k-1) = \binom{k}{2}$ with Le Mat $= 0$, which is at least $3$ for $k \ge 3$; with Le Mat $= 22$ it is $\binom{k+1}{2} \ge 3$ for $k \ge 2$. The largest total of five Majors is $21 + 20 + 19 + 18 + 17 = 95 < 100$ with Le Mat $= 0$, and of four is $22 + 21 + 20 + 19 = 82$ with Le Mat $= 22$. With Le Mat $= 22$ and $k = 5$ the largest total is exactly $100$, whose digit sum is $1$, but $101$ and $110$ are out of reach, so $2$ still cannot occur. $\blacksquare$

The same holds over the full deck with courts $11$–$14$ and Le Mat $= 22$ at $k = 3$ (the engine's count). With courts $= 0$ it does not: two courts and an As total $1$.

**Theorem 5 (Le Mat, and large spreads of Majors).** *With Le Mat $= 0$, a spread of $2$ or more Majors never has Le Mat as its digit-sum quint; one of $8$ or more never has Le Monde, one of $7$ or more never Le Jugement, and one of $7$ to $13$ never Le Soleil. With Le Mat $= 22$: never Le Mat or Le Monde from $7$, never Le Jugement from $6$, and never Le Soleil for $6 \le k \le 12$.*

**Proof.** The digit sum of a positive number is positive, so $\rho(n) = 0$ only for $n = 0$, which with Le Mat $= 0$ is Le Mat drawn alone; and $\rho(n) = 22$ only for $n = 22$ with $c = 22$. No total of Majors exceeds $\sum_{i=1}^{22} i = 253$, and every number up to $253$ has a digit sum of at most $19$ (attained only by $199$). So $\rho(n) \in \{20, 21, 22\}$ requires $n \in \{20, 21, 22\}$ itself, and $\rho(n) = 19$ requires $n = 19$ or $n = 199$. The smallest total of $k$ Majors, $\binom{k}{2}$ (Le Mat $= 0$) or $\binom{k+1}{2}$ (Le Mat $= 22$), exceeds $21$ from $k = 8$ (resp. $7$) and exceeds $20$ from $k = 7$ (resp. $6$). The largest total of $k$ Majors is below $199$ up to $k = 13$ (resp. $12$): $21 + 20 + \dots + 9 = 195$ and $22 + 21 + \dots + 11 = 198$. $\blacksquare$

A ten-card spread of Majors, then, can never give Le Mat, Le Soleil, Le Jugement or Le Monde.

### 4.2 How Uneven the Digit-Sum Quint Is

At $k = 3$, Le Mat $= 0$, the digit-sum quint over the Majors is Le Pape or L'Amoureux each with probability exactly $1/10$, against $1/21$ for the even quint of §2; Tempérance comes up $17/1540 \approx 1.10\%$ of the time. At four and five cards the peak moves to the $7$–$11$ range at about $11\%$, while the rarest possible quint falls to $0.31\%$ and $0.068\%$ (Le Mat $= 22$: $0.15\%$ and $0.0038\%$).

To compare whole distributions, take the **unevenness** of a quint $Q$ to be its total variation distance from the even quint of §2, which gives each numbered Major $1$ time in $21$ and Le Mat never:

$$
U(Q) = \frac{1}{2} \left( P(Q = 0) + \sum_{x=1}^{21} \left| P(Q = x) - \frac{1}{21} \right| \right)
$$

the share of spreads whose quint would have to change for every numbered Major to come up $1$ time in $21$.

| cards | Majors, Le Mat 0, digits | Majors, Le Mat 22, digits | 78, courts 0, Le Mat 0, digits | 78, courts 11–14, Le Mat 22, digits | 78, courts 0, mod 22 |
|---|---|---|---|---|---|
| 1 | 4.5% | 4.5% | 38.3% | 24.4% | 38.3% |
| 2 | 19.9% | 25.1% | 18.6% | 15.3% | 14.5% |
| 3 | 37.9% | 41.8% | 16.0% | 27.7% | 6.8% |
| 4 | 44.9% | 46.4% | 22.1% | 42.6% | 4.7% |
| 5 | 45.8% | 46.1% | 30.8% | 46.6% | 4.6% |
| 7 | 42.8% | 39.1% | 41.9% | 46.0% | 4.6% |
| 10 | 22.5% | 34.8% | 42.9% | 33.0% | 4.5% |
| 15 | 44.7% | 43.1% | 30.4% | 39.5% | 4.5% |
| 21 | 48.1% | 52.6% | 33.2% | 32.8% | 4.5% |
| 30 | | | 34.2% | 37.5% | 4.5% |
| 50 | | | 26.7% | 36.7% | 4.5% |
| 77 | | | 53.3% | 52.4% | 34.8% |

A single Major is $4.5\%$ uneven only because Le Mat comes up $1$ time in $22$.

**Observation (no damping).** *Under every valuation of §1.1 and this section, and at every spread size $2 \le k \le n - 1$, the digit-sum quint's unevenness exceeds $12\%$.* Reduction modulo $22$ over the full deck is within $5\%$ for every $4 \le k \le 74$, but never within $4.4\%$: it gives Le Mat about $1$ time in $22$, which the even quint never does. The digit-sum quint has no Theorem 1 to bound it: its skew is not a small-spread effect that more cards wash out, but a property of $\rho$ itself, which maps the totals readers meet onto the low and middle Majors.

---

## 5. The Lehmer-Rank Quint over the Majors Alone

Some readers draw only from the $22$ Majors. The construction of §2.1 carries over unchanged, weight $7$ included, with the Majors' canonical IDs $0$–$21$.

**Theorem 6 (The Lehmer-rank quint over the Majors).** *For a spread of $k$ Majors drawn in order from the $22$, $2 \le k \le 22$, the quint $\left(\left(7 r_1 + \sum_{i=2}^{k} r_i\right) \bmod 21\right) + 1$ is exactly uniform over the $21$ numbered Majors. No function of a single Major is.*

**Proof.** By Lemma 1 over a deck of $22$, $r_2 \sim \text{Uniform}\{0, \dots, 20\}$, which has exactly $21$ values, so $r_2 \bmod 21$ is already uniform; it is independent of $7 r_1 + \sum_{i \ge 3} r_i$, and the argument of Theorem 2, step 4, applies with $S_2$ replaced by $r_2$. A single Major has $22$ equally likely outcomes ($44$ with reversals), and $21$ divides neither. $\blacksquare$

The weight $7$ is needed only over the full deck, but it does no harm over the Majors, and one weight for both has a consequence: the Majors come first in the canonical order, so a spread of Majors has the same Lehmer ranks, and so the same quint, whether it was drawn from the $22$ Majors or from all $78$. The quint is a function of the spread in the order drawn alone, exactly even under either draw.

---

## 6. How the Counts Were Made

Every probability in this document is an exact fraction, from a count of every spread. The reference engine (`engine/` in the source) builds, for each valuation, the number of $k$-card subsets with each total, by taking the cards of equal value $t$ at a time in $\binom{m}{t}$ ways; it reduces each total and adds the counts. The Lehmer-rank counts follow Lemma 1. Its tests check these tables against brute-force enumeration of every spread wherever that is feasible (all spreads of up to six Majors and of $17$ or more, and of up to three cards and $76$ or more from the full deck), Lemma 1 by enumerating every ordered spread of up to three cards, and each theorem and figure above, the table included, over every size.
