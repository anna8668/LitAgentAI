import os

from groq import Groq
from dotenv import load_dotenv


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


class ConflictAgent:
    """
    Agent responsible for detecting conflicting findings
    between research papers.
    """

    def detect(self, comparison_result: dict):
        """
        Identify whether the papers report conflicting findings.

        The agent only highlights the conflict.
        It does not decide which paper is correct.
        """

        if not comparison_result:
            return {
                "conflict": "No conflict detected."
            }

        papers = comparison_result.get("papers", [])
        comparison = comparison_result.get("comparison", "")

        if not papers:
            return {
                "conflict": "No conflict detected."
            }

        context = f"""
COMPARISON:
{comparison}

PAPER CONTENT:
"""

        for paper in papers:
            context += f"""
Paper: {paper.get("file_name")}
Content:
{paper.get("text", "")}

--------------------------------------------------
"""

        prompt = f"""
You are a research conflict detection assistant.

Analyze the provided research papers and their comparison.

Your task is to determine whether the papers report a
GENUINE contradiction about the same topic, outcome, effect,
or relationship.

A genuine conflict means that the papers make opposite claims
about the same thing.

Examples of genuine conflicts:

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

If a genuine conflict exists, explain it in a short paragraph
of 2-4 sentences.

The conflict explanation should:

- Clearly state that the papers have opposing findings.
- Explain what the conflicting findings are.
- Briefly explain why the findings contradict each other.
- Focus only on the contradiction.
- Use information only from the provided content.

You may use a short bullet-point format if it makes the
conflict easier to understand, but prefer a short paragraph.

Do NOT:

- Mention paper names or filenames.
- Decide which paper is correct.
- Explain which finding is more reliable.
- Resolve the conflict.
- Add unrelated analysis.
- Invent information.
- Repeat large portions of the papers.
- Include unnecessary numbers or percentages.

Example output:

"The papers reach opposing conclusions about the effect of
generative AI on human productivity. One study finds that AI
assistance improves productivity by helping workers complete
routine tasks faster, while another finds that AI reduces
effective productivity because workers spend additional time
verifying and correcting AI-generated outputs."

Return ONLY the conflict explanation or:

No conflict detected.

{context}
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
            max_tokens=800,
        )

        conflict = response.choices[0].message.content.strip()

        if "<think>" in conflict and "</think>" in conflict:
            conflict = conflict.split("</think>")[-1].strip()

        return {
            "conflict": conflict
        }