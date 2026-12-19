def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    return [n for i, n in enumerate(lists[0]) if n not in lists[0][:i] and all(n in lst for lst in lists[1:])] if lists else []
