def coincidence(lst=None, rng=None):
    if lst is None or rng is None:
        return []
    result = []
    for x in lst:
        if isinstance(x, (int, float)) and x in rng:
            result.append(x)
    return result

print(coincidence([1, 2, 3, 4, 5], range(3, 6)))
print(coincidence())
print(coincidence([None, 1, 'foo', 4, 2, 2.5], range(1, 4)))