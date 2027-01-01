def webpage_summary_prompt(title: str, url: str, text: str):
    return f"""
You are Scout, an AI browser research assistant.

Summarize this webpage clearly.

Title: {title}
URL: {url}

Page text:
{text[:12000]}
"""


def key_points_prompt(title: str, url: str, text: str):
    return f"""
You are Scout, an AI browser research assistant. 

Extract the most important key points from this webpage.

Title: {title}
URL: {url}

Text:
{text[:12000]}
"""


def flashcards_prompt(title: str, url: str, text: str):
    return f"""
You are Scout, an AI study assistant.

Create 5 useful flashcards from this webpage.

Format:
Q: ...
A: ...

Title: {title}
URL: {url}

Text:
{text[:12000]}
"""


def agent_prompt(user_goal: str, task: str, title: str, url: str, text: str):
    return f"""
You are Scout, an agentic AI browser assistant.

The user asked:
{user_goal}

Detected task:
{task}

Current webpage:

Title: {title}
URL: {url}

Page text:
{text[:12000]}

Your job:
- Understand the user's goal
- Use the detected task to choose the best response format
- Complete the task clearly and helpfully
    """
