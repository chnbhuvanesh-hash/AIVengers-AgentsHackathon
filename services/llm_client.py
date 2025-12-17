import os
from dotenv import load_dotenv
from openai import AzureOpenAI
 
load_dotenv()
 
_client = None
 
def get_llm_client():
    global _client
    if _client is None:
        _client = AzureOpenAI(
            api_key=os.getenv("CLIENT_SECRET"),
            azure_endpoint=os.getenv("PROJECT_ENDPOINT"),
            api_version="2024-02-01"
        )
    return _client
 
def call_llm(prompt: str) -> str:
    client = get_llm_client()
    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL_NAME"),
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return response.choices[0].message.content