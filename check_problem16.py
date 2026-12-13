"""Reproduce the finite counts and check the half-weight injection."""


def compositions(weight):
    """Generate ordered positive parts, including the empty composition at zero."""
    if weight == 0:
        yield ()
        return
    for first in range(1, weight + 1):
        for tail in compositions(weight - first):
            yield (first,) + tail


def is_arndt(parts):
    return all(parts[i] > parts[i + 1] for i in range(0, len(parts) - 1, 2))


def palindromes(weight):
    """Build every odd-length palindrome, then test its full descent pattern."""
    for prefix_weight in range((weight + 1) // 2):
        center = weight - 2 * prefix_weight
        for prefix in compositions(prefix_weight):
            parts = prefix + (center,) + prefix[::-1]
            if is_arndt(parts):
                yield parts


def partitions(weight, choices):
    """List partitions directly, from greatest part down, allowing repeats."""
    if weight == 0:
        yield ()
        return
    for i, part in enumerate(choices):
        if part <= weight:
            for tail in partitions(weight - part, choices[i:]):
                yield (part,) + tail


def encode(word):
    a, b = word[:2]
    twos = (2,) * (a - b - 1)
    if len(word) == 3:
        return (3,) * (b - 1) + twos
    return (5,) * (b - 1) + twos + (1,) * (word[2] - b - 1)


def decode(parts, length):
    b = 1 + parts.count(3 if length == 3 else 5)
    a = 1 + b + parts.count(2)
    if length == 3:
        return a, b, a
    return a, b, 1 + b + parts.count(1), b, a


def check_partitions(weight, words):
    for length, shift, choices in ((3, 5, (3, 2)), (5, 8, (5, 2, 1))):
        source = {word for word in words if len(word) == length}
        target = set(partitions(weight - shift, choices))
        assert {encode(word) for word in source} == target
        assert {decode(parts, length) for parts in target} == source
        assert all(decode(encode(word), length) == word for word in source)
        assert all(encode(decode(parts, length)) == parts for parts in target)


def walk_counts(max_length):
    """Count all walks ending at U by length, for each starting vertex."""
    from_e, from_c, from_u = 0, 0, 1
    for _ in range(max_length + 1):
        yield from_e, from_u
        from_e, from_c, from_u = from_c, from_e + from_u, from_c + from_u


def verify():
    max_length = 14
    walks = list(walk_counts(max_length))
    counts = {}
    for weight in range(1, 2 * max_length + 1):
        words = list(palindromes(weight))
        check_partitions(weight, words)
        images = {
            parts[: len(parts) // 2] + ((parts[len(parts) // 2] + 1) // 2,)
            for parts in words
        }
        assert len(images) == len(words), f"injection failed at {weight}"
        assert all(is_arndt(parts) and sum(parts) == (weight + 1) // 2 for parts in images)
        counts[weight] = len(words)

    assert [counts[2 * m] for m in range(1, 7)] == [1, 1, 1, 3, 4, 5]
    assert [counts[2 * m + 1] for m in range(4)] == [1, 1, 2, 2]
    assert [walks[m][0] for m in range(1, 8)] == [0, 1, 1, 3, 4, 9, 14]
    assert [walks[m][1] for m in range(5)] == [1, 1, 2, 3, 6]
    for m in range(6, max_length + 1):
        assert counts[2 * m] < walks[m][0], f"even comparison failed at {m}"
    for m in range(3, max_length):
        assert counts[2 * m + 1] < walks[m][1], f"odd comparison failed at {m}"

    assert encode((4, 2, 4, 2, 4)) == (5, 2, 1)
    print("Lengths 3 and 5: both partition bijections checked through weight 28.")
    print("Weight 12: 5 palindromes, 9 walks (A006053 at 6).")
    print("Weight 7: 2 palindromes, 3 walks (A028495 at 3).")
    print("Checked the injection and the stated finite comparisons through weight 28.")


if __name__ == "__main__":
    verify()
