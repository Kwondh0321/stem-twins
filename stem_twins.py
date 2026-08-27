"""정규화한 파일명이 서로 변형본일 가능성이 있는 그룹을 탐지. / Find filenames whose normalized stems are likely variants of each other."""

import argparse
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

COPY_WORDS = re.compile(r"(?i)(?:[-_ ]?(?:copy|final|new|v\d+|\(\d+\)|\d+))+$")

def normalized_stem(name):
    stem = unicodedata.normalize("NFKC", Path(name).stem).casefold()
    return COPY_WORDS.sub("", stem).strip("-_ ")

def twins(root):
    groups = defaultdict(list)
    for path in Path(root).rglob("*"):
        if path.is_file():
            groups[normalized_stem(path.name)].append(str(path))
    return {key: values for key, values in groups.items() if key and len(values) > 1}

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args(argv)
    for key, paths in sorted(twins(args.root).items()):
        print(f"[{key}]")
        print("\n".join(f"  {path}" for path in paths))

if __name__ == "__main__":
    main()
