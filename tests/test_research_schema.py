import pytest
from pydantic import ValidationError
from backend.app.models.research_paper import ResearchPaper

def test_research_paper_valid():
    data = {
        "id": "paper-001",
        "title": "A New Momentum Strategy",
        "authors": ["John Doe", "Jane Smith"],
        "publication_year": 2023,
        "url": "https://example.com/paper.pdf",
        "abstract": "We present a novel approach to momentum.",
        "key_findings": ["Momentum works better with volume filters."],
        "related_strategies": ["strategy-001"]
    }
    paper = ResearchPaper(**data)
    assert paper.id == "paper-001"
    assert paper.title == "A New Momentum Strategy"

def test_research_paper_invalid():
    data = {
        "id": "paper-002"
        # missing required fields
    }
    with pytest.raises(ValidationError):
        ResearchPaper(**data)
