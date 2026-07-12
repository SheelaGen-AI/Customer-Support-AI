from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL

client = OpenAI(api_key=OPENAI_API_KEY)


def validate_response(customer_question: str, ai_response: str):

    prompt = f"""
You are a Senior Customer Support Quality Analyst.

Review the AI response below.

Customer Question:
{customer_question}

AI Response:
{ai_response}

Instructions:

- Verify the response is professional.
- Improve grammar if necessary.
- Keep the answer concise.
- Do not add new facts.
- Preserve the original meaning.
- Return only the improved response.
"""

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content.strip()