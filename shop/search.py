"""Search over the help pages, before the model writes an answer."""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
CHUNK = 60  # words


def words(text):
    return set(re.findall(r"[a-z]{5,}", text.lower()))


def search(question, limit=5):
    hits = []
    for path in sorted(DOCS.glob("*.md")):
        text = path.read_text(encoding="utf8").split()
        for at in range(0, len(text), CHUNK):
            part = " ".join(text[at:at + CHUNK])
            hits.append({"source": path.name, "score": len(words(question) & words(part)), "text": part})
    hits = [hit for hit in hits if hit["score"] > 1]
    return sorted(hits, key=lambda hit: -hit["score"])[:limit]
