"""Structural checks, not LLM behavior tests."""
from pathlib import Path
from zipfile import ZipFile
import json, re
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
for platform, prefix in [("chatgpt","skills/consultor-vendas/"),("claude","consultor-vendas/")]:
    with ZipFile(ROOT / "dist" / f"quorum-{platform}-v{manifest['version']}.zip") as z:
        assert z.testzip() is None
        expected = {prefix + p for p in source}
        if platform == "chatgpt":
            expected.add("plugin.json")
            assert json.loads(z.read("plugin.json")) == manifest
        assert set(z.namelist()) == expected
        for p,b in source.items():
            assert z.read(prefix+p) == b
        assert all(".." not in p.split("/") and not p.startswith("/") for p in z.namelist())
print("PASS: manifesto, referências, integridade e equivalência dos dois ZIPs.")
