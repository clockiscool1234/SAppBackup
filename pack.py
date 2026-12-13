import zipfile
from pathlib import Path

SOURCE_DIR = Path("sapps")
OUTPUT_DIR = Path("sappFiles")


def backup_sapps(source_dir: Path = SOURCE_DIR, output_dir: Path = OUTPUT_DIR) -> None:
    if not source_dir.is_dir():
        raise FileNotFoundError(f"Source directory not found: {source_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)

    for app_dir in sorted(source_dir.iterdir()):
        if not app_dir.is_dir():
            continue

        app_id = app_dir.name

        # Locate the random-number subfolder inside the app directory
        subdirs = [d for d in app_dir.iterdir() if d.is_dir()]
        if not subdirs:
            print(f"Skipping {app_id}: no subfolder found.")
            continue

        assets_dir = subdirs[0]
        output_file = output_dir / f"{app_id}.sapp"

        with zipfile.ZipFile(output_file, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for file_path in assets_dir.rglob("*"):
                if file_path.is_file():
                    # Store path relative to the random-number folder (no app_id or random-number wrapper)
                    arcname = file_path.relative_to(assets_dir)
                    zf.write(file_path, arcname)

        print(f"Created {output_file}")


if __name__ == "__main__":
    backup_sapps()