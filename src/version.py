"""Derive the release version exclusively from the distributed MoonLoader script."""
import re
from pathlib import Path


def script_version():
    with Path("WorkHelper.lua").open("r", encoding="utf-8-sig") as src:
        head = src.read(4096)
    hits = re.findall(r"^script_version\('([0-9]+\.[0-9]+\.[0-9]+)'\)\s*$", head, re.M)
    if len(hits) != 1:
        raise SystemExit("Expected one script_version('X.Y.Z') at the start of WorkHelper.lua")
    result = hits[0]
    if any(str(int(n)) != n or int(n) > 65535 for n in result.split(".")):
        raise SystemExit("Invalid Windows version components")
    return result


if __name__ == "__main__":
    version = script_version()
    Path("build").mkdir(exist_ok=True)
    Path("build/version.h").write_text('#define WH_VERSION L"' + version + '"\n', encoding="ascii")
    print("WorkHelper", version)
