from langchain_openai import ChatOpenAI
from django.conf import settings

def get_openai_api_key():
    return settings.OPENAI_API_KEY

def get_open_ai_model(model = "gpt-4o"):
    llm = ChatOpenAI(
        model=model,
        temperature=0,
        max_retries=2,
        api_key=get_openai_api_key()
    )

    return llm
