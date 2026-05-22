from typing import List, Optional
from pydantic import BaseModel, Field

class ResearchPaper(BaseModel):
    id: str = Field(..., description="Unique identifier for the research paper")
    title: str = Field(..., description="Title of the research paper")
    authors: List[str] = Field(..., description="List of authors")
    publication_year: int = Field(..., description="Year of publication")
    url: Optional[str] = Field(None, description="URL to the paper if available")
    abstract: str = Field(..., description="Abstract of the paper")
    key_findings: List[str] = Field(..., description="Key findings or takeaways")
    related_strategies: List[str] = Field(default_factory=list, description="IDs of strategies related to this paper")
