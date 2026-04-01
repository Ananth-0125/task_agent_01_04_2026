from langchain.tools import tool
from llm import get_llm
from utils import setup_retriever

llm = get_llm()
retriever = setup_retriever("ai_sample.pdf")

@tool
def pdf_qa_tool(query: str) -> str:
    """Answer questions from the loaded PDF."""
    docs = retriever.invoke(query)

    if not docs:
        return "I could not find relevant information in the PDF."

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You must answer only from the context below.
If the answer is not in the context, say: The answer is not available in the PDF.

Context:
{context}

Question:
{query}
"""

    response = llm.invoke(prompt)

    if hasattr(response, "content"):
        if isinstance(response.content, str):
            return response.content
        if isinstance(response.content, list):
            parts = []
            for block in response.content:
                if isinstance(block, dict) and block.get("type") == "text":
                    parts.append(block.get("text", ""))
            return "\n".join(parts).strip()

    return str(response)