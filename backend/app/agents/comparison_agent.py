import os

from groq import Groq
from dotenv import load_dotenv


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


class ComparisonAgent:
    """
    Agent responsible for comparing the top-ranked
    research papers with each other.
    """

    def compare(self, ranked_papers: list[dict]):
        """
        Compare the top-ranked research papers using an LLM.
        """

        if not ranked_papers:
            return {}

        papers = []

        for paper in ranked_papers:

            paper_text = "\n".join(
                chunk["text"]
                for chunk in paper["chunks"]
            )

            papers.append({
                "file_name": paper["file_name"],
                "rank": paper["rank"],
                "relevance_score": paper["relevance_score"],
                "text": paper_text
            })

        comparison_context = ""

        for paper in papers:

            comparison_context += f"""
PAPER {paper["rank"]}
File: {paper["file_name"]}
Relevance Score: {paper["relevance_score"]}

CONTENT:
{paper["text"]}

--------------------------------------------------
"""

        prompt = f"""
You are a research paper comparison assistant.

Compare the following top-ranked research papers based ONLY
on the information provided in their content.

Give a clear and moderately detailed comparison using exactly
these 4 sections:

### Overall Comparison

Give 4-5 concise bullet points covering:

- Overall research focus of the papers
- Main approach or perspective of each paper
- Important similarity between the papers
- Important difference between the papers
- Overall contribution or takeaway from the papers

### Key Differences

Give 4-5 concise bullet points covering the most important
differences in:

- Research focus
- Methodology or approach
- Dataset or type of data
- Algorithms or techniques
- Findings or applications

### Common Points

Give 3-4 concise bullet points describing the important
similarities between the papers, especially their treatment
of machine learning, data, learning mechanisms, and applications.

### Research Gap

Give 3-4 concise bullet points identifying limitations,
missing information, or areas that are not sufficiently
covered in the provided content.

Do not invent information.

Use ONLY the information provided in the paper content.

If something is not mentioned, say:
"Not mentioned in the provided content."

Do not repeat large portions of the papers.

Use concise and professional language.

Keep the complete comparison approximately 250-350 words.

PAPERS:
{comparison_context}
"""

        response = client.chat.completions.create(
            model="qwen/qwen3.6-27b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            reasoning_effort="none",
        )

        comparison = response.choices[0].message.content

        # Remove any leftover thinking section
        if "<think>" in comparison and "</think>" in comparison:
            comparison = comparison.split("</think>")[-1].strip()

        return {
            "papers": papers,
            "comparison": comparison
        }