from pathlib import Path

ENTRY = "I kept the striped sock from the Delicates wash; the belt buckle hurt, and it was my compensation."

for folder in (Path("/output"), Path("output")):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
        break
    except OSError:
        continue
