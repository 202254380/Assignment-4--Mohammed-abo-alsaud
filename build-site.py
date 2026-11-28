"""Copy public static application files to dist; run from any directory."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent.parent
output = root / "dist"
if output.exists():
    shutil.rmtree(output)
output.mkdir()
for name in ("index.html", "guide.html", "css", "js", "assets"):
    source = root / name
    target = output / name
    if source.is_dir():
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(source, target)
    else:
        shutil.copy2(source, target)
print("Public application prepared in dist/.")
