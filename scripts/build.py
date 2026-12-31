"""Build both platform packages from the single source."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json
ROOT = Path(__file__).resolve().parents[1]
manifest = ROOT / "platforms/chatgpt/plugin.json"
metadata = json.loads(manifest.read_text(encoding="utf-8"))
version = metadata["version"]
interface = metadata["extensions"]["com.openai"]["interface"]
icons = {interface[key] for key in ("logo", "composerIcon") if key in interface}
skill = ROOT / "skills/consultor-vendas"
out = ROOT / "dist"
out.mkdir(exist_ok=True)
for platform in ("chatgpt", "claude"):
    path = out / f"quorum-{platform}-v{version}.zip"
    with ZipFile(path, "w", ZIP_DEFLATED) as z:
        if platform == "chatgpt":
            z.write(manifest, "plugin.json")
            for icon in sorted(icons):
                relative = Path(icon)
                if (relative.is_absolute() or ".." in relative.parts
                        or relative.parts[0] != "assets"):
                    raise ValueError(f"Invalid icon path: {icon}")
                z.write(ROOT / relative, relative.as_posix())
        prefix = "skills/consultor-vendas" if platform == "chatgpt" else "consultor-vendas"
        for file in sorted(skill.rglob("*")):
            if file.is_file() and not file.is_symlink():
                z.write(file, f"{prefix}/{file.relative_to(skill).as_posix()}")
    print(path)
