# Seven-part palindromic Arndt compositions

Theorem 14 of Nadji, Ahmia, Checa and Ramírez counts palindromes by weight, length and center in one generating function. Section 3.3 specializes it to several short lengths. A direct seven-part calculation makes the coefficient at weight 16 independently checkable, and exposes an indexing discrepancy in the worked example. [Original paper, Theorem 14 and Section 3.3](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=13)

Section 3.3 of Nadji, Ahmia, Checa and Ramírez writes $a_P(16,7)=3$. The three compositions it lists there each have nine parts and are all valid. The seven-part count is two, with exactly the following compositions:

$$
(2,1,4,2,4,1,2),\qquad (3,1,3,2,3,1,3).
$$

The example thus becomes $a_P(16,9)=3$, consistent with the nine-part generating function printed above it. [2025 paper, p. 15](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=15) · [Journal LaTeX source](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.tex)

## Generating function

Use the paper's notation $a_P(n,k)$ for palindromic Arndt compositions of weight $n$ with $k$ parts. The seven-part generating function is

$$
\sum_{n\ge0}a_P(n,7)x^n
=\frac{x^{11}(1+x^3+x^6)}{(1-x^2)^2(1-x^6)(1-x^7)}.
$$

Write the palindrome as $(a,b,c,d,c,b,a)$. The three required descents give $a>b$, $c>d$ and $c>b$. Parameterize it by

$$
b=1+B,\quad d=1+D,\quad
a=2+B+A,\quad c=2+\max(B,D)+C
$$

with $A,B,C,D\ge0$. The total weight is $11+2(A+C)+4B+D+2\max(B,D)$. When $B\ge D$, write $B=D+u$ with $u\ge0$. The last three terms contribute $7D+6u$. When $D>B$, write $D=B+u$ with $u\ge1$. They contribute $7B+3u$. Summing both cases gives

$$
\frac{x^{11}}{(1-x^2)^2(1-x^7)}
\left(\frac{1}{1-x^6}+\frac{x^3}{1-x^3}\right)
=\frac{x^{11}(1+x^3+x^6)}{(1-x^2)^2(1-x^6)(1-x^7)}.
$$

This yields coefficient two at $x^{16}$. Theorem 14 already determines those coefficients by extracting the seven-part term. The case split above gives an explicit rational expression and a direct derivation for the length that Section 3.3 skips between five and nine. A targeted search found no published correction to the weight-16 example or matching displayed seven-part formula. Related work by Hopkins and Tangboonduangjit studies adjacent inequalities and other restrictions. Priority for this specific expression remains open. [Nadji et al., Section 3.3](https://cs.uwaterloo.ca/journals/JIS/VOL28/Ramirez/ramirez19.pdf#page=15) · [Hopkins and Tangboonduangjit (2026), author preprint](https://arxiv.org/html/2512.12354v1)

Run <code>python verify.py</code> to enumerate the two weight-16 cases and compare the first 37 coefficients with direct enumeration. The verifier uses positive half-words and tests the mirrored composition's descents directly.
