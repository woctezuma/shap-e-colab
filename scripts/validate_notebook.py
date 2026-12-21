import json
import sys
from pathlib import Path


def validate_notebook(path):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    if notebook.get("nbformat") != 4:
        raise ValueError(f"{path}: expected nbformat 4")

    cells = notebook.get("cells")
    if not isinstance(cells, list) or not cells:
        raise ValueError(f"{path}: expected a non-empty cells list")

    for index, cell in enumerate(cells):
        if not isinstance(cell, dict):
            raise ValueError(f"{path}: cell {index} is not an object")

        cell_type = cell.get("cell_type")
        if cell_type not in {"code", "markdown", "raw"}:
            raise ValueError(f"{path}: invalid cell type in cell {index}")

        source = cell.get("source")
        if not isinstance(source, (str, list)):
            raise ValueError(f"{path}: invalid source in cell {index}")
        if isinstance(source, list) and not all(isinstance(line, str) for line in source):
            raise ValueError(f"{path}: invalid source lines in cell {index}")
        if cell_type != "code":
            continue

        code = "".join(source) if isinstance(source, list) else source
        python_source = "\n".join(
            "" if line.lstrip().startswith(("%", "!")) else line
            for line in code.splitlines()
        )
        try:
            compile(python_source, f"{path}:cell-{index}", "exec")
        except SyntaxError as error:
            raise ValueError(
                f"{path}: invalid Python in cell {index}: {error.msg} "
                f"(line {error.lineno})"
            ) from error

    return len(cells)


def main():
    paths = [Path(argument) for argument in sys.argv[1:]]
    if not paths:
        paths = [Path(__file__).resolve().parents[1] / "sample_to_3d_ipynb.ipynb"]

    try:
        for path in paths:
            cell_count = validate_notebook(path)
            print(f"Validated {path} ({cell_count} cells)")
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
