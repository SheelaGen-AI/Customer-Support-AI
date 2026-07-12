from crewai import Task


def create_tasks(
    knowledge_agent,
    web_agent,
    support_agent,
    question
):

    knowledge_task = Task(
        description=f"""
        Search the knowledge base and find the answer for:

        {question}
        """,
        agent=knowledge_agent,
        expected_output="Knowledge base answer"
    )


    web_task = Task(
        description=f"""
        If required, search the web for:

        {question}
        """,
        agent=web_agent,
        expected_output="Web search information"
    )


    final_task = Task(
        description="""
        Prepare the final customer response using
        available information.
        """,
        agent=support_agent,
        expected_output="Final customer support answer"
    )


    return [
        knowledge_task,
        web_task,
        final_task
    ]