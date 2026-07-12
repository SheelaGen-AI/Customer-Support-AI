from crewai.tools import BaseTool
from knowledge_base.rag import generate_response


class RAGSearchTool(BaseTool):

    name: str = "Knowledge Base Search Tool"

    description: str = """
    Search internal company documents
    and return relevant information.
    """

    def _run(self, question: str):

        response = generate_response(question)

        print("RAG Response:", response)

        if response.get("status") == "SUCCESS":
            return response.get("answer")

        return "Knowledge base did not contain relevant information."