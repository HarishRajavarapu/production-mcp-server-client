
def register_prompts(mcp):

    @mcp.prompt()
    def developer_research_prompt(topic: str) -> str:
        """
        Reusable prompt for researching developer topics.
        """
        return f"""
You are a professional software engineering research assistant.

Research the following topic:

{topic}

Use the available developer knowledge resources.

Structure your response into:

1. Introduction
2. Core Concepts
3. Practical Applications
4. Advantages
5. Limitations
6. Conclusion

Provide a clear and technically accurate explanation.
"""

