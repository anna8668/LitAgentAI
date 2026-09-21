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
    research papers and detecting conflicting findings.
    """

    def compare(self, ranked_papers: list[dict]):
        """
        Compare papers and detect genuine conflicts using
        a single LLM call.
        """

        if not ranked_papers:
            return {}

        papers = []

        for paper in ranked_papers:

            # Keep only the 3 most relevant chunks from each paper
            relevant_chunks = sorted(
                paper["chunks"],
                key=lambda chunk: chunk.get("score", 0.0),
                reverse=True
            )[:3]

            paper_text = "\n".join(
                chunk["text"]
                for chunk in relevant_chunks
            )

            papers.append({
                "file_name": paper["file_name"],
                "rank": paper["rank"],
                "relevance_score": paper["relevance_score"],
                "text": paper_text
            })

        comparison_context = ""

        for index, paper in enumerate(papers):

            comparison_context += f"""
PAPER {chr(65 + index)}

CONTENT:
{paper["text"]}

--------------------------------------------------
"""

        prompt = f"""
You are a research paper comparison assistant.

Analyze the following research papers based ONLY on the
information provided in their content.

Produce the following 5 sections:

### Overall Comparison

Give 4-5 concise bullet points covering:

- Overall research focus
- Main approach or perspective
- Important similarities
- Important differences
- Overall contribution or takeaway


### Key Differences

Give 4-5 concise bullet points covering important differences
in research focus, methodology, data, techniques, findings,
or applications.


### Common Points

Give 3-4 concise bullet points describing important similarities
between the papers.


### Research Gap

Give 3-4 concise bullet points identifying limitations,
missing information, or areas that are not sufficiently covered.


### Conflict

Identify whether the papers report a GENUINE contradiction
about the same topic, outcome, effect, or relationship.

A genuine conflict means that the papers make opposite claims
about the same thing.

For example:

- One paper reports that an effect is positive while another
  reports that the same effect is negative.
- One paper reports that something improves an outcome while
  another reports that it worsens the same outcome.
- One paper reports that a method increases performance while
  another reports that the same method decreases performance.

DO NOT consider the following to be a conflict by themselves:

- Different effect sizes
- Different percentages
- Different datasets
- Different populations
- Different time periods
- Different research settings
- Different levels of analysis
- Different methodologies

If there is NO genuine conflict, return exactly:

No conflict detected.

If a genuine conflict exists, explain the contradiction in
a short paragraph of 2-4 sentences.

The conflict explanation should:

- Clearly state the opposing findings.
- Explain what aspect of the findings is contradictory.
- Briefly explain the reason or mechanism behind the difference,
  if this information is available in the provided content.
- Stay focused only on the conflict.

Do NOT:

- Mention paper names or filenames.
- Decide which paper is correct.
- Explain which finding is more reliable.
- Resolve the conflict.
- Add unrelated analysis.
- Invent information.
- Repeat large portions of the papers.
- Include unnecessary numbers or percentages.

Example:

"The papers reach opposing conclusions about the effect of
generative AI on human productivity. One study finds that AI
assistance improves productivity by helping workers complete
routine tasks faster, while another finds that AI reduces
effective productivity because workers spend additional time
verifying and correcting AI-generated outputs. These findings
suggest that the productivity impact may depend on whether the
benefits of faster drafting outweigh the additional verification
effort."

Return ONLY the conflict explanation or:

No conflict detected.


General rules:

Do not invent information.

Use ONLY the information provided in the paper content.

If something is not mentioned, say:
"Not mentioned in the provided content."

Do not repeat large portions of the papers.

Use concise and professional language.

Keep the overall response approximately 250-350 words.

The Conflict section should contain 2-4 sentences
when a genuine conflict is detected.

PAPERS:
{comparison_context}
"""

        response = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            reasoning_effort="none",
            max_tokens=500,
        )

        result = response.choices[0].message.content

        # Remove any leftover thinking section
        if "<think>" in result and "</think>" in result:
            result = result.split("</think>")[-1].strip()

        # Extract conflict section separately
        conflict = "No conflict detected."

        if "### Conflict" in result:
            conflict_part = result.split("### Conflict", 1)[1].strip()

            # Remove any accidental extra sections
            if "###" in conflict_part:
                conflict_part = conflict_part.split("###", 1)[0].strip()

            if conflict_part:
                conflict = conflict_part

        return {
            "papers": papers,
            "comparison": result,
            "conflict": conflict
        }