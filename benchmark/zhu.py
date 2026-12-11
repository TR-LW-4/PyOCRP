from pathlib import Path

BENCHMARKS = {
    "zhu": Path("benchmark/Zhu_dataset"),
}


def layout_paths(benchmark: str, size: str | None) -> list[Path]:
    root = BENCHMARKS[benchmark]
    text = size or ""
    if "/" in text:
        folder_name, file_name = text.split("/", 1)
        if not file_name.endswith(".txt"):
            file_name = f"{int(file_name):05d}.txt"
        exact = root / folder_name / file_name
        return [exact] if exact.is_file() else []
    folder = root / text
    if not folder.is_dir():
        return []
    return sorted(folder.glob("*.txt"), key=lambda path: int(path.stem))

def read_layout(path: Path) -> dict:
    rows = [
        [int(item) for item in line.split()]
        for line in path.read_text().splitlines()
        if line.strip()
    ]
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