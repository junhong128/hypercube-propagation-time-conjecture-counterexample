# Seventeen Simultaneous Zero Forcing Rounds on the Six-Cube

I found a minimum zero forcing set of the 6-dimensional hypercube whose simultaneous forcing process takes **17 rounds**. The proposed maximum in [Brimkov, Cameron and Grubbs, arXiv:2507.10826v1, §4, Conjecture 4.4, p.12](https://arxiv.org/pdf/2507.10826v1#page=12) is $2^{6-2}=16$. This addresses the conjecture's maximum-time equality only. It leaves the exact maximum and the full-interval question undecided.

## Statement and target

The original manuscript is *On the forts and related parameters of the hypercube graph*, submitted 14 July 2025. [The arXiv record](https://arxiv.org/abs/2507.10826) displayed only v1 at consultation. No refereed version was established in the available search.

Use the authors' standard zero forcing on finite simple undirected graphs, as in [§2.2, pp.3–4](https://arxiv.org/pdf/2507.10826v1#page=4). Initially the vertices of $S$ are gray and the rest white. In a round a gray vertex may color its unique white neighbor gray. Apply all available independent changes simultaneously, using the colors at the beginning of the round. Multiple possible forces on the same target produce one color change. A successful set colors the whole graph. The minimum size of such a set is $Z(G)$. Over sets of that size that succeed, the least and greatest numbers of rounds needed are $\operatorname{pt}(G)$ and $\operatorname{PT}(G)$.

The conjecture asserts for every $d\ge2$ that $\operatorname{pt}(Q_d)=1$, $\operatorname{PT}(Q_d)=2^{d-2}$, and every integer between the actual extrema is attained. A dimension with a successful set of minimum cardinality needing strictly more than $2^{d-2}$ rounds suffices to negate this conjunction.

## Witness and time certificate

Use six-bit words for the vertices $0,\ldots,63$, with leading zeros. Neighbors differ in exactly one bit. The initial set consists of the following 32 vertices.

~~~
 0  2  3  4  6  7  8  9
10 16 18 19 21 23 24 27
29 31 35 37 38 39 42 43
45 49 50 53 54 58 59 62
~~~

The bit mask with bit $v$ set for $v\in S$ is 0x4c662ce8a9ad07dd. The following table gives the first gray round $t(v)$ of vertex $v$, indexed by the sum of the row and column labels.

~~~
        +0 +1 +2 +3 +4 +5 +6 +7
   0     0  3  0  0  0  6  0  0
   8     0  0  0  4  8  7 15  5
  16     0 13  0  0 12  0 15  0
  24     0 14 15  0 17  0 16  0
  32     2 12  1  0 11  0  0  0
  40     9 13  0  0 16  0 10 14
  48    13  0  0 13 16  0  0 14
  56    16 14  0  0 17 16  0 15
~~~

Here is the full round-by-round check. Each pair $u>v$ denotes the force from $u$ to $v$. Each row lists every gray vertex with one white neighbor and its target, before any changes in that row.

~~~
 1  2>34
 2  34>32
 3  0>1
 4  3>11
 5  11>15
 6  7>5
 7  5>13
 8  13>12
 9  8>40
10  42>46
11  38>36
12  4>20 37>33
13  1>17 21>17 32>48 33>41 35>51
14  9>25 17>25 41>57 43>47 49>57 51>55
15  15>14 23>22 27>26 47>63 55>63 59>63
16  14>30 22>30 26>30 31>30 46>44 54>52 58>56 63>61
17  12>28 20>28 24>28 29>28 30>28 44>60 52>60 56>60 61>60 62>60
~~~

A short local check that rules out an earlier completion is available from the table alone. For each of the 32 positive entries, compute
$$
1+\min_{u\sim v}\max_{w\in N[u]\setminus\{v\}} t(w).
$$
This equals the displayed $t(v)$ in each case. To see why that verifies all rounds, assume by induction that exactly the entries at most $r-1$ are gray after round $r-1$. For a remaining white vertex $v$, a force from $u$ is then possible precisely when every member of $N[u]\setminus\{v\}$ has entry at most $r-1$. The local check gives exactly the new entries $r$, proving the induction. For instance the neighbors of 28 are 12, 20, 24, 29, 30, 60. In this order the six maxima are $16,16,16,16,16,17$, so the earliest change at 28 occurs in round 17. The last two vertices are 28 and 60.

## Minimal cardinality

Let $A$ be the adjacency matrix of $Q_6$ over the field with two elements. The entry of $A^2$ at vertices $x,y$ counts length-two walks modulo two. There are six such walks for $x=y$, two when the Hamming distance is two, and zero in all other cases. Hence $A^2=0$. As $\operatorname{im} A\subseteq\ker A$, rank-nullity gives $\dim\ker A\ge32$.

For every zero forcing set $B$, restriction of $\ker A$ to its coordinates in $B$ is injective. Indeed, if a kernel vector vanishes there, the row at any gray vertex forcing a unique white neighbor makes that neighbor's coordinate zero as well. Induction through the forces gives the zero vector. Thus $|B|\ge32$. The displayed set has exactly 32 vertices and succeeds, proving that it has minimum cardinality.

Consequently this witness would give $\operatorname{PT}(Q_6)\ge17>16$, sufficient for the claimed negation. No enumeration of all minimum sets in dimension six is needed.

[Cameron and Pulaj, arXiv:2508.07293v1, §2.2 Conjecture 2.1](https://arxiv.org/pdf/2508.07293v1#page=4) restated this conjecture, citing [7, Conjecture 4.4]. Their [§8.3 Table 7, p.22](https://arxiv.org/pdf/2508.07293v1#page=22) reports full ranges 1 through 1, 2, 4, 8 in dimensions 2, 3, 4, 5 respectively. Their [bibliography, p.24, entry 7](https://arxiv.org/pdf/2508.07293v1#page=24) identifies Brimkov, Cameron and Grubbs, the target title and arXiv:2507.10826. This paper shares a coauthor with the original. A separate paper, [arXiv:2606.04856, p.3](https://arxiv.org/pdf/2606.04856#page=3), mentions the work for open packing and lists the same manuscript as [12] on [p.20](https://arxiv.org/pdf/2606.04856#page=20).

## A local extremality test

The check also tests all $32^2=1024$ ways to exchange a single member for one nonmember. The greatest propagation time among successful sets in this neighborhood is 17. Thus this witness is a local maximum for single exchanges. The check gives no global upper bound.
