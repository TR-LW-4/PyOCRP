from pathlib import Path

BENCHMARKS = {
    "dup": Path("benchmark/dup_dataset"),
}


def layout_paths(benchmark: str, size: str | None) -> list[Path]:
    """Paths for ``size`` of the form ``0.8``, ``0.8/7-10-68``, or ``0.8/7-10-68/12305``."""
    root = BENCHMARKS[benchmark]
    parts = [part for part in (size or "").split("/") if part]
    if not parts:
        return []
    alpha = root / (parts[0] if parts[0].startswith("alpha=") else f"alpha={parts[0]}")
    if len(parts) == 1:
        paths = alpha.glob("*/*.txt")
        return sorted(paths, key=lambda path: (path.parent.name, int(path.stem)))
    folder = alpha / parts[1]
    if len(parts) == 2:
        if not folder.is_dir():
            return []
        return sorted(folder.glob("*.txt"), key=lambda path: int(path.stem))
    file_name = parts[2] if parts[2].endswith(".txt") else f"{int(parts[2]):05d}.txt"
    exact = folder / file_name
    return [exact] if exact.is_file() else []


def read_layout(path: Path) -> dict:
    """One bay. Stack entries are group numbers; a repeated number is one group."""
    rows = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        rows.append([int(item) for item in line.split()])
    num_rows, num_containers = rows[0]
    stacks = [line[1:] for line in rows[1:]]
    height = int(path.parent.name.split("-")[0])
    return {
        "num_bays": 1,
        "num_rows": num_rows,
        "max_tiers": height + 2,
        "num_containers": num_containers,
        "stacks": stacks,
        "retrieval_order": list(range(1, num_containers + 1)),
    }
