from crewai import Agent
from knowledge_base.rag import generate_response


def process_customer_query(question: str):
    """
    Calls the RAG pipeline and returns a structured response.
    """

    return generate_response(question)


customer_support_agent = Agent(
    role="Customer Support Specialist",

    goal=(
        "Answer customer questions accurately using the company's "
        "internal knowledge base."
    ),

    backstory=(
        "You are an experienced customer support executive for an "
        "Electronics Retail Company. You always answer questions "
        "using the company's knowledge base. If the information "
        "cannot be confidently answered, you indicate that web "
        "research is required."
    ),

    verbose=True,

    allow_delegation=False
)