def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []
    res = []
    for element in lists[0]:
        if element not in res:
            res.append(element)
    for liste in lists[1:]:
        tmp = []
        for element in res:
            if element in liste:
                tmp.append(element)
        res = tmp
    return res
