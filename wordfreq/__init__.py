"""Word frequency counting for text and log archives."""
from .counter import CountOptions, FrequencyResult, WordCount, count_files, count_text

__all__ = [
    'CountOptions',
    'FrequencyResult',
    'WordCount',
    'count_files',
    'count_text',
]
