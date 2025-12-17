from services.confluence_rag import retrieve_context
from services.llm_client import chat_completion
 
 
SYSTEM_PROMPT = """
You are a CPA Application Assistant.
You must answer ONLY using the provided Confluence context.
If the answer is not found, say:
"I could not find this information in the Confluence documents."
Be concise, clear, and professional.
"""
 
 
def ask_assistant(user_question, chat_history):
    context = retrieve_context(user_question)
 
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
 
    # Add conversation history
    for role, msg in chat_history:
        messages.append({"role": role, "content": msg})
 
    # Add current context + question
    messages.append({
        "role": "user",
        "content": f"""
Context:
{context}
 
Question:
{user_question}
"""
    })
 
    return chat_completion(messages)