from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .counter import CountOptions, count_files


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line parser."""
    parser = argparse.ArgumentParser(
        prog='wordfreq',
        description='Count words in text files and log archives.',
    )
    parser.add_argument('paths', nargs='+', type=Path, help='files to scan')
    parser.add_argument('--top', type=int, default=20, help='rows to print (default: 20)')
    parser.add_argument('--min-length', type=int, default=1, help='ignore shorter tokens')
    parser.add_argument('--case-sensitive', action='store_true', help='keep original casing')
    parser.add_argument('--json', action='store_true', help='emit JSON instead of text')
    return parser


def _missing_files(paths: list[Path]) -> list[Path]:
    return [path for path in paths if not path.is_file()]


def run(args: argparse.Namespace) -> int:
    """Execute a parsed command and return an exit status."""
    missing = _missing_files(args.paths)
    if missing:
        for path in missing:
            print(f'wordfreq: file not found: {path}', file=sys.stderr)
        return 2

    options = CountOptions(
        min_length=max(1, args.min_length),
        ignore_case=not args.case_sensitive,
    )
    result = count_files(args.paths, options)
    rows = result.top(args.top)

    if args.json:
        payload = {
            'files': result.files_read,
            'tokens': result.tokens_seen,
            'top': [{'word': row.word, 'count': row.count} for row in rows],
        }
        print(json.dumps(payload, indent=2, sort_keys=True))
    else:
        for row in rows:
            print(f'{row.word} {row.count}')
    return 0


def main(argv: list[str] | None = None) -> int:
    """Parse arguments and run the counter."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.top < 0:
        print('wordfreq: --top must be zero or greater', file=sys.stderr)
        return 2
    return run(args)


if __name__ == '__main__':
    raise SystemExit(main())
