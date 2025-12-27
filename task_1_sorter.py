# Сортування з запуском з командного рядка
#!/usr/bin/env python3
"""
Task 1.
Recursive file copy with sorting by file extension.

Usage:
    python task_1_sorter.py <source> <destination>
"""

import argparse
import shutil
from pathlib import Path


def get_extension_folder(file_path: Path) -> str:
    """Return folder name based on file extension."""
    return file_path.suffix[1:].lower() if file_path.suffix else "no_ext"


def copy_files_recursive(source: Path, destination: Path) -> None:
    """Recursively copies files and sorts them by extension."""
    try:
        for item in source.iterdir():
            try:
                # Якщо destination лежить всередині source — пропускаємо його
                # щоб не копіювати dist -> dist -> dist ...
                if item.is_dir():
                    if item.resolve() == destination.resolve():
                        continue
                    copy_files_recursive(item, destination)

                elif item.is_file():
                    ext_folder = get_extension_folder(item)
                    target_dir = destination / ext_folder
                    target_dir.mkdir(parents=True, exist_ok=True)

                    target_file = target_dir / item.name

                    # Avoid overwriting files
                    counter = 1
                    while target_file.exists():
                        target_file = target_dir / f"{item.stem}_{counter}{item.suffix}"
                        counter += 1

                    shutil.copy2(item, target_file)

            except (PermissionError, OSError) as e:
                print(f"[ERROR] Cannot process '{item}': {e}")

    except (PermissionError, OSError) as e:
        print(f"[ERROR] Cannot access directory '{source}': {e}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Recursively copy files and sort them by extension."
    )
    parser.add_argument("source", help="Path to source directory")
    parser.add_argument("destination", help="Path to destination directory")

    args = parser.parse_args()

    source_path = Path(args.source).resolve()
    destination_path = Path(args.destination).resolve()

    if not source_path.exists() or not source_path.is_dir():
        print(f"[FATAL] Source directory does not exist or is not a directory: {source_path}")
        return

    try:
        destination_path.mkdir(parents=True, exist_ok=True)
    except (PermissionError, OSError) as e:
        print(f"[FATAL] Cannot create destination directory '{destination_path}': {e}")
        return

    copy_files_recursive(source_path, destination_path)
    print("✔ Files copied and sorted successfully")


if __name__ == "__main__":
    main()

