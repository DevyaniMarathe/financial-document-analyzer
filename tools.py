from crewai_tools import SerperDevTool, FileReadTool
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


# Optional web search
search_tool = SerperDevTool()


# -------- INPUT SCHEMAS --------

class ReadInput(BaseModel):
    path: str = Field(..., description="Path to PDF file")


class TextInput(BaseModel):
    financial_document_data: str = Field(..., description="Extracted document text")


# -------- TOOLS --------

class ReadFinancialDocumentTool(BaseTool):
    name: str = "Read Financial Document"
    description: str = "Reads and returns text from a financial document"

    args_schema: Type[BaseModel] = ReadInput

    def _run(self, path: str) -> str:
        reader = FileReadTool(file_path=path)
        return reader.run()


class InvestmentAnalysisTool(BaseTool):
    name: str = "Investment Analysis"
    description: str = "Provides investment-related insights"

    args_schema: Type[BaseModel] = TextInput

    def _run(self, financial_document_data: str) -> str:
        return financial_document_data


class RiskAssessmentTool(BaseTool):
    name: str = "Risk Assessment"
    description: str = "Provides risk analysis"

    args_schema: Type[BaseModel] = TextInput

    def _run(self, financial_document_data: str) -> str:
        return financial_document_data