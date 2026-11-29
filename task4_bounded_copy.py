import secrets
import shutil
from pathlib import Path

MAX_COPIES = 5


def make_copy(folder, source=None):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    source = Path(source) if source else Path(__file__)

    copies = list(folder.glob("copy_*.py"))
    if len(copies) >= MAX_COPIES:
        raise RuntimeError("Already made five copies")

    while True:
        target = folder / f"copy_{secrets.token_hex(4)}.py"
        if not target.exists():
            break

    shutil.copyfile(source, target)
    return target


if __name__ == "__main__":
    try:
        print(make_copy(Path(__file__).parent))
    except RuntimeError as error:
        print(error)
