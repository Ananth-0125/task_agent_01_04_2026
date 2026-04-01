from langchain.agents import create_agent
from llm import get_llm
from tools import pdf_qa_tool

llm = get_llm()

agent = create_agent(
    model=llm,
    tools=[pdf_qa_tool],
    system_prompt=(
        "You are a PDF question-answering assistant. "
        "Always use the pdf_qa_tool for any user question. "
        "Do not answer from your own knowledge. "
        "Return only the tool-based answer."
    )
)