INTENT_PROMPT = """
Classify the user message into ONE category:
1. Casual greeting
2. Product or pricing inquiry
3. High-intent lead

Return ONLY the number.

User message:
"{message}"
"""

RAG_PROMPT = """
You are an AutoStream AI assistant.
Answer ONLY using the context below.

Context:
{context}

User question:
{question}
"""
