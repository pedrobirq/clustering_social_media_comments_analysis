from pathlib import Path

IGNORE_DIRS = {".git", "__pycache__", ".idea", ".vscode"}
ALLOWED_EXTS = {".py", ".yaml", ".yml", ".toml", ".json", ".jsonl", ".txt", ".md", ".ipynb"}

root = Path(".")
files = sorted(
    p for p in root.rglob("*")
    if p.is_file()
    and p.suffix in ALLOWED_EXTS
    and not any(part in IGNORE_DIRS for part in p.parts)
    and p.name != "project_dump.txt"
)

with open("project_dump.txt", "w", encoding="utf-8") as out:
    out.write("=== PROJECT STRUCTURE ===\n")
    for f in files:
        out.write(f"{f.as_posix()}\n")

print(f"Готово: собрано {len(files)} файлов в project_dump.txt")