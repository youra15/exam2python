def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    result = []
    while any(lists):
        m = min(x[0] for x in lists if x)
        result.append(m)
        for x in lists:
            if x and x[0] == m:
                x.pop(0)
                break
    return result
