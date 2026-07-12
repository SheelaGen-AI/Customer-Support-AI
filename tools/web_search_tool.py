from crewai.tools import BaseTool
from utils.web_search import web_search


class WebSearchTool(BaseTool):

    name: str = "Web Search Tool"

    description: str = """
    Search the internet for information
    when the knowledge base does not contain
    the required answer.
    """

    def _run(self, question: str):

        result = web_search(question)

        return result