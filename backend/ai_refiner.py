import os
import json
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def refine_resume(data):
    prompt = f"""
You are a professional resume writer.

Return ONLY valid JSON in this exact format:
{{
  "summary": "...",
  "skills": "...",
  "projects": "...",
  "achievements": "..."
}}

Rules:
- Improve language
- Add ATS keywords
- Keep it concise
- Do NOT repeat input text exactly

Job Role: {data.job_role}
Current Summary: {data.summary}
Current Skills: {data.skills}
Projects: {data.projects}
Achievements: {data.achievements}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    text = response.choices[0].message.content

    # ✅ Parse JSON safely
    try:
        refined = json.loads(text)
    except json.JSONDecodeError:
        return {
            "summary": data.summary,
            "skills": data.skills,
            "projects": data.projects,
            "achievements": data.achievements
        }

    return refined