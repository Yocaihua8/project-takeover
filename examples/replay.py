"""Small deterministic models with independent checks. No production data or LLM."""
from itertools import permutations, product


def inventory_batch(before, rows):
    """An absolute count replaces its SKU. A failed batch never mutates the input."""
    result = before.copy()
    seen = set()
    for sku, count in rows:
        if sku in seen or sku not in before or type(count) is not int or count < 0:
            raise ValueError("Invalid inventory batch")
        seen.add(sku)
        result[sku] = count
    return result


def check_inventory():
    assert (9 + 4) + 4 == 17  # Treating two absolute snapshots as deltas.
    for prior, value in product(range(6), repeat=2):
        state = {"a": prior, "b": 9}
        rows = [("a", value)]
        expected = {"a": value, "b": 9}
        once = inventory_batch(state, rows)
        assert once == inventory_batch(once, rows) == expected
        for bad in [("b", -1), ("b", True), ("b", 1.5), ("unknown", 1), ("a", 1)]:
            try:
                inventory_batch(state, rows + [bad])
            except ValueError:
                pass
            else:
                raise AssertionError("Accepted bad batch")
            assert state == {"a": prior, "b": 9}


def check_saves():
    # Contract: the durable store accepts only increasing revision numbers.
    # A failed request never commits in this model. Reopen reads the store.
    for words in product("BC", repeat=3):
        snapshots = list(enumerate(words, 1))
        for order in permutations(snapshots):
            for outcomes in product((False, True), repeat=len(order)):
                durable = (0, "A")
                completed = []
                for request, success in zip(order, outcomes):
                    if success:
                        completed.append(request)
                        if request[0] > durable[0]:
                            durable = request
                    acknowledged = durable[0] == snapshots[-1][0]
                    # Oracle: last submitted revision that succeeded, irrespective of reply order.
                    expected = next((r for r in reversed(snapshots) if r in completed), (0, "A"))
                    assert durable == expected
                    assert acknowledged == (snapshots[-1] in completed)
                    if acknowledged:
                        assert durable[1] == words[-1]
    # Acknowledging the current editor value on an older save's success loses C.
    disk, editor = "B", "C"
    buggy_checkpoint = editor
    assert editor == buggy_checkpoint and editor != disk


def check_intervals():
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


def check_examples():
    if not __debug__:
        raise RuntimeError("Run without -O to keep the example assertions active")
    check_inventory()
    check_saves()
    check_intervals()


if __name__ == "__main__":
    check_examples()
    print("Passed 36 inventory cases, 384 save schedules and 3,375 interval triples.")
