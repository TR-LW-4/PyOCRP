from pathlib import Path

BENCHMARKS = {
    "caserta": Path("benchmark/Caserta_dataset"),
}


def layout_paths(benchmark: str, size: str | None) -> list[Path]:
    root = BENCHMARKS[benchmark]
    exact = root / f"data{size}.dat"
    if exact.is_file():
        return [exact]
    paths = root.glob(f"data{size}-*.dat")
    return sorted(paths, key=lambda path: int(path.stem.split("-")[-1]))



def read_layout(path: Path) -> dict:
    rows = [
        [int(item) for item in line.split()]
        for line in path.read_text().splitlines()
        if line.strip()
    ]
    num_rows, num_containers = rows[0]
    stacks = [line[1:] for line in rows[1:]]
    height = int(path.stem.split("-")[0].removeprefix("data"))
    return {
        "num_bays": 1,
        "num_rows": num_rows,
        "max_tiers": height + 2,
        "num_containers": num_containers,
        "stacks": stacks,
        "retrieval_order": list(range(1, num_containers + 1)),
    }