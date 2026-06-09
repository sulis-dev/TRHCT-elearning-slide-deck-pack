#!/usr/bin/env python3
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path


def split_courses(text: str):
    matches = list(re.finditer(r'^course_id:\s*(.+)$', text, flags=re.M))
    docs = []
    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        doc = text[start:end].strip()
        course_id = match.group(1).strip()
        docs.append((course_id, doc))
    return docs


def main():
    parser = argparse.ArgumentParser(description='Extract one or more course documents from the bundled all_courses.yaml file.')
    parser.add_argument('--source', default=str(Path(__file__).resolve().parents[1] / 'assets' / 'data' / 'all_courses.yaml'))
    parser.add_argument('--course-id', help='Specific course id to extract')
    parser.add_argument('--list', action='store_true', help='List available course ids')
    parser.add_argument('--json', action='store_true', help='Output course list as JSON when used with --list')
    parser.add_argument('--out', help='Write extracted course document to a file')
    args = parser.parse_args()

    text = Path(args.source).read_text(encoding='utf-8')
    docs = split_courses(text)

    if args.list:
        if args.json:
            print(json.dumps([{'course_id': course_id} for course_id, _ in docs], indent=2))
        else:
            for course_id, _ in docs:
                print(course_id)
        return

    if not args.course_id:
        raise SystemExit('Provide --course-id or use --list')

    for course_id, doc in docs:
        if course_id == args.course_id:
            if args.out:
                Path(args.out).write_text(doc + '\n', encoding='utf-8')
            else:
                print(doc)
            return

    raise SystemExit(f'Course not found: {args.course_id}')


if __name__ == '__main__':
    main()
