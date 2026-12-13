# A weight-grading obstruction for Open Problem 16

Open Problem 16 in Nadji, Ahmia, Checa and Ramírez asks for bijections between palindromic Arndt compositions and the objects counted by A006053 and A028495. The discussion preceding Open Problem 8 compares the numbers of odd-part Arndt compositions of weights $2n$ and $2n+1$ with the two sequences at index $n$. Since Problem 16 leaves its grading unspecified, we test that convention for palindromes. An exact count comparison establishes when this grade-preserving interpretation is impossible. A growth comparison also tests whether a fixed index shift could recover that interpretation. [Open Problem 8](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=9) · [Open Problem 16](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=15)

## Two nearby partition identities

The sentence immediately before Problem 16 identifies the counts for lengths three and five with **A103221 and A000115**, up to shifts. Problem 16 itself names **A006053 and A028495**. We give explicit bijections for the preceding sentence and treat the printed question separately. The text alone does not tell us whether the authors intended the two pairs of sequences to coincide. [Original paper, p. 15](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=15)

For a three-part palindrome $(a,b,a)$ the only restriction beyond positivity is $a>b$. Put $B=b-1$ and $A=a-b-1$. The weight is $N=5+2A+3B$. Send the palindrome to the partition of $N-5$ with $A$ twos and $B$ threes. Conversely, the multiplicities give $b=B+1$ and $a=b+1+A$. This proves $a_P(N,3)=$ [A103221](https://oeis.org/A103221)$(N-5)$ for $N\ge5$.

For a five-part palindrome $(a,b,c,b,a)$ we also require $c>b$. Keep $A,B$ as above and put $C=c-b-1$. Now $N=8+C+2A+5B$. The corresponding partition of $N-8$ has $C$ ones, $A$ twos and $B$ fives. In reverse, recover $a,b$ as before and set $c=b+1+C$. Thus $a_P(N,5)=$ [A000115](https://oeis.org/A000115)$(N-8)$ for $N\ge8$.

In each map the multiplicities are arbitrary nonnegative integers. The empty partition gives the minimum-weight palindrome, respectively $(2,1,2)$ and $(2,1,2,1,2)$. For instance, $(4,2,4,2,4)$ maps to $(5,2,1)$, a partition of $16-8=8$.

## The obstruction for the printed sequences

Write $P(N)$ for the number of palindromic Arndt compositions of positive weight $N$. Let $A_m$ be A006053$(m)$ and $B_m$ be A028495$(m)$. Then

$$
 P(2m)<A_m\quad(m\ge6),\qquad
 P(2m+1)<B_m\quad(m\ge3).
$$

The two comparisons at the boundaries are $P(12)=5<A_6=9$ and $P(7)=2<B_3=3$. At the smaller positive even weights, $P(2)=1>A_1=0$ and $P(2m)=A_m$ for $2\le m\le5$. At the smaller odd weights, $P(2m+1)=B_m$ for $0\le m\le2$. Moreover, for every fixed integer $s$,

$$
 \frac{P(2m)}{A_{m+s}}\longrightarrow0,\qquad
 \frac{P(2m+1)}{B_{m+s}}\longrightarrow0.
$$

Thus the half-weight indexing and any fixed shift of it fail even for a bijection restricted to all sufficiently large grades.

## A reduction to ordinary Arndt compositions

Recall that an Arndt composition has $x_{2i-1}>x_{2i}$ whenever both parts exist. A palindrome of even length would have both $x_1>x_2$ and $x_{k-1}>x_k$, while reflection gives $x_{k-1}=x_2$ and $x_k=x_1$. Thus the length is odd. Write the palindrome as

$$
 (x_1,\ldots,x_j,c,x_j,\ldots,x_1),\qquad
 N=2\sum_{i=1}^j x_i+c.
$$

Keep the first $j$ parts and replace the center by $\lceil c/2\rceil$. This leaves every required descent among the first $j$ parts intact. If the final position is even, it is the smaller member of a required descent and making it smaller preserves that descent. If the position is odd, it is unpaired in this half-word. The resulting ordinary Arndt composition has weight $\lceil N/2\rceil$. At fixed $N$ it uniquely determines the original palindrome because $c=2\lceil c/2\rceil-(N\bmod2)$.

The ordinary Arndt compositions of weight $s\ge1$ are counted by the Fibonacci number $F_s$, where $F_0=0,F_1=1$. A descending pair $(a,b)$ with $a>b\ge1$ contributes $z^3/[(1-z)(1-z^2)]$. An optional singleton contributes $1/(1-z)$. Summing over any number of pairs gives $1+z/(1-z-z^2)$, counting the empty composition as well. The injection proves

$$
 P(N)\le F_{\lceil N/2\rceil}.
$$

[Fibonacci enumeration in Checa and Ramírez](https://math.colgate.edu/~integers/y35/y35.pdf)

## Comparison with the two walk sequences

Use the path $E-C-U$ with a loop at $U$. A006053 counts walks from $E$ to $U$ and A028495 counts walks from $U$ to $U$, in both cases by length. [A006053](https://oeis.org/A006053) · [A028495](https://oeis.org/A028495)

For $B_m$, count the walks formed by concatenating the loop $U\to U$ and the excursion $U\to C\to U$. These two pieces are distinguishable at their first step and their lengths are one and two, so there are $F_{m+1}$ such walks. For $m\ge4$, the excursion $U\to C\to E\to C\to U$ followed by $m-4$ loops gives an additional walk. Thus $B_m>F_{m+1}\ge P(2m+1)$ for $m\ge4$. At $m=3$ the three closed walks are $UUUU$, $UUCU$ and $UCUU$, and the two palindromes of weight seven are $(7)$ and $(3,1,3)$.

For $A_m$, appending a loop at $U$ shows $A_{m+1}\ge A_m$. The adjacency matrix in the order $E,C,U$ is

$$
 B=\begin{pmatrix}0&1&0\\1&0&1\\0&1&1\end{pmatrix},
 \qquad \det(zI-B)=z^3-z^2-2z+1.
$$

By Cayley–Hamilton, $A_m=A_{m-1}+A_{m-2}+(A_{m-2}-A_{m-3})$ for $m\ge3$. The initial values $(0,0,1)$ and the recurrence agree with A006053. The same recurrence with initial values $(1,1,2)$ gives the closed-walk counts of A028495. Matrix iteration gives $A_6=9>F_6=8$ and $A_7=14>F_7=13$. Induction using monotonicity gives $A_m>F_m\ge P(2m)$ for every $m\ge6$. The five palindromes at weight twelve are $(12)$, $(5,2,5)$, $(2,1,6,1,2)$, $(3,1,4,1,3)$ and $(4,1,2,1,4)$.

The graph is connected and the loop makes its adjacency matrix primitive. Hence each of the two entries of $B^m$ in question grows as a positive constant times $\alpha^m$, where $\alpha$ is its Perron eigenvalue. Put $\varphi=(1+\sqrt5)/2$. The characteristic polynomial has value $1-\varphi<0$ at $\varphi$ and tends to infinity on the positive real axis. It therefore has a positive root larger than $\varphi$ and $\alpha>\varphi$. The Fibonacci upper bound gives $P(2m),P(2m+1)=O(\varphi^m)$. A fixed shift changes the walk asymptotic by the positive factor $\alpha^s$, so the two ratios tend to zero as claimed.

## Verification and scope

Run <code>python -B check_problem16.py</code> to enumerate palindromes by reflecting every possible prefix, check the injection, and reconstruct both walk sequences from the graph. The script also generates the restricted partitions independently in decreasing order, compares the full sets and checks both inverse maps. These checks cover positive weights through 28. The inequalities for larger weights and the statement for every fixed shift follow from the proof.

Corollary 15 of the original paper already reports asymptotics for $P(N)$, with a numerical growth base of about $1.253647$ per unit of weight. Comparing its square with the walk growth base already suggests the growth obstruction. The Fibonacci injection gives an exact upper bound without estimating the zeros in that corollary. The finite comparisons above identify precisely where the two counts differ under this grading. [Original paper, Corollary 15](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=15)

A search for interpretations, corrections and subsequent results under the paper title, problem number and both OEIS identifiers did not find the Fibonacci injection or the exact mismatch ranges in an independent source. A GitHub code search for the phrases “palindromic Arndt” and “Problem 16” initially returned no matches. Priority remains open. Yingbo Sun (orcarider7) maintains the note. Generative AI assisted with the derivation, verification code, and preparation of the note. [GitHub search](https://github.com/search?q=%22palindromic+Arndt%22+%22Problem+16%22&type=code)
