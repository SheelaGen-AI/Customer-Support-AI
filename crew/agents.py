from crewai import Agent

from tools.rag_tool import RAGSearchTool
from tools.web_search_tool import WebSearchTool


def create_agents():

    # Initialize Tools
    rag_tool = RAGSearchTool()
    web_tool = WebSearchTool()


    # Agent 1: Knowledge Base Agent
    knowledge_agent = Agent(

        role="Knowledge Base Specialist",

        goal="""
        Find accurate answers from internal
        company documents using the knowledge base.
        """,

        backstory="""
        You are a senior customer support specialist.

        Your workflow:
        1. Always search the internal knowledge base first.
        2. Use only information found in company documents.
        3. If the answer is unavailable, clearly state that
           additional web research is required.
        4. Never create or assume information.
        """,

        tools=[
            rag_tool
        ],

        verbose=True
    )


    # Agent 2: Web Search Agent
    web_agent = Agent(

        role="Web Research Specialist",

        goal="""
        Find accurate external information using
        web search when the knowledge base cannot
        answer the customer query.
        """,

        backstory="""
        You are an expert online researcher.

        Your responsibilities:
        1. Search reliable web sources.
        2. Extract useful information.
        3. Provide concise findings to the support manager.
        4. Never provide unsupported information.
        """,

        tools=[
            web_tool
        ],

        verbose=True
    )


    # Agent 3: Final Customer Support Agent
    support_agent = Agent(

        role="Customer Support Manager",

        goal="""
        Create the final customer-friendly response
        by combining knowledge base and web research
        results.
        """,

        backstory="""
        You are the final decision maker for customer
        communication.

        You:
        1. Review information from other agents.
        2. Provide clear and professional answers.
        3. Avoid hallucinations.
        4. Ensure the customer receives a helpful response.
        """,

        verbose=True
    )


    return (
        knowledge_agent,
        web_agent,
        support_agent
    )

