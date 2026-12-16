"""Dataset intake and dataset card generation crew.

Shows three kinds of tools: CrewAI tools, a file/directory reader pointed at
the local checklists folder, and a custom tool built on BaseTool.

Run:  python dataset_intake.py > run_output.txt 2>&1
"""

import os
import re
from pathlib import Path

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
from crewai.tools import BaseTool
from crewai_tools import DirectoryReadTool, FileReadTool, SerperDevTool

load_dotenv()

if not (os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")):
    raise SystemExit("Missing GEMINI_API_KEY. Add it to the .env file next to this script.")

gemini_llm = LLM(model=os.getenv("GEMINI_MODEL", "gemini/gemini-3.5-flash-lite"))

BASE_DIR = Path(__file__).resolve().parent
os.makedirs(BASE_DIR / "output", exist_ok=True)

directory_read_tool = DirectoryReadTool(directory=str(BASE_DIR / "checklists"))
file_read_tool = FileReadTool()

# Only attach the search tool if a Serper key is present.
search_tools = [SerperDevTool()] if os.getenv("SERPER_API_KEY") else []


class ColumnNameAuditTool(BaseTool):
    name: str = "Column Name Audit Tool"
    description: str = (
        "Checks a comma-separated list of column names against the team "
        "naming convention and reports each failure with its reason."
    )

    def _run(self, column_names: str) -> str:
        failures = []
        names = [name.strip() for name in column_names.split(",") if name.strip()]

        for name in names:
            if name != name.lower():
                failures.append(f"{name}: must be all lowercase")
            if not re.fullmatch(r"[a-zA-Z0-9_]+", name):
                failures.append(
                    f"{name}: must contain only letters, digits, and underscores"
                )
            if name[0].isdigit():
                failures.append(f"{name}: must not start with a digit")
            if len(name) > 30:
                failures.append(
                    f"{name}: exceeds 30 characters ({len(name)} chars)"
                )

        if not failures:
            return "All column names passed the naming convention check."
        return "\n".join(failures)


column_name_audit_tool = ColumnNameAuditTool()


# Step 5: First agent — Data Intake Analyst
intake_analyst = Agent(
    role="Data Intake Analyst",
    goal=(
        "Evaluate candidate datasets against the team's review checklist and "
        "decide whether a dataset is fit for the team to build on."
    ),
    backstory=(
        "You are a methodical Data Intake Analyst who evaluates every "
        "dataset strictly from a verification checklist. You clearly "
        "separate facts that the official documentation explicitly states "
        "from details you could not confirm. Whenever a required field or "
        "specification is not documented, you must write "
        "'Not documented in the source' rather than guessing or inferring."
    ),
    llm=gemini_llm,
    allow_delegation=False,
    verbose=True,
)

# Step 6: Second agent — Dataset Card Writer
dataset_card_writer = Agent(
    role="Dataset Card Writer",
    goal=(
        "Write a clear, actionable dataset card that a teammate can read "
        "and act on in fifteen minutes before downloading anything."
    ),
    backstory=(
        "You are a meticulous Dataset Card Writer who always leads with the "
        "final recommendation in the opening sentences. You put anything that "
        "blocks adoption above anything merely useful to know, and you never "
        "hide a caveat or open risk in the last paragraph. When anything in "
        "the analyst's review is left open or unclear, you ask the Data Intake "
        "Analyst directly rather than guessing."
    ),
    llm=gemini_llm,
    allow_delegation=True,
    verbose=True,
)


# Step 7 & Step 8: First task — Dataset Review Task
dataset_review_task = Task(
    description=(
        "Conduct a thorough intake review of {dataset}, published by "
        "{publisher}, which the team wants to use for {use_case}. "
        "First, list the files in the checklists folder using the directory "
        "reader, select and read the single checklist file that matches the "
        "modality of {dataset}, and explicitly name the checklist file you used. "
        "Evaluate every item in that checklist using only verified facts from "
        "official documentation or search results. Whenever a detail is not "
        "explicitly stated in the source documentation, write "
        "'Not documented in the source' instead of assuming."
    ),
    expected_output=(
        "A structured intake review that explicitly names the checklist file "
        "used, followed by sections covering: (1) what the dataset contains "
        "(including representative column names), (2) what the licence permits, "
        "(3) which checklist items pass, and (4) which checklist items fail "
        "or could not be confirmed ('Not documented in the source'). End with "
        "exactly one recommendation: adopt, adopt with conditions, or reject."
    ),
    tools=[directory_read_tool, file_read_tool, *search_tools],
    agent=intake_analyst,
)

# Step 9: Second task — Dataset Card Task
dataset_card_task = Task(
    description=(
        "Write the official dataset card for {dataset} for the team's "
        "{use_case} so teammates can decide whether to proceed before "
        "downloading anything. Read the exact same checklist file that the "
        "intake review named, and strictly follow its 'How to write it up' "
        "section. Extract the dataset's column names (from the review or "
        "source documentation) and run them through the Column Name Audit Tool "
        "to report any naming convention failures. If any aspect of the "
        "review was left open or ambiguous, delegate a question to the Data "
        "Intake Analyst to clarify before finalizing the card."
    ),
    expected_output=(
        "A markdown dataset card that states the final recommendation in the "
        "first two sentences, followed by: a section on what the data contains "
        "(including the Column Name Audit Tool results), a section on licence "
        "and access, and a prominent list of blocking issues and open risks. "
        "Any field not covered by the source must be written as "
        "'Not documented in the source'."
    ),
    tools=[column_name_audit_tool, directory_read_tool, file_read_tool, *search_tools],
    agent=dataset_card_writer,
    output_file="output/dataset_card.md",
)


# Step 10: Update the crew
crew = Crew(
    agents=[intake_analyst, dataset_card_writer],
    tasks=[dataset_review_task, dataset_card_task],
    verbose=True,
)

if __name__ == "__main__":
    inputs = {
        "dataset": "the NOAA Storm Events Database",
        "publisher": "the National Oceanic and Atmospheric Administration",
        "use_case": "a semester project predicting property damage from storms",
    }
    result = crew.kickoff(inputs=inputs)
    print("\n\n===== FINAL OUTPUT =====\n")
    print(result)