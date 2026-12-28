"""How memora-checks asks your search a question. Yours to edit: init never writes it again."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from shop.search import search as your_search

K = 2  # how many results reach your model


def search(question):
    """Return the source of each result, best first. Use names that survive a rebuild of the index."""
    found = your_search(question=question, limit=max(K, 10))
    return list(dict.fromkeys(hit["source"] for hit in found))
