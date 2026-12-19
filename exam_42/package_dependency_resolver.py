def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    deps = {p: {d for d in ds if d in packages} for p, ds in packages.items()}
    res = []
    while deps:
        ready = sorted(p for p, ds in deps.items() if not ds)
        if not ready:
            return []
        res += ready
        deps = {p: ds - set(ready) for p, ds in deps.items() if p not in ready}
    return res
