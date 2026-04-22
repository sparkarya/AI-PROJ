import re
from backend.services.data_loader import get_claim
from backend.services.rag import retrieve
from backend.services.llm import call_llm

def run_agent(query):

    query_lower = query.lower()

    # Extract claim ID
    match = re.search(r'C\d+', query)
    claim_id = match.group() if match else None

    if not claim_id:
        return "⚠️ Please provide a valid Claim ID like C001."

    claim = get_claim(claim_id)

    if not claim:
        return "❌ Claim not found."

    # Intent detection
    if "status" in query_lower:
        return f"📌 Claim {claim_id} is {claim['status']}."

    if "amount" in query_lower:
        return f"💰 Claim amount is {claim['amount']}."

    # RAG context
    context = retrieve(query)

    prompt = f"""
    You are an expert insurance assistant.

    Claim Details:
    {claim}

    Context:
    {context}

    Question:
    {query}

    Answer in very simple and user-friendly language.
    """

    return call_llm(prompt)