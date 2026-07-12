from crewai import Agent


logger_agent = Agent(
    role="Interaction Logger",

    goal=(
        "Record customer support interactions accurately for "
        "auditing, reporting, and future analysis."
    ),

    backstory=(
        "You are responsible for maintaining complete and "
        "accurate records of customer interactions whenever "
        "external web research is used."
    ),

    verbose=True,

    allow_delegation=False
)