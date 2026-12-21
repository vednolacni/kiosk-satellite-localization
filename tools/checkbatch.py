#!/usr/bin/env python3
"""Check a batch file (build.py format) against the English source without writing anything.

Reports parse errors, unknown keys, keys outside the batch's assigned list (if
an assignment file is given), missing assigned keys and the same per-message
problems as check.py.

Usage: checkbatch.py REPO BATCH_FILE [ASSIGNMENT_FILE]
ASSIGNMENT_FILE: lines "name key" listing the keys the batch must contain.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build import parse  # noqa: E402
from check import PARAM, URL, SAME_OK, urls, same_ok_keys  # noqa: E402


def issues_for(en, sl):
    issues = []
    if not isinstance(sl, str) or not sl.strip():
        return ["empty"]
    if sorted(PARAM.findall(sl)) != sorted(PARAM.findall(en)):
        issues.append(f"placeholders {PARAM.findall(en)} -> {PARAM.findall(sl)}")
    if "{" in PARAM.sub("", sl) or "}" in PARAM.sub("", sl):
        issues.append("stray brace")
    if urls(sl) != urls(en):
        issues.append(f"urls {urls(en)} -> {urls(sl)}")
    if sl.count("\n") != en.count("\n"):
        issues.append(f"line breaks {en.count(chr(10))} -> {sl.count(chr(10))}")
    if re.search("[–—]", sl):
        issues.append("en/em dash")
    if re.search(r"<[^>]+>", sl):
        issues.append("html")
    prose = URL.sub("", sl)
    if '"' in prose and "document." not in sl:
        issues.append("ASCII double quote")
    if "..." in prose:
        issues.append("three dots")
    if re.search(r"[A-Za-zčšžćđČŠŽĆĐ]…", sl):
        issues.append("ellipsis without space")
    if " - " in sl:
        issues.append("spaced hyphen used as dash")
    if re.search(r"[\d}]%", sl):
        issues.append("percent without space")
    if (en[:1].isspace(), en[-1:].isspace()) != (sl[:1].isspace(), sl[-1:].isspace()):
        issues.append("leading/trailing space differs from English")
    return issues


def main():
    repo, batch = Path(sys.argv[1]), Path(sys.argv[2])
    assigned = None
    if len(sys.argv) > 3:
        assigned = set(tuple(l.split()) for l in Path(sys.argv[3]).read_text().splitlines() if l.strip())
    try:
        files, flags = parse(batch)
    except SystemExit as e:
        print(f"PARSE ERROR: {e}")
        sys.exit(1)
    flagged = {(f, k) for f, k, fl, n in flags if "enako angleščini" in n} | same_ok_keys()
    problems = total = 0
    seen = set()
    for name, values in files.items():
        src_path = repo / "source" / f"{name}_en.arb"
        if not src_path.exists():
            print(f"{name}: no such source file")
            problems += 1
            continue
        src = json.loads(src_path.read_text())
        for key, sl in values.items():
            seen.add((name, key))
            if key not in src or key.startswith("@"):
                print(f"{name}.{key}: unknown key")
                problems += 1
                continue
            if assigned is not None and (name, key) not in assigned:
                print(f"{name}.{key}: not in this batch's assignment")
                problems += 1
            total += 1
            en = src[key]
            iss = issues_for(en, sl)
            if sl == en and sl not in SAME_OK and (name, key) not in flagged and PARAM.sub("", sl).strip(" :%°C,.()-/·") != "":
                iss.append("identical to English (add '!key O enako angleščini; …' if intended)")
            if iss:
                problems += 1
                print(f"{name}.{key}: {'; '.join(iss)}\n    EN: {en!r}\n    SL: {sl!r}")
    if assigned is not None:
        missing = sorted(assigned - seen)
        for name, key in missing:
            print(f"{name}.{key}: missing from batch")
        problems += len(missing)
    print(f"checked {total} messages, {len(flags)} flags, {problems} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
