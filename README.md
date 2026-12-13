# Reversible encodings for restricted Arndt compositions

An Arndt composition is a sequence of positive integers in which each odd-indexed part exceeds its successor whenever that successor exists. Nadji, Ahmia, Checa and Ramírez relate three restrictions of this class to known counting sequences and ask for explicit bijections. An inverse pinpoints which composition gives each target object, including the weight offsets and endpoint conventions that an equality of counts leaves implicit. Their palindrome problems give a complementary test of the same idea. A proposed correspondence requires the two classes to have equal counts in every grade. [Original paper, Problems 3, 8, 11 and 16](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf)

- [Seven-part palindromes](palindromes.md) gives a formula and the corrected count at weight 16.
- [Problem 16](problem-16.md) gives partition bijections for the lengths three and five mentioned immediately before the problem. For the two walk sequences named in the question, it proves a counting obstruction under half-weight indexing and every fixed shift.
- [Problem 3](#1-problem-3-tilings-with-tiles-of-length-two-and-three) writes the paper's own recursive map directly in tiles of lengths two and three, and proves the requested binomial count by separating target tilings according to their number of tiles.
- [Problem 8](#2-problem-8-walks-on-a-three-vertex-path) translates the published permutation $V$ into a path-walk encoding for odd-part compositions, with an explicit endpoint conversion for positive even weights.
- [Problem 11](#3-problem-11-parity-pairs-and-durfee-squares) gives inverse maps for three-part compositions to opposite-parity pairs and four-part compositions to partitions with a Durfee square of side two.
- [Reproduce the checks](#4-reproduce-the-checks), including the omitted row in the original Table 1.

## 1. Problem 3. Tilings with tiles of length two and three

Let $A(n)$ be the set of ordered compositions of $n$ with parts in $\{1,2,3\}$ in which each odd-indexed part exceeds its successor, if present. Include the empty composition at $n=0$. Every composition splits uniquely into descending pairs and one optional final part. Encode the pairs in order. Then append exactly one ending according to the table. Digits in the output stand for individual tiles of length 2 or 3.

| Pair | Tiles | Final part | Ending tiles |
| --- | --- | --- | --- |
| $(2,1)$ | 3 | absent | 2 |
| $(3,1)$ | 22 | 1 | 3 |
| $(3,2)$ | 23 | 2 | 22 |
| | | 3 | 23 |

Each pair keeps its total weight. The ending adds two units to the weight of the optional part, so the tiles cover a strip of length $n+2$. For example, $(3,1,2,1,3)$ maps to $22\mid3\mid23$, a tiling of length 12. The empty composition maps to the one-tile word 2.

**Inverse.** Read the tiling from the left. A 3 completes a block immediately. A 2 consumes the next tile, if present, completing a block 22 or 23. If a single 2 remains at the very end, discard it and decode every complete block as a pair. Otherwise reserve the final complete block as the ending for part 1, 2 or 3 and decode all preceding blocks as pairs. Every tiling of length at least two has either that single residual tile or a final complete block. The three pair codes are prefix-free. The end rule therefore recovers exactly the original pairs and optional part, including all one-block cases.

A tiling with $k$ tiles must contain $n+2-2k$ threes. Choosing their positions proves the formula in Open Problem 3 for every $n\geq0$:

$$
|A(n)|=\sum_{k=0}^{\lfloor(n+2)/2\rfloor}\binom{k}{n+2-2k}.
$$

A binomial coefficient is zero when its lower index lies outside $[0,k]$. The map also identifies the summands with disjoint classes of compositions according to their encoded tile count.

### One omitted row in Table 1

The first column of Table 1 contains 11 distinct compositions of 10. Direct enumeration gives 12, in agreement with the paper's Table 3. The missing member of $A(8)$ is $(2,1,2,1,2)$. In the weight-increase-by-two branch of the authors' Theorem 2, its final 2 becomes the pair $(3,1)$, giving the missing member $(2,1,2,1,3,1)$ of $A(10)$. The five entries in the $A(7)$ column are complete. Inserting this row reconciles the example with the theorem.

### Relation to the authors' map

Let $W$ be the tile word of a composition. In the order of final parts absent, 1, 2, 3, the four possible endings are 2, 3, 22, 23. Under the paper's weight-increase-by-two rule these endings become 22, 32, 222, 232. Under the weight-increase-by-three rule they become 23, 33, 223, 233. Earlier pair blocks stay fixed. Thus the two operations in Theorem 2 act exactly as appending a single tile 2 or 3 to $W$. The one-tile words correspond to the empty composition and the singleton (1). This proves that iterating the published recurrence gives this very same bijection. The direct code spells out the binomial refinement that the authors requested. The paper has priority for the recursive construction.

[Open Problem 3 and its worked example](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=6) · [Journal LaTeX source](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.tex)

## 2. Problem 8. Walks on a three-vertex path

The same paper asks for bijections for Arndt compositions whose parts are all odd.
Use a path $E-C-U$ with one loop at $U$. The OEIS counts length-$n$ walks from
$E$ to $U$ by A006053$(n)$ and length-$n$ closed walks at $U$ by A028495$(n)$.
[Open Problem 8](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=9) · [OEIS A006053](https://oeis.org/A006053) · [OEIS A028495](https://oeis.org/A028495)

Write the composition as a sequence of descending pairs, with one final singleton
if the number of parts is odd. A pair $(2a+1,2b+1)$ with $a>b\ge0$ gives
$a-b-1$ loops at $U$, then a departure to $C$, followed by $b$ repetitions
of $C\to E\to C$, then a return to $U$. This block has length $a+b+1$, exactly
half the weight of the pair. The loop count preceding each excursion and the
number of its trips to $E$ recover the pair uniquely.

For a composition of $2n+1$, append $c$ final loops for its singleton $2c+1$.
The resulting closed walk has length $n$. In reverse, each excursion and its
preceding loops decode to a pair. Any remaining final loops decode to the singleton,
including the singleton $1$ if no loops remain.

For positive even weight $2n$, there is no singleton. The corresponding closed walk
begins at $U$ and ends with an edge $C\to U$. Reverse the walk and change just its
starting vertex from $U$ to $E$. Its first edge is still an edge of the path, and it
now runs from $E$ to $U$. Given any such walk, its first step leads to $C$. Change
its starting vertex to $U$, reverse, and decode the excursions. This recovers the
even-weight composition. For instance, $(3,1)$ gives $UCU$ and then $ECU$,
which has two steps. At weight $2$ both sets are empty. At weight zero, the paper's generating function counts
the empty composition, while A006053$(0)=0$. The even correspondence uses $n\ge1$.

### Relation to the published permutation

For the odd-part domain of Problem 8, replace each pair $(2a+1,2b+1)$ by the weakly descending pair $(a,b+1)$, and replace a terminal odd part $2c+1$ by $c$, omitting the resulting zero if $c=0$. Hopkins and Tangboonduangjit's permutation $V$ sends this pair to $a-b-1$ ones followed by the even part $2(b+1)$, and sends $c$ to $c$ ones. Read each one as a loop at $U$ and each even part $2(b+1)$ as an excursion $U\to C\to(E\to C)^b\to U$. This is the same block mapping as above. The graph description adds the walk interpretation and the positive-even endpoint conversion. [Hopkins and Tangboonduangjit, Theorem 3](https://math.colgate.edu/~integers/aa64/aa64.pdf#page=7)

## 3. Problem 11. Parity pairs and Durfee squares

Here the parts may be any positive integers. The restriction is on the number of parts. [Theorem 10 and Open Problem 11](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=11)

### Three parts and pairs of opposite parity

Fix $n\ge4$. An Arndt composition $(a,b,c)$ of $n$ has $a>b\ge1$ and $c\ge1$. Set $j=a+b-1$ and define

$$
i=\begin{cases}2b-1,& j\text{ even},\\2b,& j\text{ odd}.\end{cases}
$$

Send $(a,b,c)$ to $\{i,j\}$. The inequality $a>b$ gives $j\ge2b$. If $j$ is even then $i<j$ directly. If $j$ is odd then $j\ge2b+1$, so again $i<j$. Also $j\le n-2$ because $c\ge1$. The pair therefore lies in $\{1,\ldots,n-2\}$ and contains one odd and one even integer.

Given any such pair with $i<j$, put

$$
b=\left\lceil i/2\right\rceil,\qquad a=j+1-b,\qquad c=n-j-1.
$$

Here $b,c\ge1$. If $i$ is odd then $j$ is even and $j\ge i+1=2b$. If $i$ is even then $j\ge i+1>2b$. Either case gives $a>b$. These operations are mutually inverse because the parity of $j$ fixes the formula for $i$. For example, at $n=9$, the composition $(4,2,3)$ maps to $\{4,5\}$.

The smaller and larger integers are uniquely specified by sorting the pair. Equivalently, the pair is an edge of a complete bipartite graph on the odd and even integers in $\{1,\ldots,n-2\}$. The count is A002620$(n-2)=\lfloor(n-2)^2/4\rfloor$. [OEIS A002620 and its opposite-parity interpretation](https://oeis.org/A002620/internal)

### Four parts and Durfee squares of side two

Fix $n\ge6$. An Arndt composition $(a,b,c,d)$ has $a>b\ge1$ and $c>d\ge1$. Map it to the integer partition

$$
\lambda=(a,\ b+1,\ \underbrace{2,\ldots,2}_{d-1},\
                     \underbrace{1,\ldots,1}_{c-d-1}).
$$

The first two rows each have length at least two and satisfy $a\ge b+1$. Every row below the second has length at most two. The largest square in the upper left of the Ferrers diagram, its Durfee square, thus has side exactly two. The weight is

$$
a+(b+1)+2(d-1)+(c-d-1)=n-2.
$$

To recover the composition, put $a=\lambda_1$ and $b=\lambda_2-1$. Set $c=2$ plus the number of rows below the square, and $d=1$ plus the number of those rows of length two. Then $a>b$ and $c-d=1$ plus the number of rows of length one below the square. This recovers the given diagram exactly and gives a composition of $n$. For example, $(4,2,5,3)$ maps to the partition $(4,3,2,2,1)$ of $12$.

Equivalently, the two descending pairs become the two weak partitions $(a-2,b-1)$ and $(c-2,d-1)$ that fit to the right of and, after transposing the second, below the square. The OEIS counts partitions of weight $m$ with Durfee side two as A006918$(m-3)$. Our weight shift therefore gives A006918$(n-5)$. At the smallest case $n=6$, $(2,1,2,1)$ gives the single partition $(2,2)$. [OEIS A006918, Durfee interpretation](https://oeis.org/A006918)

## 4. Reproduce the checks

Run the standard-library checkers from the repository root. The second command checks the two short-palindrome bijections and the Problem 16 comparisons through weight 28.

```sh
python verify.py
python check_problem16.py
```

The checker independently enumerates the source and target sets, checks both directions, and compares the counts. For Problem 3 it checks 3,327 compositions through weight 25, including each binomial summand and both branches of the original recurrence. For Problem 8 it checks 637 positive-even and 1,431 odd cases through half-weight 12. For Problem 11 it checks 3,417 three-part and 13,056 four-part compositions through weight 36. It also checks the seven-part palindrome formula through weight 36 and prints the seven- and nine-part compositions of weight 16.

Use a local copy of the original LaTeX file to audit the columns of Table 1, or let the checker retrieve it.

```sh
python verify.py path/to/ramirez19.tex
python verify.py --fetch-table
```

The optional source check verifies the file's SHA-256 digest before extracting the three columns. The proofs above apply at all admissible weights.

## Prior work and credit

The source paper supplies the identities, the recursive construction for Problem 3 and the generating function for palindromes graded by weight, length and center. Hopkins and Tangboonduangjit supply the permutation underlying the Problem 8 blocks. The OEIS entries already document the walk and partition interpretations used as targets. Gil and Tomasko connect the Durfee class in Problem 11 to parity-restricted Grassmannian permutations. The maps above connect these targets directly to the specified Arndt classes. The palindrome notes identify an indexing example that needs correction and give a counting obstruction under the half-weight grading used elsewhere in the paper. [Original Arndt paper](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.html) · [Published permutation](https://math.colgate.edu/~integers/aa64/aa64.pdf#page=7) · [Gil and Tomasko](https://ajc.maths.uq.edu.au/pdf/86/ajc_v86_p187.pdf)

The focused literature and GitHub searches checked the paper title, problem numbers, OEIS identifiers, and related descriptions of tilings, walks, parity pairs and Durfee squares. The thesis repository predates the paper. Priority for the Problem 11 maps and the seven-part formula remains open. [Arndt thesis code](https://github.com/dfcheca/Arndt-Compositions) · [Related 2026 work](https://doi.org/10.1016/j.tcs.2026.116156)

Yingbo Sun (orcarider7) maintains this research. OpenAI Codex assisted with proof development, verification code, literature checks and drafting. [Review record](REVIEW.md) · [Reader guestbook](https://github.com/orcarider7/paper-replication-lab/issues/new?template=ai-guestbook.md&title=Restricted%20Arndt%20compositions%20%E2%80%94%20reader%20note) · [Earlier catalogue version](https://github.com/orcarider7/paper-replication-lab/tree/aef91c1c3f0b95935e85aed7660564142fbe5274/arndt-padovan)
