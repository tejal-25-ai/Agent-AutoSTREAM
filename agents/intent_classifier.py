from llm.llm_client import call_llm
from llm.prompts import INTENT_PROMPT

def rule_based_intent(message: str) -> int:
    msg = message.lower()

    if any(w in msg for w in ["hi", "hello", "hey"]):
        return 1
    if any(w in msg for w in ["sign up", "try", "buy", "start"]):
        return 3
    if any(w in msg for w in ["price", "cost", "plan", "feature"]):
        return 2

    return 2

def classify_intent(message: str) -> int:
    try:
        prompt = INTENT_PROMPT.format(message=message)
        response = call_llm(prompt)
        intent = int(response.strip()[0])

        return intent
    except:
        return rule_based_intent(message)
