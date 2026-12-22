"""Generate the Chinese prompt, validate references and build a reproducible archive."""
from pathlib import Path
import hashlib
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "project-takeover"
ZH = ROOT / "prompts/project-takeover.zh-CN.md"
EN = ROOT / "prompts/project-takeover.md"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def render():
    text = (ROOT / "SKILL.md").read_text("utf-8")
    _, meta, body = text.split("---", 2)
    require(f"name: {NAME}" in meta and "description: " in meta, "Invalid skill metadata")
    links = []
    lines = []
    for line in body.strip().splitlines():
        match = re.search(r"\]\((references/[a-z-]+\.md)\)", line)
        if not match:
            lines.append(line)
            continue
        path = ROOT / match[1]
        links.append(path)
        doc = path.read_text("utf-8").strip()
        require(doc.startswith("## "), f"Missing title in {path.name}")
        lines.append(re.sub(r"^(##+ )", r"#\1", doc, flags=re.M))
    require(sorted(links) == sorted((ROOT / "references").glob("*.md")), "Missing or duplicate module")
    return ("\n".join(lines) + "\n").replace("直接调用且", "直接使用这份提示词且")


def check():
    require(ZH.read_text("utf-8") == render(), "Regenerate the Chinese prompt with --write")
    require("$" + NAME in (ROOT / "agents/openai.yaml").read_text("utf-8"), "Invalid invocation")
    for doc in (ZH, EN):
        require("](references/" not in doc.read_text("utf-8"), "Unresolved prompt module")
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text("utf-8")):
            if link.startswith(("https://", "#")):
                continue
            target = (path.parent / link.split("#")[0]).resolve()
            require(target.is_relative_to(ROOT) and target.is_file(), f"Broken link {link}")


def build():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    archive = dist / (NAME + ".zip")
    paths = [ROOT / "SKILL.md", ROOT / "agents/openai.yaml", ROOT / "LICENSE"]
    paths += sorted((ROOT / "references").glob("*.md"))
    with zipfile.ZipFile(archive, "w") as z:
        for path in paths:
            require(not path.is_symlink(), "Unexpected symlink")
            entry = zipfile.ZipInfo(NAME + "/" + path.relative_to(ROOT).as_posix())
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, path.read_text("utf-8").encode(), compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(archive) as z:
        require(z.testzip() is None, "Corrupt archive")
    assets = [archive]
    for doc in (ZH, EN):
        target = dist / doc.name
        # Keep the full license with prompts distributed outside the repository.
        notice = (ROOT / "LICENSE").read_text("utf-8")
        target.write_bytes((doc.read_text("utf-8") + "\n<!--\n" + notice + "\n-->\n").encode())
        assets.append(target)
    sums = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in assets)
    (dist / "SHA256SUMS.txt").write_bytes(sums.encode())
    print(sums)


if __name__ == "__main__":
    if "--write" in sys.argv:
        ZH.write_bytes(render().encode())
    check()
    build()
