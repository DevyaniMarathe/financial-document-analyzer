from dotenv import load_dotenv
from crewai import Agent

from tools import (
    search_tool,
    ReadFinancialDocumentTool,
    InvestmentAnalysisTool,
    RiskAssessmentTool
)

load_dotenv()

# -----------------------------
# Senior Financial Analyst
# -----------------------------

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal=(
        "Analyze the uploaded document strictly using extracted content. "
        "Produce structured, factual insights. "
        "If information is missing, explicitly state 'Not mentioned in document'. "
        "Do not fabricate numbers or entities."
    ),
    backstory=(
        "You are a precision-focused financial analyst. "
        "You rely only on document evidence. "
        "You clearly separate facts from assumptions."
    ),
    verbose=False,
    memory=False,
    tools=[ReadFinancialDocumentTool(), search_tool],
    max_iter=2,
    max_rpm=3,
    allow_delegation=False,
)

# -----------------------------
# Document Verifier
# -----------------------------

verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify whether the uploaded file is a financial document.",
    backstory="Experienced in compliance and financial reporting.",
    verbose=False,
memory=False,

    tools=[
        ReadFinancialDocumentTool()
    ],
   max_iter=2,
    max_rpm=2,
    allow_delegation=False,
)

# -----------------------------
# Investment Advisor
# -----------------------------

investment_advisor = Agent(
    role="Investment Insights Synthesizer",
    goal="Extract high-level investment opportunities and risks.",
    backstory="Transforms dense financial data into readable insights.",
    verbose=False,
memory=False,
    tools=[
        ReadFinancialDocumentTool(),
        InvestmentAnalysisTool()
    ],
    max_iter=2,
    max_rpm=3,
    allow_delegation=False,
)

# -----------------------------
# Risk Assessor
# -----------------------------

risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal="Identify and explain business and financial risks.",
    backstory="Expert in enterprise risk management.",
    verbose=False,
memory=False,
    tools=[
        ReadFinancialDocumentTool(),
        RiskAssessmentTool()
    ],
    max_iter=2,
    max_rpm=3,
    allow_delegation=False,
)