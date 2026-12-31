"""Render the standalone prompt and verify the exact files a client will load."""
import argparse
import hashlib
import re
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "project-takeover"
ZH = ROOT / "prompts/project-takeover.zh-CN.md"
EN = ROOT / "prompts/project-takeover.md"
MODULE = re.compile(r"\[[^\]\n]+\]\((references/[a-z][a-z0-9-]*\.md)\)")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source(path):
    """Keep repository inputs in-tree, including when a directory is a link."""
    require(path.is_file() and path.resolve() == path, f"Missing or redirected source: {path}")
    return path.read_text("utf-8")


def render():
    header, separator, body = source(ROOT / "SKILL.md").partition("\n---\n")
    require(header.startswith("---\n") and separator, "Invalid frontmatter boundaries")
    # This package uses a fixed, single-line metadata layout. Reject other layouts
    # so the dependency-free builder never guesses what a YAML parser would load.
    fields = {}
    for line in header.splitlines()[1:]:
        key, colon, value = line.partition(":")
        require(colon and key not in fields, f"Invalid or repeated metadata key: {key}")
        fields[key] = value.strip()
    require(fields.get("name") == NAME, f"Expected skill name {NAME}")
    require(fields.get("license") == "LicenseRef-MITNC-1.0", "Check the release license")
    require(bool(fields.get("description", "").strip("\"' ")), "Empty description")
    require(body.lstrip().startswith("# "), "Missing skill title")

    links = []
    lines = []
    for i, line in enumerate(body.strip().splitlines(), 1):
        if "](references/" not in line:
            lines.append(line)
            continue
        match = MODULE.fullmatch(line.strip())
        require(match, f"Put one module link on its own line near body line {i}: {line}")
        path = ROOT / match[1]
        require(path not in links, f"Repeated module: {path.name}")
        links.append(path)
        doc = source(path).strip()
        require(doc.startswith("## "), f"Missing title in {path.name}")
        lines.append(re.sub(r"^(##+ )", r"#\1", doc, flags=re.M))
    require(links and sorted(links) == sorted((ROOT / "references").glob("*.md")),
            "An unlinked guide would be missing from the standalone prompt")
    return "\n".join(lines) + "\n"


def check():
    require(source(ZH) == render(), "Regenerate the Chinese prompt with --write")
    ui = source(ROOT / "agents/openai.yaml")
    prompts = re.findall(r"^  default_prompt: (.+)$", ui, re.M)
    require(len(prompts) == 1 and re.search(r"\$project-takeover(?![A-Za-z0-9_-])", prompts[0]),
            "Invalid default invocation")
    for doc in (ZH, EN):
        data = source(doc)
        require(data.startswith("# ") and "](references/" not in data,
                f"Incomplete standalone prompt: {doc.name}")
    for folder in (ROOT, ROOT / "examples", ROOT / "references", ROOT / "prompts"):
        for path in folder.glob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", source(path)):
                if link.startswith(("https://", "#")):
                    continue
                target = (path.parent / link.split("#")[0]).resolve()
                require(target.is_relative_to(ROOT) and target.is_file(), f"Broken link {link}")


def bundle():
    paths = [ROOT / "SKILL.md", ROOT / "agents/openai.yaml", ROOT / "LICENSE"]
    paths += sorted((ROOT / "references").glob("*.md"))
    return {path.relative_to(ROOT).as_posix(): source(path).encode() for path in paths}


def check_installed(directory):
    # A shared client directory may itself be a junction.
    root = Path(directory).resolve(strict=True)
    files = bundle()
    issues = []
    for name, data in files.items():
        path = root / name
        if not path.is_file() or path.resolve() != path:
            issues.append(f"missing or redirected {name}")
        elif path.read_bytes() != data:
            issues.append(f"differs {name}")
    for path in (root / "references").glob("*.md"):
        if path.relative_to(root).as_posix() not in files:
            issues.append(f"stale module {path.name}")
    require(not issues, "Installed skill: " + ", ".join(issues))
    return len(files)


def build(dist=None):
    check()
    dist = Path(dist) if dist is not None else ROOT / "dist"
    dist.mkdir(parents=True, exist_ok=True)
    files = bundle()
    with tempfile.TemporaryDirectory(dir=dist) as tmp:
        folder = Path(tmp)
        archive = folder / (NAME + ".zip")
        with zipfile.ZipFile(archive, "w") as z:
            for name, data in files.items():
                entry = zipfile.ZipInfo(f"{NAME}/{name}")
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                z.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(archive) as z:
            require(z.namelist() == [f"{NAME}/{name}" for name in files], "Wrong archive entries")
            for name, data in files.items():
                require(z.read(f"{NAME}/{name}") == data, f"Archive mismatch: {name}")
        assets = [archive]
        for doc in (ZH, EN):
            target = folder / doc.name
            target.write_bytes(source(doc).encode() + b"\n<!--\n" + files["LICENSE"] + b"\n-->\n")
            assets.append(target)
        sums = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in assets)
        manifest = folder / "SHA256SUMS.txt"
        manifest.write_bytes(sums.encode())
        # Publish the checksum list last. A partial replacement is detectable.
        for path in [*assets, manifest]:
            path.replace(dist / path.name)
    return sums


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--write", action="store_true", help="Regenerate the Chinese prompt before packaging")
    actions.add_argument("--check", action="store_true", help="Validate without writing any files")
    actions.add_argument("--installed", type=Path, help="Compare an installed skill without writing files")
    parser.add_argument("--output-dir", type=Path, help="Override the dist directory")
    args = parser.parse_args()
    if args.check or args.installed:
        if args.output_dir:
            parser.error("--output-dir is only used for packaging")
        check()
        if args.installed:
            print(f"{check_installed(args.installed)} installed files match the package.")
        else:
            print("Source and prompts verified.")
        return
    if args.write:
        ZH.write_bytes(render().encode())
    print(build(args.output_dir), end="")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        raise SystemExit(f"Validation failed: {error}") from None
