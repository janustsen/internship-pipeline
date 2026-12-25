from __future__ import annotations

from models import Candidate
from store import InternshipStore


def test_lifetime_dedup_exact_url_then_semantic(tmp_path) -> None:
    store = InternshipStore(tmp_path / "seen.db")
    first = Candidate("T1", "business", "JPMorgan", "2027 Summer Analyst Program", "NY", "https://x/1", "adzuna")
    exact = Candidate("T1", "business", "JPMorgan", "2027 Summer Analyst Program", "NY", "https://x/1", "adzuna")
    semantic = Candidate("T1", "business", "JPMorgan Chase", "2027 Summer Analyst Program", "NY", "https://x/2", "adzuna")
    try:
        result = store.dedupe([first], dry_run=False)
        assert result.new == [first]

        result = store.dedupe([exact, semantic], dry_run=True)
        assert result.new == []
        assert result.duplicates == [exact, semantic]
    finally:
        store.close()
