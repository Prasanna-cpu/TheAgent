from langchain_openai import ChatOpenAI
from langgraph_supervisor import create_supervisor

from ai import agents
from ai.llms import get_open_ai_model

def get_supervisor(checkpointer=None):
    model = get_open_ai_model()

    return create_supervisor(
        agents=[
            agents.get_agent(),
            agents.get_movie_discovery_agent()
        ],
        model=model,
        prompt=(
            "You manage a document management assistant and a"
            "movie discovery assistant. Assign work to them."
        ),
    ).compile(checkpointer=checkpointer)

