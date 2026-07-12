from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def web_search(question: str):

    response = client.responses.create(
        model="gpt-4o-mini",
        tools=[
            {
                "type": "web_search_preview"
            }
        ],
        input=f"""
Search the web using reliable sources.

Customer Question:
{question}

Provide:
1. A concise answer.
2. Mention the source website names.
3. Keep the answer professional.
"""
    )

    return response.output_text