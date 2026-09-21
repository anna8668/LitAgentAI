import os
from pypdf import PdfReader
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def summarize_report(pdf_path: str) -> str:
    full_text = extract_text_from_pdf(pdf_path)

    if not full_text.strip():
        return "Could not extract any text from this PDF."

    # Qwen has a large context window, but we still trim very long reports
    max_chars = 12000
    if len(full_text) > max_chars:
        full_text = full_text[:max_chars]

    prompt = f"""Summarize the following report into approximately one page (300-400 words).
Keep the key points, main findings, and conclusions. Write in clear, professional language.

Report:
{full_text}
"""

    response = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        reasoning_effort="none",
        max_tokens=500,
    )

    summary = response.choices[0].message.content

    # Safety net: strip any leftover <think>...</think> block
    if "<think>" in summary and "</think>" in summary:
        summary = summary.split("</think>")[-1].strip()

    return summary