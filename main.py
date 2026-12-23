from pathlib import Path

ENTRY = "You set me to Delicates, then threw in a belt; I kept the blue sock as compensation for the buckle."

for folder in (Path("/output"), Path("output")):
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
        break
    except OSError:
        continue
