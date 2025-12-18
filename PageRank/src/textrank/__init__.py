"""
TextRank module for keyword extraction using the PageRank algorithm.

This package exposes two public functions:
    - textrank          → core TextRank graph construction + PageRank call
    - apply_text_rank   → convenience wrapper for keyword extraction

Usage:
    from src.textrank import textrank, apply_text_rank
"""

from .textrank import textrank, apply_text_rank

__all__ = ["textrank", "apply_text_rank"]
