"""Unit tests for ClauseChunker preserving section, clause, and exclusion boundaries."""

from src.chunking.chunker_factory import ChunkerFactory


def test_clause_chunker_preserves_roles_and_paths():
    text = (
        "SECTION 1: COVERAGE\n"
        "1.1 Collision Coverage: We will pay for collision damage up to $50,000.\n"
        "SECTION 2: EXCLUSIONS\n"
        "2.1 Racing Exclusion: We do not cover organized racing or speed contests.\n"
        "SECTION E1: ENDORSEMENTS\n"
        "E1.1 Rental Endorsement: Amends policy to provide $50/day rental reimbursement.\n"
    )
    chunks = ChunkerFactory.create("clause").chunk(text)
    assert len(chunks) == 3
    assert chunks[0].chunk_role == "coverage"
    assert chunks[0].clause_number == "1.1"
    assert chunks[1].chunk_role == "exclusion"
    assert chunks[1].clause_number == "2.1"
    assert chunks[2].chunk_role == "endorsement"
    assert "Section E1" in (chunks[2].heading_path or "")
