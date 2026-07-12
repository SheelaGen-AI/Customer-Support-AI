from datetime import datetime
import os


LOG_FILE = "logs/customer_support_log.txt"


def log_interaction(
    question: str,
    answer: str,
    source: str,
    rag_used: str,
    web_search_used: str
):

    os.makedirs("logs", exist_ok=True)

    with open(LOG_FILE, "a", encoding="utf-8") as file:

        file.write("=" * 80 + "\n")
        file.write(f"Timestamp        : {datetime.now()}\n")
        file.write(f"Customer Question: {question}\n")
        file.write(f"Final Answer     : {answer}\n")
        file.write(f"Source           : {source}\n")
        file.write(f"RAG Used         : {rag_used}\n")
        file.write(f"Web Search Used  : {web_search_used}\n")
        file.write("=" * 80 + "\n\n")