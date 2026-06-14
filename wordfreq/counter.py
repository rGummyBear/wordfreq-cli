from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Sequence

TOKEN_RE = re.compile(r"[A-Za-z0-9_']+")


@dataclass(frozen=True)
class CountOptions:
    """Controls how tokens are normalized before counting."""

    min_length: int = 1
    ignore_case: bool = True


@dataclass(frozen=True)
class WordCount:
    """One row in the ranked output."""

    word: str
    count: int


@dataclass
class FrequencyResult:
    """Aggregated counts plus simple scan totals."""

    counts: Counter[str] = field(default_factory=Counter)
    files_read: int = 0
    tokens_seen: int = 0

    def top(self, limit: int) -> list[WordCount]:
        """Return the highest counts, breaking ties by word."""
        if limit <= 0:
            return []
        ordered = sorted(self.counts.items(), key=lambda item: (-item[1], item[0]))
        return [WordCount(word, count) for word, count in ordered[:limit]]


def tokenize(text: str, options: CountOptions | None = None) -> Iterable[str]:
    """Yield normalized tokens from a block of text."""
    opts = options or CountOptions()
    for match in TOKEN_RE.finditer(text):
        token = match.group(0).strip("'")
        if not token:
            continue
        if opts.ignore_case:
            token = token.lower()
        if len(token) < opts.min_length:
            continue
        yield token


def count_text(text: str, options: CountOptions | None = None) -> tuple[Counter[str], int]:
    """Count tokens in one string and return counts plus token total."""
    counts: Counter[str] = Counter()
    tokens = 0
    for token in tokenize(text, options):
        counts[token] += 1
        tokens += 1
    return counts, tokens


def count_files(paths: Sequence[Path], options: CountOptions | None = None) -> FrequencyResult:
    """Read files in order and merge their token counts."""
    result = FrequencyResult()
    for path in paths:
        text = path.read_text(encoding='utf-8', errors='replace')
        counts, tokens = count_text(text, options)
        result.counts.update(counts)
        result.files_read += 1
        result.tokens_seen += tokens
    return result
