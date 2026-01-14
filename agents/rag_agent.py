import json
from llm.llm_client import call_llm
from llm.prompts import RAG_PROMPT


import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB_PATH = os.path.join(BASE_DIR, "data", "knowledge_base.json")

def load_kb():
    with open(KB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

KB = load_kb()

def retrieve_context(query: str) -> str:
    context = []

    for plan in KB["pricing"]:
        context.append(
            f"{plan['plan']} Plan: {plan['price']}, Features: {', '.join(plan['features'])}"
        )

    for policy in KB["policies"]:
        context.append(f"Policy: {policy}")

    return "\n".join(context)

def rag_answer(question: str) -> str:
    context = retrieve_context(question)
    prompt = RAG_PROMPT.format(context=context, question=question)
    return call_llm(prompt)
