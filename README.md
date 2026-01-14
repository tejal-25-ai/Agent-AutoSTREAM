AutoStream AI Agent
1. How to Run the Project Locally
Requirements

Python 3.9+

Virtual environment (recommended)

Steps
git clone <repo-url>
cd Agent-AutoSTREAM

python -m venv agent
agent\Scripts\activate   # Windows

pip install -r requirements.txt
python app.py


The agent runs in terminal and interacts in real time.

2. Architecture Explanation (≈200 words)

This project uses LangGraph to build a structured, agentic conversational system rather than a single LLM call. LangGraph was chosen because it provides explicit control over conversation flow, state transitions, and node-level logic, which is essential for scalable and reliable AI agents.

The system is modeled as a directed graph where each node has a clear responsibility:

Intent Node – identifies what the user wants (pricing, signup, general query)

RAG Node – generates responses using Gemini LLM (or fallback logic)

Lead Node – manages multi-step lead capture (name, email, platform)

State is stored in a shared state object that flows through the graph. This state tracks conversation history, detected intent, and lead information. By managing state explicitly instead of relying only on prompts, the agent becomes deterministic, debuggable, and production-ready.

This architecture allows the agent to function even when the LLM is unavailable, demonstrating strong separation between logic, state, and intelligence.

3. WhatsApp Deployment (Using Gemini LLM)

For WhatsApp deployment, the agent would be integrated using the WhatsApp Business Cloud API with Webhooks.

Incoming WhatsApp messages are received via a webhook endpoint and passed to the LangGraph agent. The agent processes the message, calls Gemini LLM for intelligent responses, updates the conversation state, and sends the reply back using WhatsApp’s Send Message API.

Each WhatsApp user maps to a unique session state, enabling multi-user, real-time conversations with lead capture and business logic support.