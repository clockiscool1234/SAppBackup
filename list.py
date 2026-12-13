from pathlib import Path

SAPP_DIR = Path("sappFiles")
OUTPUT_FILE = SAPP_DIR / "files.txt"


def generate_file_list(sapp_dir: Path = SAPP_DIR, output_file: Path = OUTPUT_FILE) -> None:
    if not sapp_dir.is_dir():
        raise FileNotFoundError(f"Directory not found: {sapp_dir}")

    sapp_files = sorted(f.name for f in sapp_dir.iterdir() if f.is_file() and f.suffix == ".sapp")

    output_file.write_text("\n".join(sapp_files), encoding="utf-8")
    print(f"Saved {len(sapp_files)} entries to {output_file}")


if __name__ == "__main__":
    generate_file_list()