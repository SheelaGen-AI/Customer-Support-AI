from crewai import Crew, Process

from crew.agents import create_agents
from crew.tasks import create_tasks
from google_sheet import save_to_google_sheet


def run_customer_support(question):

    print("\nStarting Customer Support Crew...")
    print("-" * 50)

    # -------------------------------------------------------
    # Create Agents
    # -------------------------------------------------------

    knowledge_agent, web_agent, support_agent = create_agents()

    # -------------------------------------------------------
    # Stage 1 : Knowledge Base Only
    # -------------------------------------------------------

    knowledge_task, web_task, final_task = create_tasks(
        knowledge_agent,
        web_agent,
        support_agent,
        question
    )

    knowledge_crew = Crew(
        agents=[knowledge_agent],
        tasks=[knowledge_task],
        process=Process.sequential,
        verbose=True
    )

    knowledge_result = knowledge_crew.kickoff()

    kb_answer = str(knowledge_result)

    print("\nKnowledge Base Result")
    print("-" * 50)
    print(kb_answer)

    # -------------------------------------------------------
    # If KB found answer, return immediately
    # -------------------------------------------------------

    not_found_keywords = [
        "did not contain",
        "not found",
        "additional web research",
        "unable to find",
        "no relevant information"
    ]

    if not any(
        keyword.lower() in kb_answer.lower()
        for keyword in not_found_keywords
    ):

        print("\nAnswer found in Knowledge Base.")
        print("-" * 50)

        # -------------------------------------------------------
        # Save to Google Sheet
        # -------------------------------------------------------

        save_to_google_sheet(
            question,
            kb_answer
        )

        return kb_answer

    # -------------------------------------------------------
    # Stage 2 : Full Crew (KB + Web + Support)
    # -------------------------------------------------------

    print("\nKnowledge Base could not answer.")
    print("Switching to Web Search...")
    print("-" * 50)

    full_crew = Crew(

        agents=[
            knowledge_agent,
            web_agent,
            support_agent
        ],

        tasks=[
            knowledge_task,
            web_task,
            final_task
        ],

        process=Process.sequential,

        verbose=True
    )

    final_result = full_crew.kickoff()

    print("\nCustomer Support Crew Completed")
    print("-" * 50)

    # -------------------------------------------------------
    # Save to Google Sheet
    # -------------------------------------------------------

    final_answer = str(final_result)

    save_to_google_sheet(
        question,
        final_answer
    )

    return final_result