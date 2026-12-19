def array_rotation_detector(arr1: list, arr2: list) -> bool:
    if len(arr1) != len(arr2):
        return False
    return not arr1 or any(
        arr1[i:] + arr1[:i] == arr2 for i in range(len(arr1))
    )
