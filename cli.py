"""Check or export a frozen Astra Live project. No host configuration is changed."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import posixpath
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
LOG = ".agents/skills/poteto-mode/references/show-me-your-work/scripts/log.sh"
SKILLS = {"autonomous-run", "figure-it-out", "pause-safely", "poteto-mode",
          "prototype", "prove-it-works", "research-eval", "session-pickup"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inspect(folder):
    """Verify the exact distribution, including hidden files and upstream notice."""
    require(folder.is_dir() and not folder.is_symlink(), "Expected a real project directory")
    expected = json.loads((ROOT / "manifest.json").read_bytes())
    paths = list(folder.rglob("*"))
    require(not any(p.is_symlink() for p in paths), "Symlinks are outside the distribution")
    actual = {p.relative_to(folder).as_posix() for p in paths if p.is_file()}
    require(actual == set(expected) and len(actual) == 59, "Missing or additional distribution files")
    entries = {}
    content = {}
    links = 0
    for name in sorted(actual):
        raw = (folder / name).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == expected[name], f"Changed file: {name}")
        content[name] = raw
        if not name.endswith(".md"):
            continue
        text = raw.decode("utf-8")
        if name.endswith("/SKILL.md"):
            key = Path(name).parent.name
            info = re.match(r'^---\nname: (.+)\ndescription: "(.+)"\n---', text)
            require(info and info[1] == key and key not in entries, "Unexpected Skill header")
            entries[key] = info[2]
        for target in re.findall(r'\]\(([^)]+)\)', text):
            if target.startswith(("https://", "http://", "#")):
                continue
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(name), target.split("#")[0]))
            require(dest in actual, "Unresolved local link in " + name)
            links += 1
    require(set(entries) == SKILLS, "Unexpected Skill inventory")
    require(b"Lauren Tan" in content["LICENSE.pstack"], "Missing upstream notice")
    return content, dict(edition="2.0 RC4.1", files=len(actual), skills=entries,
                         local_links=links, upstream="LICENSE.pstack", status="verified")


def export(destination):
    content, report = inspect(ROOT / "kit")
    require(not destination.resolve().is_relative_to((ROOT / "kit").resolve()),
            "Choose a destination outside the bundle")
    destination.mkdir(exist_ok=False)
    for name, data in content.items():
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(data)
        if name == LOG:
            path.chmod(0o755)
    return inspect(destination)[1]


def replay():
    """Exercise the actual log writer with scripted, fictional decisions."""
    inspect(ROOT / "kit")
    rows = json.loads((ROOT / "examples/change.json").read_bytes())
    with tempfile.TemporaryDirectory() as temp:
        log = Path(temp) / "demo.tsv"
        for row in rows:
            subprocess.run(["bash", ROOT / "kit" / LOG, log, *row], check=True, timeout=10)
        with log.open(encoding="utf-8", newline="") as stream:
            result = list(csv.DictReader(stream, delimiter="\t"))
        require([[r[k] for k in ("phase","decision","why","evidence","result")]
                 for r in result] == rows, "Round-trip mismatch")
        return dict(simulation=True, model_called=False, logged_rows=len(result),
                    decisions=[{k:v for k,v in r.items() if k != "ts"} for r in result])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", action="version", version="%(prog)s 0.1.0rc1")
    sub = p.add_subparsers(dest="action", required=True)
    sub.add_parser("verify").add_argument("folder", type=Path, nargs="?", default=ROOT / "kit")
    sub.add_parser("export").add_argument("destination", type=Path)
    sub.add_parser("demo")
    args = p.parse_args()
    try:
        if args.action == "verify":
            report = inspect(args.folder)[1]
        elif args.action == "export":
            report = export(args.destination)
        else:
            report = replay()
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        p.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
