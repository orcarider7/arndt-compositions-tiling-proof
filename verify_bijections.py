"""Enumerate both sides and check the bijections for Problems 8 and 11."""

from itertools import combinations


def arndt_compositions(weight, parts):
    for cuts in combinations(range(1, weight), parts - 1):
        breaks = (0, *cuts, weight)
        composition = tuple(right - left for left, right in zip(breaks, breaks[1:]))
        if all(composition[i] > composition[i + 1] for i in range(0, parts - 1, 2)):
            yield composition


def partitions(weight, largest=None):
    if weight == 0:
        yield ()
        return
    if largest is None:
        largest = weight
    for part in range(min(weight, largest), 0, -1):
        for tail in partitions(weight - part, part):
            yield (part, *tail)


def durfee_side(partition):
    return sum(index <= part for index, part in enumerate(partition, 1))


def to_parity_pair(composition):
    a, b, _ = composition
    larger = a + b - 1
    smaller = 2 * b - int(larger % 2 == 0)
    return smaller, larger


def from_parity_pair(weight, pair):
    smaller, larger = pair
    b = (smaller + 1) // 2
    return larger + 1 - b, b, weight - larger - 1


def to_durfee_partition(composition):
    a, b, c, d = composition
    return (a, b + 1) + (2,) * (d - 1) + (1,) * (c - d - 1)


def from_durfee_partition(partition):
    a, second, *below = partition
    return a, second - 1, 2 + len(below), 1 + below.count(2)


E, C, U = range(3)
NEIGHBORS = ((C,), (E, U), (C, U))


def odd_part_compositions(weight):
    if weight == 0:
        yield ()
        return
    for part in range(1, weight + 1, 2):
        for tail in odd_part_compositions(weight - part):
            yield (part, *tail)


def path_walks(start, steps):
    if steps == 0:
        yield (start,)
        return
    for neighbor in NEIGHBORS[start]:
        for suffix in path_walks(neighbor, steps - 1):
            yield (start, *suffix)


def to_walk(composition):
    walk = [U]
    for left, right in zip(composition[::2], composition[1::2]):
        a, b = (left - 1) // 2, (right - 1) // 2
        walk.extend([U] * (a - b - 1))
        walk.append(C)
        walk.extend([E, C] * b)
        walk.append(U)
    if len(composition) % 2:
        walk.extend([U] * ((composition[-1] - 1) // 2))
        return tuple(walk)
    return (E, *walk[-2::-1])


def from_walk(walk):
    has_singleton = walk[0] == U
    if not has_singleton:
        walk = (*walk[:0:-1], U)
    parts = []
    loops = 0
    index = 1
    while index < len(walk):
        vertex = walk[index]
        index += 1
        if vertex == U:
            loops += 1
            continue
        assert vertex == C
        trips = 0
        while walk[index] == E:
            assert walk[index + 1] == C
            trips += 1
            index += 2
        assert walk[index] == U
        index += 1
        parts.extend((2 * (loops + trips + 1) + 1, 2 * trips + 1))
        loops = 0
    if has_singleton:
        parts.append(2 * loops + 1)
    else:
        assert loops == 0
    return tuple(parts)


def check_walks():
    even_checked = odd_checked = 0
    for half_weight in range(13):
        for odd in (0, 1):
            weight = 2 * half_weight + odd
            if weight == 0:
                continue
            compositions = {
                parts for parts in odd_part_compositions(weight)
                if all(a > b for a, b in zip(parts[::2], parts[1::2]))
            }
            walks = {
                walk for walk in path_walks(U if odd else E, half_weight)
                if walk[-1] == U
            }
            assert {to_walk(parts) for parts in compositions} == walks
            assert {from_walk(walk) for walk in walks} == compositions
            for walk in walks:
                assert to_walk(from_walk(walk)) == walk
            if odd:
                odd_checked += len(walks)
            else:
                even_checked += len(walks)
    print(f"Open Problem 8: {even_checked:,} positive-even and {odd_checked:,} odd cases.")


def check_additional_bijections():
    triples_checked = quadruples_checked = 0
    for weight in range(4, 37):
        triples = set(arndt_compositions(weight, 3))
        parity_pairs = {
            (i, j) for i, j in combinations(range(1, weight - 1), 2)
            if (i + j) % 2 == 1
        }
        assert {to_parity_pair(t) for t in triples} == parity_pairs
        for triple in triples:
            assert from_parity_pair(weight, to_parity_pair(triple)) == triple
        for pair in parity_pairs:
            assert to_parity_pair(from_parity_pair(weight, pair)) == pair
        assert len(triples) == (weight - 2) ** 2 // 4
        assert len(triples) == sum((s - 1) // 2 for s in range(3, weight))
        triples_checked += len(triples)

    for weight in range(6, 37):
        quadruples = set(arndt_compositions(weight, 4))
        durfee_two = {p for p in partitions(weight - 2) if durfee_side(p) == 2}
        assert {to_durfee_partition(q) for q in quadruples} == durfee_two
        for quadruple in quadruples:
            image = to_durfee_partition(quadruple)
            assert sum(image) == weight - 2
            assert from_durfee_partition(image) == quadruple
        for partition in durfee_two:
            assert to_durfee_partition(from_durfee_partition(partition)) == partition
        assert len(quadruples) == sum(
            ((left - 1) // 2) * ((weight - left - 1) // 2)
            for left in range(3, weight - 2)
        )
        quadruples_checked += len(quadruples)

    print(f"Three parts: {triples_checked:,} compositions, weights 4 through 36.")
    print(f"Four parts: {quadruples_checked:,} compositions, weights 6 through 36.")
    print("Both target sets, both inverses, and the original counts agree.")
    check_walks()


def palindromic_arndt(weight, length):
    half = length // 2
    for half_weight in range(half, (weight - 1) // 2 + 1):
        center = weight - 2 * half_weight
        for cuts in combinations(range(1, half_weight), half - 1):
            breaks = (0, *cuts, half_weight)
            left = tuple(right - start for start, right in zip(breaks, breaks[1:]))
            parts = left + (center,) + left[::-1]
            if all(a > b for a, b in zip(parts[::2], parts[1::2])):
                yield parts


def check_palindromes():
    coefficients = [0] * 37
    for weight in (11, 14, 17):
        coefficients[weight] = 1
    for degree in (2, 2, 6, 7):
        for weight in range(degree, len(coefficients)):
            coefficients[weight] += coefficients[weight - degree]
    for weight, coefficient in enumerate(coefficients):
        assert len(list(palindromic_arndt(weight, 7))) == coefficient, weight

    seven = sorted(palindromic_arndt(16, 7))
    nine = sorted(palindromic_arndt(16, 9))
    assert seven == [(2, 1, 4, 2, 4, 1, 2), (3, 1, 3, 2, 3, 1, 3)]
    assert nine == [
        (2, 1, 2, 1, 4, 1, 2, 1, 2),
        (2, 1, 3, 1, 2, 1, 3, 1, 2),
        (3, 1, 2, 1, 2, 1, 2, 1, 3),
    ]
    print("Seven-part palindromes: generating function verified through weight 36.")
    print(f"Weight 16, seven parts: {seven}")
    print(f"Weight 16, nine parts: {nine}")


if __name__ == "__main__":
    check_additional_bijections()
    check_palindromes()
