"""
PageRank module

This package provides a clean public API for the PageRank implementation.
Internal helpers are intentionally kept private and not exported.

Usage:
    from src.pagerank import power_iteration
"""

from .pagerank import power_iteration

__all__ = ["power_iteration"]
