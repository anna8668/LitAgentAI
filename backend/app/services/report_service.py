import os
from collections import defaultdict

from groq import Groq
from dotenv import load_dotenv
from sqlalchemy.orm import Session

from app.agents.retrieval_agent import RetrievalAgent
from app.crud.generated_report import create_report

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


class ReportService:
    """
    Fully self-contained report generation pipeline:
    retrieval -> own ranking -> single LLM call for
    comparison + conflict -> persistence.

    Does not depend on the ranking_service or comparison_agent
    modules, to avoid a second slow LLM round-trip and to keep
    this feature independently owned.
    """

    def __init__(self):
        self.retrieval_agent = RetrievalAgent()

    def _rank_papers(self, retrieved_chunks: list[dict], top_k: int):
        """
        Group retrieved chunks by paper and rank by best
        similarity score. Pure Python, no LLM call -- fast.
        """

        papers = defaultdict(list)

        for chunk in retrieved_chunks:
            file_name = chunk.get("file_name")
            if not file_name:
                continue
            papers[file_name].append(chunk)

        ranked = []

        for file_name, chunks in papers.items():
            best_score = max(c.get("score", 0.0) for c in chunks)
            ranked.append({
                "file_name": file_name,
                "relevance_score": float(best_score),
                "chunks": chunks
            })

        ranked.sort(key=lambda p: p["relevance_score"], reverse=True)

        for rank, paper in enumerate(ranked[:top_k], start=1):
            paper["rank"] = rank

        return ranked[:top_k]

    def _build_prompt(self, ranked_papers: list[dict]):

        context = ""

        for i, paper in enumerate(ranked_papers):

            top_chunks = sorted(
                paper["chunks"],
                key=lambda c: c.get("score", 0.0),
                reverse=True
            )[:3]

            text = "\n".join(c["text"] for c in top_chunks)

            context += f"\nPAPER {chr(65 + i)}\n{text}\n{'-'*40}\n"

        prompt = f"""
You are a research report generation assistant.

Based ONLY on the content below, write a combined research report
with these sections:

### Overall Comparison
3-4 bullet points on shared focus, approach, and key takeaway.

### Key Differences
3-4 bullet points on differing methods, scope, or findings.

### Common Points
2-3 bullet points on shared findings or agreement.

### Conflict
State clearly whether the papers report a genuine contradiction
(opposite claims about the same outcome/effect). If none, write
exactly: "No conflict detected." If a conflict exists, explain it
in 2-3 sentences without naming papers or resolving it.

Rules:
- Use only the provided content, do not invent information.
- Be concise and professional.
- Keep the full response under 300 words.

PAPERS:
{context}
"""
        return prompt

    def generate(self, db: Session, query: str, top_k: int = 5):

        retrieved_chunks = self.retrieval_agent.retrieve(
            query=query,
            top_k=top_k
        )

        if not retrieved_chunks:
            raise ValueError("No relevant papers found for this query.")

        ranked_papers = self._rank_papers(retrieved_chunks, top_k)

        prompt = self._build_prompt(ranked_papers)

        response = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            reasoning_effort="none",
            max_tokens=500,
        )

        result_text = response.choices[0].message.content

        if "<think>" in result_text and "</think>" in result_text:
            result_text = result_text.split("</think>")[-1].strip()

        conflict_text = "No conflict detected."
        if "### Conflict" in result_text:
            part = result_text.split("### Conflict", 1)[1].strip()
            if "###" in part:
                part = part.split("###", 1)[0].strip()
            if part:
                conflict_text = part

        papers_summary = [
            {
                "file_name": p["file_name"],
                "rank": p["rank"],
                "relevance_score": p["relevance_score"]
            }
            for p in ranked_papers
        ]

        report = create_report(
            db=db,
            query=query,
            top_k=top_k,
            comparison_text=result_text,
            conflict_text=conflict_text,
            papers=papers_summary
        )

        return report
