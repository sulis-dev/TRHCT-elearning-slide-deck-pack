#!/usr/bin/env python3
from __future__ import annotations
import argparse
import re
from pathlib import Path


def split_courses(text: str):
    matches = list(re.finditer(r'^course_id:\s*(.+)$', text, flags=re.M))
    docs = []
    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        docs.append((match.group(1).strip(), text[start:end].strip() + '\n'))
    return docs


def main():
    parser = argparse.ArgumentParser(description='Split all_courses.yaml into one file per course id.')
    parser.add_argument('--source', default=str(Path(__file__).resolve().parents[1] / 'assets' / 'data' / 'all_courses.yaml'))
    parser.add_argument('--outdir', required=True)
    args = parser.parse_args()

    source = Path(args.source)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    text = source.read_text(encoding='utf-8')
    count = 0
    for course_id, doc in split_courses(text):
        (outdir / f'{course_id}.yaml').write_text(doc, encoding='utf-8')
        count += 1
    print(count)


if __name__ == '__main__':
    main()
