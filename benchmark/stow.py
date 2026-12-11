import re
from pathlib import Path

BENCHMARKS = {
    "stow": Path("benchmark/crp_stow"),
}


def layout_paths(benchmark: str, size: str | None) -> list[Path]:
    root = BENCHMARKS[benchmark]
    parts = (size or "").split("-")
    if len(parts) >= 5:
        name = f"Bay-{'-'.join(parts[:4])}_{parts[4]}.pro"
        exact = sorted(root.rglob(name))
        if exact:
            return exact[:1]
    paths = root.rglob(f"Bay-{size}_*.pro")
    return sorted(paths, key=lambda path: int(path.stem.rsplit("_", 1)[-1]))


def read_layout(path: Path) -> dict:
    lines = [line.strip() for line in path.read_text().splitlines()]
    numbers = []
    stacks_raw = []
    in_yard = False
    previous_was_header = False
    for line in lines:
        if not line:
            continue
        if "Yard Bay" in line:
            in_yard = True
            continue
        if in_yard:
            if re.match(r"^Stack\s*\d+\s*:", line, re.IGNORECASE):
                if previous_was_header:
                    stacks_raw.append("")
                previous_was_header = True
            elif previous_was_header:
                stacks_raw.append(line)
                previous_was_header = False
        elif re.match(r"^\d+$", line):
            numbers.append(int(line))
    if previous_was_header:
        stacks_raw.append("")

    num_containers, num_rows, max_tiers, vessel_stacks = numbers[:4]
    vessel_heights = numbers[4:4 + vessel_stacks]
    stacks = [
        [
            (ord(match.group(1).upper()) - ord("A"), int(match.group(2)))
            for match in re.finditer(r"([A-Za-z])_(\d+)", raw)
        ]
        for raw in stacks_raw
    ]
    while len(stacks) < num_rows:
        stacks.append([])
    return {
        "num_bays": 1,
        "num_rows": num_rows,
        "max_tiers": max_tiers,
        "num_containers": num_containers,
        "stacks": stacks,
        "vessel_heights": vessel_heights,
    }