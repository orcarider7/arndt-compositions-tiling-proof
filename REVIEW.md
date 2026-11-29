# Technical review record

This record covers the combined note on Open Problems 3, 8 and 11. It records AI-assisted technical checks. The manuscript has yet to undergo journal peer review. [Research note](README.md)

- **Astra** checked the maps and their inverses, along with the attribution of the Problem 3 tiling map to the original authors' recursion.
- **Terra** ran the enumeration checks and the optional audit against the original journal LaTeX source. [Verification commands](README.md#4-reproduce-the-checks)
- **Sol** checked the sequence index offsets and worked examples of the inverse maps.
- **Gemini** questioned the even-weight walk in Problem 8 and the inverse for four parts in Problem 11. Rechecking the terminal edge $C\to U$ and the two separate descending pairs, respectively, resolved the objections. Gemini reviewed the supplied arguments without executing the verification code.

## Seven-part palindromes and revised attribution

- **Astra** checked the gap split for the seven-part generating function and the relationship between the Problem 8 map and the published permutation $V$.
- **Terra** checked the published PDF and LaTeX source and enumerated lengths seven and nine. The three tuples in the example have nine parts, and the published nine-part generating function already gives their correct count.
- **Sol** independently derived the seven-part formula and matched it against enumeration through weight 75.
- **Gemini** (Auto) derived the generating function and matched the weight-16 counts from the supplied definition. Its PDF requests failed. It flagged the odd-part restriction for Problem 8, which is explicit next to the attribution. Its proposed encoding into parts one and two does not describe $V$, whose even output parts can exceed two. The linked published theorem and the explicit excursion prove the mapping used here.

## Open Problem 16

- **Astra** independently checked the center-halving injection, the Perron growth comparison, and the scope of the half-weight interpretation.
- **Sol** enumerated both boundary examples and derived independent walk-count bounds for every subsequent grade.
- **Terra** checked the small graph counts, the injectivity at each positive weight, the recurrence induction, and the fixed-shift limit.
- **Gemini** (Auto) reviewed the supplied proof. It initially used an incorrect fifth term of A006053 and withdrew that objection after recomputing from the adjacency matrix. It confirmed the boundary comparisons and limiting argument. The original journal PDF was inaccessible to Gemini. The wording of Problems 8 and 16 was checked separately against the journal's source.

The [Problem 16 note](problem-16.md) and its verifier record the reviewed result.
