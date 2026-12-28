# Thirteen points and the equality case of the cut bound

For [55t8hy](https://erdosproblemaday.com/submission/55t8hy), the first three sections below give the route to the [submitted inequality at 36 defects](paper.tex#L60-L68). The remaining sections give a proposed strengthening to **38 defects**, with a short extra cut computation. The original bound needs none of that extra computation. Both results here use the same external deletion theorem. Neither improvement changes the application to tetrahedra, where defects are already zero.

## Inputs and reduction

A row is a four-set. A packing of rows has no shared triple. A hole is a triple outside the shadow, and a defect is an absent row containing no hole. The outside deletion input is [Theorem 1 through packing number ten for triples](https://github.com/Javilop/erdos-719-twenty-one/blob/dcefb839b33b163effcc9dcff3b4b9c95b03f050/paper.pdf) ([u3qaa6](https://erdosproblemaday.com/submission/u3qaa6)). Precisely, for link packing size $p\le 10$ we use the existence of a maximum packing whose removal leaves a pair cover of size at most $2p$. This is an input throughout. The later Lean reduction in that submission still has five finite inputs. The present argument can be read conditionally on that deletion statement. The argument below does not invoke the bound through packing number 23 (xc4676) as a separate input. The earlier cut work motivates §3, whose enumeration is given from scratch in [§8](paper.tex#L346-L390). The fourteen-point design in §5 is used after padding the support by **at least one** unused point.

Choose a smallest violating family. Deleting all rows containing any paid triple cannot create a defect, because that triple leaves the shadow. For a point $v$ and a maximum pair-disjoint packing of $p$ triples in its link, a cover of the other link triples by at most $2p$ pairs would cost at most $3p$ faces after adjoining $v$ to these pairs and buying the packed triples themselves. This deletes all rows through $v$. Each remaining row avoids all the packed triples, so every remaining packing extends by $p$. Hence [minimality](paper.tex#L79-L111) rules out this payment. The deletion input gives $p\ge11$, and covering the whole link takes at least $2p+1\ge23$ pairs.

Internal pairs of a bipartition always suffice. At most eleven active points would cost at most twenty pairs. At twelve points a $6+5$ split can internalize any three missing pairs, leaving at most 22 present internal pairs. Hence at most two holes pass through each point, at most eight in total. Even with 38 defects there are at least $495-9\cdot8-38=385$ rows. The design hits any fixed row with probability $1/11$, giving packing number at least 35, whereas the cyclic cover costs 84. This contradicts the strict failure of the inequality. Here the cyclic split on twelve points has sizes $4,4,4$.

## The design and the arithmetic on thirteen points

Write $d$ for the number of holes, $m$ for the packing number and $t_v,W_v$ as in [the cut lemma](paper.tex#L114-L157). Its input is exactly the lower bound 23 on present internal pairs. For $t_v>11$, all eleven-edge subgraphs inherit the cuts. Each needs degree at least nine somewhere. The bound $t_v\le15$ rules out two different such centres, so at most two edges miss the unique centre. Thus $t_v\le13$ and $d\le56$.

The [four-set count](paper.tex#L159-L204) gives

$$
B_d=\max\{715-10d,\ 533-4d,\ \lceil(715+d)/2\rceil\}\le |K(S)|,\qquad
3m<\lfloor112(286-d)/286\rfloor .
$$

For a four-set containing $i$ holes let $w_i$ be the number of its vertices occurring in at least two of these holes, namely $0,0,2,4,4$ for $i=0,1,2,3,4$. Then $1-i+w_i/2$ is the indicator of no holes minus the indicator of four holes. For a short check of [the fourteen-point design](paper.tex#L206-L224), translate each of the 52 triples in the thirteen base quadruples by all seven simultaneous shifts and take the lexicographically least sorted image. The 52 representatives are distinct, in counts $5,21,21,5$ by intersection size with the first half. All orbits have size seven because a nontrivial shift has only cycles of length seven.

If every labelling achieves the average packing size $m=f/11$ in the family, [conditioning on any fixed block](paper.tex#L225-L250) counts $20,40,30,0,1$ blocks by overlap $0,1,2,3,4$. These follow successively from uniqueness at overlap three, the six blocks through each pair and 26 through each point. Conditional probabilities multiplied by 252 are therefore $24,21,28,0,252$, congruent to $24-3i$ modulo five at overlap $i$. Swapping one point with the unused point in the resulting congruence forces every point degree of the family to vanish modulo five. Thus $5\mid 4f=44m$.

Writing $E$ for the defect allowance, we have $|K(S)|\le 11m+E-\mathbf1_{5\nmid m}$. The following check substitutes the largest possible $m$.

```python
for E in (36, 38):
    for d in range(57):
        m = (112*(286-d)//286 - 1)//3
        lower = max(715-10*d, 533-4*d, (716+d)//2)
        upper = 11*m + E - int(m % 5 != 0)
        if lower <= upper:
            print(E, d, m, lower, upper)
            assert lower > 11*(m-1)+E
```

For 36 the survivors are $d=37,38$, both with $m=32$. For 38 we get $d=36,37,38$ with $m=32$ and $d=39,40,41$ with $m=31$.

## The moment argument at 37 and 38 holes

Use [the probabilities and variables of §6](paper.tex#L275-L296). Put $A_v=W_v-4t_v+28\ge0$. If $Q$ counts four-sets with four holes, then the four-set count gives the **identity**

$$
\sum A_v+2Q=2(|K(S)|-533+4d).
$$

At $d=37$ even the larger allowance gives $|K(S)|\le389$, so $\sum A_v\le8$. Each $t_v$ is at least five by the cut table and $\binom{t_v}2\le8t_v-36+A_v$ holds also at five. Thus $L\le428$. Each local wedge count is at least $W_v$, and their sum counts each pair of holes meeting in two points twice. This gives $X\ge\tfrac12\sum W_v\ge40$. At $d=38$ use $L\le684$, $X\ge36$. Then $q<p$ and $p-2q+r>0$ give lower bounds

$$
\mathbb E[Z(Z-1)]-14\mathbb E Z
=2\left[p\binom d2+(q-p)L+(p-2q+r)X\right]-14\cdot112d/286
\ \ge\ 206/2145,\ 397/143
$$

respectively. Hence some labelling has $Z\ge16$, and the cover costs at most $96=3m$. This finishes the submitted case.

## Additional data for the larger allowance

Write $c_{ij}$ for the number of holes containing $i,j$. These are exactly the degrees at the vertices $j$ in the missing graph at $i$. For a hole $ijk$ the corresponding edge in that graph has endpoint degrees $c_{ij},c_{ik}$. In the table, a two-digit code records these degrees in increasing order.

| $t,W$ | Sorted degrees | Edge data needed |
|---|---|---|
| 8,4 | 111111112222 | all positive |
| 9,8 | 001122222222 | one 11, eight 22 |
| 9,9 | 000222222222 or 001112222223 or 111111111333 | degrees suffice |
| 10,15 type A | 000122222234 | one 14, three each 22, 23, 24 |
| 10,15 type B | 011111222225 | five each 12, 25 |
| 10,16 | 000022223333 or 000112222334 | degrees suffice |

The two independent tree enumerations are described at the end. In the body of this extension $W$ counts triples spanning at least two edges of the missing graph, and $t$ counts its edges. Call a point of profile $(9,8)$ regular. At such a point a pair of multiplicity one belongs to a unique hole, in which the other pair at that point also has multiplicity one.

## Thirty-six holes

Here $|K(S)|\le389$. The identity gives $\sum A_v=0$. The cut table permits only eight or nine edges at zero slack. From $\sum t_v=108$ it follows that nine points have $(t,W)=(8,4)$ and four are regular. Call them low and high respectively. The zero pairs at a high point are both to other high points, so the positive pairs among highs form a matching of size two.

Suppose a high pair has multiplicity two. Each endpoint has at least seven multiplicity-two neighbours among the nine lows. Thus some low point and these two highs have all three pair multiplicities two but do not form a hole, since there are at least five common choices. Fix these three points in colour 1 of the cyclic cover. Given that a hole meets them in $u=0,1,2$ points, its conditional probability of selection is respectively $1/2,11/45,3/5$. These follow by choosing the remaining points among ten places of colours $0,1,2$ in counts $5,1,4$. Expanding in $1,u,\binom u2$ gives

$$
\mathbb E[Z\mid\text{three fixed}]=18-\frac{23}{90}\cdot26+\frac{11}{18}\cdot6
>15 .
$$

Again some cover costs at most 96.

Thus both positive high pairs have multiplicity one. Exactly two holes contain two highs and none contains three. Counting the 36 high incidences shows that exactly two holes have no highs. Choose a low point $v$ in a hole with two highs. Both of its pairs to these highs have multiplicity one by regularity. Of the eight holes through $v$, let $j\ge1$ contain two highs and $k$ none. They have $8+j-k$ high incidences in total. Yet the four high pair multiplicities at $v$ sum to at most six. Hence $k\ge3$, impossible.

## Thirty-nine holes

Write $K=|K(S)|$ and $A_i=W_i-4t_i+28$. Here $d=39$, $m=31$ and $377\le K\le378$. The family size $f$ lies in $\{339,340\}$. Since $\sum A_i\le2$, no $t_i$ exceeds nine. As $\sum t_i=117$, all thirteen values equal nine. Write $f_i,f_{ij}$ for the numbers of rows through a point and through a pair. Put

$$
Y=\sum_{i<j}c_{ij}f_{ij},\qquad
L=\sum_i\binom{t_i}{2}=468,\qquad
X=\sum_{i<j}\binom{c_{ij}}{2}.
$$

Add the unused point $*$ in the fourteen-point design. For each hole $H$, condition a uniform relabelling on $H\cup\{*\}$ being a block. A row meets that block in $i=0,1,2$ points, since it avoids $*$ and cannot contain a hole. By §5 its conditional probability of being a block, multiplied by 252, equals $24,21,28$ respectively, or $24-3i+10\binom i2$. Every relabelling hits at most $m$ rows. Hence

$$
24 f-3\sum_{i\in H}f_i+10\sum_{\{i,j\}\subset H}f_{ij}\le252m.
$$

On summing over the holes, the middle sum before its coefficient is $9\sum_i f_i=36f$. Thus

$$
10Y\le39(252\cdot31-24f)+108f.
$$

Conversely $Y$ counts pairs of a hole and a row meeting in exactly two points. For each hole $H$ there are $3\binom{10}2=135$ candidate four-sets. If such a set contains a hole $H'$, then $H'\ne H$. For fixed ordered holes $H,H'$ the number of ways to complete $H'$ to a four-set meeting $H$ in two points is $0,2,9$ according as the holes share zero, one or two points. In the last case the fourth point must lie outside their four-point union. The number of unordered pairs of holes sharing exactly one point is $L-2X$, and the number sharing two is $X$. Hence losses from candidates containing a hole are at most $4(L-2X)+18X=4L+10X$, allowing repeated exclusions. A defect $B$ contains no hole and excludes precisely $P_B=\sum_{\{i,j\}\subset B}c_{ij}$ candidates. Therefore

$$
Y\ge135\cdot39-4L-10X-38\max_{|B|=4}P_B.
$$

The graph of missing link pairs at $i$ has degrees $c_{ij}$. Its number of wedges is $\sum_{j\ne i}\binom{c_{ij}}2$, so the sum of those counts is $2X$. By the additional cut table a regular point of type $(9,8)$ contributes eight wedges and has maximum degree two.

* If $f=339$, we have $K=377$, so every point is regular. Hence $X=52$ and $P_B\le12$.
* If $f=340$, there are at most two nonregular points. With just one, each pair touches a regular point, so the exceptional graph has degrees at most two and at most nine wedges. With two, both are of type $(9,9)$. Every listed degree sequence for this type has exactly nine wedges and maximum degree at most three. Only the pair between the exceptional points can have multiplicity above two. Thus in all cases $X\le53$ and $P_B\le13$.

| $f$ | Lower bound for $Y$ | Upper bound for $10Y$ | Contradiction margin |
| --- | ---: | ---: | ---: |
| 339 | 2417 | 23976 | 194 |
| 340 | 2369 | 23148 | 542 |

Both alternatives are impossible. This argument needs only the degree sequences at $(9,8)$ and $(9,9)$ in addition to the submitted cut bounds. It uses no restrictions on edge types at exceptional points.

## Forty holes

For $d=40$ we have $\sum A_v\le10$. Each $t_v\le10$ by the cut table, since even at $t_v=13$ we would have $A_v\ge12$. There are exactly three tens and ten nines, by $\sum t_v=120$ and the cost of three per ten. This leaves at most one unit of slack. A ten with four degree-three vertices and no higher degree would consume that unit and require four nonregular neighbours, impossible. Every ten therefore has exactly one neighbour with multiplicity at least four. A nine has none, since its remaining budget allows only $(9,8)$ or $(9,9)$. Such pairs would match the three tens perfectly.

## Forty-one holes

Now $\sum A_v\le18$ and $\sum t_v=123$. The linear bound $W_v\ge7t_v-55$ implies $A_v\ge3(t_v-9)$. Equality is required everywhere. The cut table rules out eleven and twelve edges, since $36>7t_v-55$ there. At thirteen edges equality needs a separate check given below. Once that case is removed there are six tens, called high, and seven regular points.

To exclude $t_v=13$, every eleven-edge subgraph needs degree at least nine. At most two edges miss the unique high-degree centre as above, so the centre has all eleven possible neighbours. Each triple consisting of the centre and two neighbours already contributes to $W_v$, giving at least 55.

For any four high points $B$, put $P=\sum_{\{i,j\}\subset B}c_{ij}$ and let $b$ count holes inside $B$. Condition on $B$ being precisely colour 1. The conditional selection probabilities at intersection sizes $0,1,2,3$ are $9/14,1/6,5/9,1$. Multiplying by 126 gives $81-60u+109\binom u2-102\binom u3$. Since any $Z\ge19$ suffices for $m=31$,

$$
81\cdot41-60\cdot40+109(P-b)+7b\le126\cdot18,\qquad P-b\le12.
$$

Also $b\le2$. Three holes would give a triangle in a high point's missing graph, whose wedge count from either profile is already exactly $W=15$.

The B points pair off by multiplicity five. The A points support alternating cycles of multiplicities four and three, since each has precisely one of each and regular points have neither. A cycle of four is impossible. It gives $P\ge14$, and any hole there raises this by at least one through a diagonal. Thus either all six high points are B or all six form one A cycle.

* Take two B pairs. Any hole in these four points must use a pair of multiplicity five, so its other two pairs have multiplicity two by the edge code `25`. A single such hole gives $P\ge14$, and two give $P\ge16$ since at least three different cross pairs are used. Thus there are none. The four cross pairs sum to at most two. Each B point has just one zero, so that zero must go to the other pair. This cannot hold for both choices of other pair.
* In the A cycle take four consecutive points with successive multiplicities $4,3,4$. Any hole there uses at least one cycle edge and cannot use two by the absence of `34` in the table. The other two pairs contribute at least three since the third point has only one pair of multiplicity one. For two holes at least three different off-cycle pairs are used, contributing at least four in total. Either outcome violates $P-b\le12$. Thus all three off-cycle pairs in that window sum to at most one. The three such windows each contain two distance-two pairs and a diameter, together covering the nine off-cycle pairs. Hence every off-cycle pair has multiplicity at most one. No hole can consist of three highs. Two cycle edges in it would require `34`, and otherwise some point would have two pairs of multiplicity one.
* At each high point its four holes through the multiplicity-four partner and three through the multiplicity-three partner therefore use regular third points. By the table its unique multiplicity-one neighbour occurs on an edge of type `14`, giving a hole with one regular point and the two partners. At that regular point both multiplicities are one. Thus the three multiplicity-four pairs consume the unique edges of type `11` at three different regular points. The other four regular points must partition into triples using their edges of type `11`, again impossible.

## Replaying the additional table

Use Python 3.10 or later from the repository root.

```sh
python3 -EB -O checks/profiles38.py
```

[The first enumeration](checks/profiles38.py) retains the sorted degrees and the degrees at the two ends of each edge in addition to the data in [the original computation](checks/cuts.py). Every connected graph occurs as a tree with extra edges up to labelling. A triple crossing components contains at most one edge, so costs add. For each cut size the maximal internal edge count of a union is the maximum of the sums for all compatible splits. The internal count of the whole graph cannot be below that of any partial union at any fixed cut extended to the full vertex set. Truncating at ten edges and cost sixteen and testing each cut against the least allowed cap over its extensions therefore preserve every required row. A vertex of degree at least seven forces at least 21 triples with two edges. In the retained profiles single digits thus encode degrees unambiguously.

[The second implementation](checks/centred.py) generates rooted trees as sorted multisets of smaller rooted trees. A free tree is either a singleton, has a unique centre with two longest branches of equal height, or splits at its central edge into rooted trees of the same height. Add the remaining edges in all ways. For each graph count triples directly, then compute cuts by adding one vertex at a time. A move of vertex $v$ into a set changes the crossing count by its degree less twice its number of neighbours already in that set. Complementation covers the cuts not enumerated explicitly. Component profiles are then combined by the same definition, implemented separately.

The program compares **all** degree and edge rows at the five listed pairs of parameters, including the edge types unused in the proof. It also checks the two contradiction margins at 39 holes. The original command for [arithmetic.py](checks/arithmetic.py) now checks the same additional table silently so the old numerical transcript remains comparable. The checks do not establish the external deletion theorem.
