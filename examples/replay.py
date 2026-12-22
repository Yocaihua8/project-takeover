"""Small deterministic counterexamples. These model the contracts, not a live agent."""
from itertools import product


def check_examples():
    def stock(prior, count):
        return count

    assert (9 + 4) + 4 == 17
    assert stock(stock(9, 4), 4) == 4

    # Saving B while C is typed can acknowledge text that was never written.
    pending, current = "B", "C"
    disk, buggy_checkpoint = pending, current
    assert current == buggy_checkpoint and current != disk
    assert current != pending

    def covered(windows):
        return len({t for a, b in windows for t in range(a, b)})

    def merged(windows):
        total, right = 0, float("-inf")
        for start, end in sorted(windows):
            total += max(0, end - max(start, right))
            right = max(right, end)
        return total

    assert len(range(0, 0 + 1)) != covered([(0, 0)])
    shifted = [(-7, -6)]
    clipped = [(max(0, a), b) for a, b in shifted]
    assert covered(clipped) == 0
    assert covered(shifted) == covered([(0, 1)]) == 1
    slots = [(a, b) for a in range(-2, 3) for b in range(a, 3)]
    for windows in product(slots, repeat=3):
        assert merged(windows) == covered(windows)
        assert merged(windows) == merged([(a - 7, b - 7) for a, b in windows])


if __name__ == "__main__":
    check_examples()
    print("Three examples passed, including 3,375 interval triples.")
