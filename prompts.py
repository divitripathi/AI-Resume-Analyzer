def get_resume_analysis_prompt(resume_text):
    return f"""
You are an expert ATS recruiter.

Analyze the following resume.

Resume:
{resume_text}

Return only valid JSON.

Format:

{{
"ats_score": 85,
"summary": "",
"strengths": [],
"missing_skills": [],
"suggestions": [],
"interview_questions": []
}}

Do not write anything except JSON.
"""