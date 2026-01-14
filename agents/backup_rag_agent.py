# agents/backup_rag_agent.py

def rag_answer(prompt):
    """
    Backup RAG agent: returns fallback responses without calling any LLM.
    Silent mode: no '[Backup Mode]' text in responses.
    """
    prompt_lower = prompt.lower()

    # Simple rule-based responses
    if "price" in prompt_lower or "pricing" in prompt_lower:
        return (
            "The pricing details are:\n"
            "Basic Plan: $29/month, 10 videos/month, 720p\n"
            "Pro Plan: $79/month, unlimited videos, 4K, AI captions"
        )
    elif "hello" in prompt_lower or "hi" in prompt_lower:
        return "Hello! Welcome to AutoStream. How can I help you?"
    elif "support" in prompt_lower:
        return "Support is available 24/7 for Pro plan users."
    elif "sign up" in prompt_lower or "signup" in prompt_lower:
        return "May I have your name?"
    else:
        return f"I received your query: '{prompt}'."
