"""Structural checks, not LLM behavior tests."""
from pathlib import Path
from zipfile import ZipFile
import json, re, struct
ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "platforms/chatgpt/plugin.json").read_text(encoding="utf-8"))
assert manifest["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", manifest["name"])
assert re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"])
assert len(manifest["extensions"]["com.openai"]["interface"]["shortDescription"]) <= 30
skill = ROOT / "skills/consultor-vendas"
s = (skill / "SKILL.md").read_text(encoding="utf-8")
assert s.startswith("---\nname: consultor-vendas\ndescription: ")
for link in re.findall(r"\]\((references/[^)]+)\)", s):
    assert (skill / link).is_file(), link
assert len(list((skill / "references").glob("*.md"))) == 7
source = {p.relative_to(skill).as_posix(): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
interface = manifest["extensions"]["com.openai"]["interface"]
icons = {}
for key in ("logo", "composerIcon"):
    path = Path(interface[key])
    assert not path.is_absolute() and ".." not in path.parts
    assert path.parts[0] == "assets" and path.suffix == ".png"
    data = (ROOT / path).read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", data[16:24])
    assert 48 <= width == height <= 4096
    assert len(data) <= 5 * 1024 * 1024
    icons[path.as_posix()] = data
for platform, prefix in [("chatgpt","skills/consultor-vendas/"),("claude","consultor-vendas/")]:
    with ZipFile(ROOT / "dist" / f"quorum-{platform}-v{manifest['version']}.zip") as z:
        assert z.testzip() is None
        expected = {prefix + p for p in source}
        if platform == "chatgpt":
            expected.add("plugin.json")
            expected.update(icons)
            assert json.loads(z.read("plugin.json")) == manifest
            for path, data in icons.items():
                assert z.read(path) == data
        assert set(z.namelist()) == expected
        for p,b in source.items():
            assert z.read(prefix+p) == b
        assert all(".." not in p.split("/") and not p.startswith("/") for p in z.namelist())
print("PASS: manifesto, ícones, referências, integridade e equivalência dos dois ZIPs.")
