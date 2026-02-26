## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier
from tools import ReadFinancialDocumentTool



## Creating a task to help solve user's query
analyze_financial_document = Task(
    description=(
    "Using the uploaded financial document and the user query, "
    "generate a structured financial analysis in valid JSON format with exactly these keys:\n\n"
    "{\n"
    '  "document_type": "",\n'
    '  "key_financial_metrics": [],\n'
    '  "performance_drivers": [],\n'
    '  "major_risks": [],\n'
    '  "red_flags": [],\n'
    '  "insufficient_information": []\n'
    "}\n\n"
    "Rules:\n"
    "1. Use only information explicitly stated in the document.\n"
    "2. If data is not present, write 'Not mentioned in document'.\n"
    "3. Do not invent financial numbers or companies.\n"
    "4. Keep explanations concise.\n"
    "5. Return ONLY valid JSON with no additional commentary."
),
    expected_output=(
    "A valid JSON object with keys: "
    "document_type, key_financial_metrics, performance_drivers, "
    "major_risks, red_flags, insufficient_information."
),
    agent=financial_analyst,
    tools=[ReadFinancialDocumentTool()],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description=(
        "Using the financial document at `file_path` and the user's query "
        "{query}, summarize performance drivers and general investment "
        "considerations.\n"
        "- Use `read_data_tool(path=file_path)` to access the content.\n"
        "- Focus on explaining what the numbers and narrative suggest rather "
        "than telling the user exactly what to buy or sell.\n"
        "- Avoid specific product recommendations or references to "
        "unverifiable instruments."
    ),
    expected_output=(
        "A bullet-point list covering:\n"
        "- Main business and financial performance drivers.\n"
        "- Notable trends in revenue, margins, cash flow, or leverage (if "
        "available).\n"
        "- General opportunities and concerns a typical investor might "
        "consider.\n"
        "- Questions or additional data a prudent investor would want to "
        "review.\n"
        "- An explicit statement that this is educational analysis only, not "
        "investment advice."
    ),
    agent=financial_analyst,
    tools=[ReadFinancialDocumentTool()],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description=(
        "Review the document at `file_path` and produce a balanced risk "
        "assessment in the context of the user's query: {query}.\n"
        "- Use `read_data_tool(path=file_path)` to inspect the document.\n"
        "- Identify major categories of risk (e.g., liquidity, leverage, "
        "market, operational) when the information is available.\n"
        "- Avoid exaggeration and do not invent risk factors not supported by "
        "the text.\n"
        "- Clearly indicate when you are inferring or making assumptions."
    ),
    expected_output=(
        "A clearly organized risk assessment including:\n"
        "- A brief overview of the entity or instrument (if it can be "
        "reasonably inferred).\n"
        "- A list of key risks, each with a short explanation grounded in the "
        "document.\n"
        "- Any mitigating factors or controls mentioned in the text.\n"
        "- Areas where the document is silent or unclear about risk.\n"
        "- A reminder that this is not a comprehensive or personalized risk "
        "opinion."
    ),
    agent=financial_analyst,
    tools=[ReadFinancialDocumentTool()],
    async_execution=False,
)

verification = Task(
    description=(
        "Determine whether the uploaded file at `file_path` appears to be a "
        "financial or business document.\n"
        "- Use `read_data_tool(path=file_path)` to inspect a representative "
        "portion of the content.\n"
        "- If it is financial in nature, briefly describe the type of "
        "document (e.g., annual report, statement, prospectus).\n"
        "- If it is not financial, clearly state that and do not force a "
        "financial interpretation."
    ),
    expected_output=(
        "A short verdict including:\n"
        "- Whether the document appears financial/business-related and why.\n"
        "- The most likely document type, if it can be inferred.\n"
        "- Any uncertainty or ambiguity in the classification."
    ),
    agent=verifier,
    tools=[ReadFinancialDocumentTool()],
    async_execution=False,
)