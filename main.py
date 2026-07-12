from crew.customer_support_crew import run_customer_support
from utils.logger import log_interaction
from google_sheet import save_to_google_sheet


def main():

    print("=" * 60)
    print("AI Customer Support - CrewAI")
    print("=" * 60)

    while True:

        try:
            question = input(
                "\nAsk your question (or type 'exit'): "
            ).strip()


            if question.lower() in ["exit", "quit"]:
                print("\nThank you for using AI Customer Support.")
                print("Application closed successfully.")
                break


            if not question:
                print("Please enter a valid question.")
                continue


            answer = run_customer_support(question)


            print("\nFinal Answer:")
            print(answer)


            log_interaction(
                question=question,
                answer=str(answer),
                source="CrewAI",
                rag_used="Yes",
                web_search_used="Yes"
            )


            save_to_google_sheet(
                question,
                str(answer)
            )


        except KeyboardInterrupt:
            print("\n\nApplication stopped by user.")
            break


        except Exception as e:
            print("\nError occurred:")
            print(e)


if __name__ == "__main__":
    main()