"""Import only known widget files from the newest published GitHub package."""
import hashlib
import io
import json
from pathlib import Path
import re
import tarfile
from urllib.request import urlopen

PLUGIN = "phren0logy.dashtext"
FILES = {"BarWidget.qml", "Panel.js", "reader.py", "manifest.json"}
# Only import language files already reviewed and shipped in this repository.
FILES.update(path.as_posix() for path in Path("i18n").glob("*.json"))


def version(value):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", value):
        raise ValueError(value)
    return tuple(map(int, value.split(".")))


def sync(data, digest):
    if "sha256:" + hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("GitHub asset digest mismatch")
    files = {}
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        for member in archive:
            if member.isdir():
                continue
            name = member.name.removeprefix(PLUGIN + "/")
            if (not member.isfile() or member.size > 1048576 or name in files
                    or name not in FILES or member.name != PLUGIN + "/" + name):
                raise ValueError(member.name)
            files[name] = archive.extractfile(member).read()
    manifest = json.loads(files["manifest.json"])
    if manifest["id"] != PLUGIN or manifest["entryPoints"] != {"barWidget": "BarWidget.qml"}:
        raise ValueError("Unexpected plugin identity or entry point")
    current = json.loads(Path("manifest.json").read_text())
    if version(manifest["version"]) <= version(current["version"]):
        print("No newer widget available")
        return
    if files.keys() != FILES:
        raise ValueError("Widget file set changed, review required")
    for name, content in files.items():
        Path(name).write_bytes(content)
    print("Imported widget", manifest["version"])


if __name__ == "__main__":
    with urlopen("https://api.github.com/repos/phren0logy/dashtext/releases?per_page=100", timeout=30) as response:
        releases = json.load(response)
    _, asset = max(
        ((version(r["tag_name"][1:]), a) for r in releases
         if not r["draft"] and re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", r["tag_name"])
         for a in r["assets"] if a["name"] == PLUGIN + ".tar.gz"),
        key=lambda item: item[0],
    )
    with urlopen(asset["browser_download_url"], timeout=60) as response:
        sync(response.read(2097152), asset["digest"])
