"""Copy this repository's one-line cat entry to the make.fun output folder."""

import os
from pathlib import Path

# Anchor the input beside this script, independent of the caller's working directory.
source = Path(__file__).resolve().parent / "line.txt"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)

def write_entry(source_path: Path, entry_path: Path) -> None:
    """Copy the entry unchanged and make the resulting file world-readable."""
    entry_path.write_bytes(source_path.read_bytes())
    entry_path.chmod(0o644)


# Preserve every source byte, including the line's final newline.
write_entry(source, output_dir / "entry.txt")
