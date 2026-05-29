def webpage_summary_prompt(title: str, url: str, text: str):
    return f"""
You are Scout, an AI browser research assistant.

Summarize this webpage clearly.

Title: {title}
URL: {url}

Page text:
{text[:12000]}
"""