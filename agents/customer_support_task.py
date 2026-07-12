from crewai import Task
from agents.customer_support_agent import customer_support_agent


def create_customer_support_task(question: str):

    task = Task(
        description=f"""
Answer the following customer question.

Customer Question:
{question}

Use the company's knowledge base to answer the question.

If the knowledge base confidence is low,
indicate that web research is required.
""",

        expected_output="""
A structured customer support response containing:

- Status
- Confidence
- Final Answer
""",

        agent=customer_support_agent
    )

    return task