from sqlalchemy import Column, Integer, String, Text, JSON, DateTime
from sqlalchemy.sql import func

from app.database import Base


class GeneratedReport(Base):
    """
    Stores a saved research report: the original query,
    the ranked papers, and the AI-generated comparison
    and conflict analysis.
    """

    __tablename__ = "generated_reports"

    id = Column(Integer, primary_key=True, index=True)
    query = Column(String, nullable=False)
    top_k = Column(Integer, nullable=False, default=5)

    # Full comparison text (Overall Comparison, Key Differences, etc.)
    comparison_text = Column(Text, nullable=True)

    # Just the conflict section, extracted separately for quick display
    conflict_text = Column(Text, nullable=True)

    # List of ranked papers (file_name, rank, relevance_score) as JSON
    papers = Column(JSON, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
